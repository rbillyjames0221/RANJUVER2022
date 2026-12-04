# RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp — part 1

[Back to file index](NsCollisionMap.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L2) `../Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L3) `NsCollisionMap.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/NsCollisionMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h)


## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L7) `#endif`


## Function list
- [L12–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L12-L17) `void DxFaceTree::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L19–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L19-L30) `void DxFaceTree::Save ( CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L32–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L32-L48) `void DxFaceTree::Load ( CSerialFile& SFile )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L53–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L53-L58) `void DxAABBCollision::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L60–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L60-L73) `void DxAABBCollision::MakeAABBCollision( DxFrameMesh* pFrameMesh )` → [`MakeAABBCollision`](../../../symbols/9f.md#sym-9ffe24de83b7953fe29f74ae1a9b5ba017b66cf8)
- [L75–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L75-L82) `BOOL DxAABBCollision::IsCollisionLine ( const D3DXVECTOR3& vP1, const D3DXVECTOR3& vP2, D3DXVECTOR3 &vColl, D3DXVECTOR3 &vNor, WORD& wTexIndex )` → [`IsCollisionLine`](../../../symbols/c6.md#sym-c6124d954187cd00825f111325ffd883da3cff1f)
- [L84–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L84-L101) `void DxAABBCollision::Save ( CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L103–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L103-L124) `void DxAABBCollision::Load ( CSerialFile& SFile )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L131–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L131-L143) `BOOL IsFaceFront ( D3DXVECTOR3* pSrc, const D3DXPLANE& sPlane )` → [`IsFaceFront`](../../../symbols/a9.md#sym-a9f8172391642c3740d33e979d81ca35c92c78cd)
- [L145–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L145-L173) `void DivideFace ( D3DXVECTOR3* pSrc, D3DXVECTOR3* pLeft, D3DXVECTOR3* pRight, WORD* pSrcIndex, WORD* pIndexL, WORD* pIndexR, DWORD dwFace, DWORD& dwLeft, DWORD& dwRight, const D3DXPLANE& sPlane )` → [`DivideFace`](../../../symbols/34.md#sym-3467865afbe0e3a0bf3c5c9f866a1fc42e9df261)
- [L175–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L175-L182) `DWORD GetDividePOINT ( D3DXVECTOR3* pSrc, D3DXVECTOR3* pLeft, D3DXVECTOR3* pRight, WORD* pSrcIndex, WORD* pIndexL, WORD* pIndexR, DWORD dwFace, DWORD& dwLeft, DWORD& dwRight, const D3DXPLANE& sPlane )` → [`GetDividePOINT`](../../../symbols/5a.md#sym-5a9674a9645907779e986d7a160e9f170ac43559)
- [L184–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L184-L303) `void OptimizeDivide ( DxFaceTree* pTree, D3DXVECTOR3* pLeft, D3DXVECTOR3* pRight, WORD* pIndexL, WORD* pIndexR, DWORD& dwLeft, DWORD& dwRight )` → [`OptimizeDivide`](../../../symbols/9e.md#sym-9e81617b94aaf513035017ed4b0ddd711afaa4d4)
- [L305–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L305-L400) `void MakeCollisionMap ( DxFaceTree* pTree )` → [`MakeCollisionMap`](../../../symbols/fd.md#sym-fd5ba61c8182408535a97c27fe3d20a7a20c282d)
- [L402–436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L402-L436) `void MakeCollisionMap ( PDXFACETREE& pTree, D3DXVECTOR3* pVertex, WORD* pIndex, DWORD dwFace )` → [`MakeCollisionMap`](../../../symbols/fd.md#sym-fd5ba61c8182408535a97c27fe3d20a7a20c282d)
- [L441–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L441-L507) `void MakeStaticMesh2 ( VERTEX* pVertices, DWORD* pIndices, DWORD dwFaceCount, D3DXMATRIX& matWorld, LPD3DXVECTOR3& pVertex, LPWORD& pIndex, DWORD& dwFaces, int nIndex )` → [`MakeStaticMesh2`](../../../symbols/6c.md#sym-6cc4a120bb64fec935bfb3d02a85a7c6ce42f44e)
- [L509–574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L509-L574) `void MakeStaticMesh1 ( DxMeshes* pMesh, D3DXMATRIX& matWorld, LPD3DXVECTOR3& pVertex, LPWORD& pIndex, DWORD& dwFace, MAPTEXINDEX& mapTexIndex )` → [`MakeStaticMesh1`](../../../symbols/55.md#sym-551e66079a34a5f14bc8e8e80039c9839272cbd7)
- [L576–592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L576-L592) `void MakeStaticMesh ( DxFrame *pframeCur, LPD3DXVECTOR3& pVertex, LPWORD& pIndex, DWORD& dwFace, MAPTEXINDEX& mapTexIndex )` → [`MakeStaticMesh`](../../../symbols/af.md#sym-af6bc11f33cf508c4bd35f6dbc27c17bfaff01b2)
- [L594–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L594-L630) `void CheckIndexTex ( DxFrame *pframeCur, MAPTEXINDEX& mapTexIndex )` → [`CheckIndexTex`](../../../symbols/d6.md#sym-d66a8b0d36643dfacb43c66c22ca1aa8b01313de)
- [L632–658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L632-L658) `void ExportCollision ( DxFrameMesh* pFrameMesh, LPD3DXVECTOR3& pVertex, LPWORD& pIndex, DWORD& dwFace, MAPINDEXTEX& mapIndexTex )` → [`ExportCollision`](../../../symbols/8b.md#sym-8b2bc0752cd301d1d0cae44079d06f6f9a40ab48)
- [L660–710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L660-L710) `BOOL IntersectTriangle ( const D3DXVECTOR3& orig, const D3DXVECTOR3& dir, D3DXVECTOR3& v0, D3DXVECTOR3& v1, D3DXVECTOR3& v2, FLOAT* t, FLOAT* u, FLOAT* v )` → [`IntersectTriangle`](../../../symbols/bd.md#sym-bd09a10ba707546d0f7de627f7ce284778270ca7)
- [L712–793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L712-L793) `void CollisionLine ( DxFaceTree* pTree, const D3DXVECTOR3& vStart, const D3DXVECTOR3& vEnd, BOOL& bColl, D3DXVECTOR3 &vColl, D3DXVECTOR3 &vNor, WORD& wTexIndex )` → [`CollisionLine`](../../../symbols/63.md#sym-6387913db41330670a2b415fe155fa886ba97ce0)
- [L796–811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L796-L811) `void SaveTree ( CSerialFile& SFile, DxFaceTree* pTree )` → [`SaveTree`](../../../symbols/fc.md#sym-fcc8d4fd3596c60a21bb4848a5e5264c1eb7bd3b)
- [L813–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L813-L830) `void LoadTree ( CSerialFile& SFile, PDXFACETREE& pTree )` → [`LoadTree`](../../../symbols/a7.md#sym-a7e03ccbd7af5cb8849b130e347ee014bc0d02b2)


### DxFaceTree::CleanUp — [L12–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L12-L17)

`void DxFaceTree::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L14) **assignment_expression** `dwFace = 0`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L15) **call_expression** `SAFE_DELETE_ARRAY ( pIndex )`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L16) **call_expression** `SAFE_DELETE_ARRAY ( pVertex )`


### DxFaceTree::Save — [L19–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L19-L30)

`void DxFaceTree::Save ( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L21) **binary_expression** `SFile << vMax`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L22) **binary_expression** `SFile << vMin`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L24) **binary_expression** `SFile << dwFace`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L25) **if_statement** `if ( dwFace )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L27) **binary_expression** `sizeof(D3DXVECTOR3)*dwFace`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L27) **binary_expression** `sizeof(D3DXVECTOR3)*dwFace*3`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L27) **call_expression** `SFile.WriteBuffer ( pVertex, sizeof(D3DXVECTOR3)*dwFace*3 )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L27) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L28) **binary_expression** `sizeof(WORD)*dwFace`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L28) **call_expression** `SFile.WriteBuffer ( pIndex, sizeof(WORD)*dwFace )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L28) **sizeof_expression** `sizeof(WORD)`


### DxFaceTree::Load — [L32–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L32-L48)

`void DxFaceTree::Load ( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L34) **call_expression** `CleanUp()`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L36) **binary_expression** `SFile >> vMax`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L37) **binary_expression** `SFile >> vMin`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L39) **binary_expression** `SFile >> dwFace`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L40) **if_statement** `if ( dwFace )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L42) **assignment_expression** `pVertex = new D3DXVECTOR3[dwFace*3]`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L42) **binary_expression** `dwFace*3`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L42) **new_expression** `new D3DXVECTOR3[dwFace*3]`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L43) **binary_expression** `sizeof(D3DXVECTOR3)*dwFace`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L43) **binary_expression** `sizeof(D3DXVECTOR3)*dwFace*3`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L43) **call_expression** `SFile.ReadBuffer ( pVertex, sizeof(D3DXVECTOR3)*dwFace*3 )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L43) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L45) **assignment_expression** `pIndex = new WORD[dwFace]`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L45) **new_expression** `new WORD[dwFace]`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L46) **binary_expression** `sizeof(WORD)*dwFace`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L46) **call_expression** `SFile.ReadBuffer ( pIndex, sizeof(WORD)*dwFace )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L46) **sizeof_expression** `sizeof(WORD)`


### DxAABBCollision::CleanUp — [L53–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L53-L58)

`void DxAABBCollision::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L55) **call_expression** `SAFE_DELETE ( m_pTree )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L57) **call_expression** `m_mapIndexTex.clear()`


### DxAABBCollision::MakeAABBCollision — [L60–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L60-L73)

`void DxAABBCollision::MakeAABBCollision( DxFrameMesh* pFrameMesh )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L62) **call_expression** `CleanUp()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L64) **init_declarator** `* pVertex = NULL`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L65) **init_declarator** `* pIndex = NULL`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L66) **init_declarator** `dwFace = 0`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L68) **call_expression** `NSCOLLISIONMAP::ExportCollision ( pFrameMesh, pVertex, pIndex, dwFace, m_mapIndexTex )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L69) **call_expression** `NSCOLLISIONMAP::MakeCollisionMap ( m_pTree, pVertex, pIndex, dwFace )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L71) **call_expression** `SAFE_DELETE_ARRAY ( pVertex )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L72) **call_expression** `SAFE_DELETE_ARRAY ( pIndex )`


### DxAABBCollision::IsCollisionLine — [L75–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L75-L82)

`BOOL DxAABBCollision::IsCollisionLine ( const D3DXVECTOR3& vP1, const D3DXVECTOR3& vP2, D3DXVECTOR3 &vColl, D3DXVECTOR3 &vNor, WORD& wTexIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L77) **init_declarator** `bColl = FALSE`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L78) **call_expression** `NSCOLLISIONMAP::CollisionLine ( m_pTree, vP1, vP2, bColl, vColl, vNor, wTexIndex )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L80) **if_statement** `if ( bColl )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L80) **return_statement** `return TRUE;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L81) **return_statement** `return FALSE;`


### DxAABBCollision::Save — [L84–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L84-L101)

`void DxAABBCollision::Save ( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L86) **binary_expression** `SFile << m_vMax`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L87) **binary_expression** `SFile << m_vMin`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L89) **call_expression** `m_mapIndexTex.size()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L89) **cast_expression** `(int)m_mapIndexTex.size()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L89) **init_declarator** `nSize = (int)m_mapIndexTex.size()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L91) **binary_expression** `SFile << nSize`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L93) **call_expression** `m_mapIndexTex.begin()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L93) **init_declarator** `iter = m_mapIndexTex.begin()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L94) **binary_expression** `iter!=m_mapIndexTex.end()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L94) **call_expression** `m_mapIndexTex.end()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L94) **for_statement** `for( ; iter!=m_mapIndexTex.end(); ++iter )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L94) **update_expression** `++iter`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L96) **binary_expression** `SFile << (*iter).first`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L97) **binary_expression** `SFile << (*iter).second`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L100) **call_expression** `NSCOLLISIONMAP::SaveTree ( SFile, m_pTree )`


### DxAABBCollision::Load — [L103–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L103-L124)

`void DxAABBCollision::Load ( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L105) **call_expression** `CleanUp()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L107) **binary_expression** `SFile >> m_vMax`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L108) **binary_expression** `SFile >> m_vMin`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L111) **binary_expression** `SFile >> nSize`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L115) **binary_expression** `i<nSize`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L115) **for_statement** `for ( int i=0; i<nSize; ++i )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L115) **init_declarator** `i=0`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L115) **update_expression** `++i`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L117) **binary_expression** `SFile >> nCount`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L118) **binary_expression** `SFile >> szName`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L120) **call_expression** `m_mapIndexTex.insert( std::make_pair(nCount,szName.c_str()) )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L120) **call_expression** `std::make_pair(nCount,szName.c_str())`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L120) **call_expression** `szName.c_str()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L123) **call_expression** `NSCOLLISIONMAP::LoadTree ( SFile, m_pTree )`


### IsFaceFront — [L131–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L131-L143)

`BOOL IsFaceFront ( D3DXVECTOR3* pSrc, const D3DXPLANE& sPlane )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L133) **init_declarator** `nCount = 0`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L135) **binary_expression** `i<3`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L135) **for_statement** `for ( DWORD i=0; i<3; ++i )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L135) **init_declarator** `i=0`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L135) **update_expression** `++i`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L137) **assignment_expression** `fResult = D3DXPlaneDotCoord ( &sPlane, &pSrc[i] )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L137) **call_expression** `D3DXPlaneDotCoord ( &sPlane, &pSrc[i] )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L138) **binary_expression** `fResult > 0.f`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L138) **if_statement** `if ( fResult > 0.f )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L138) **update_expression** `++nCount`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L141) **binary_expression** `nCount>=2`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L141) **if_statement** `if ( nCount>=2 )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L141) **return_statement** `return TRUE;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L142) **return_statement** `return FALSE;`


### DivideFace — [L145–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L145-L173)

`void DivideFace ( D3DXVECTOR3* pSrc, D3DXVECTOR3* pLeft, D3DXVECTOR3* pRight, WORD* pSrcIndex, WORD* pIndexL, WORD* pIndexR, DWORD dwFace, DWORD& dwLeft, DWORD& dwRight, const D3DXPLANE& sPlane )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L148) **assignment_expression** `dwLeft = 0`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L149) **assignment_expression** `dwRight = 0`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L151) **binary_expression** `i<dwFace`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L151) **for_statement** `for ( DWORD i=0; i<dwFace; ++i )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L151) **init_declarator** `i=0`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L151) **update_expression** `++i`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L154) **binary_expression** `i*3`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L154) **call_expression** `IsFaceFront ( &pSrc[i*3], sPlane )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L154) **if_statement** `if ( IsFaceFront ( &pSrc[i*3], sPlane ) )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L156) **assignment_expression** `pIndexL[dwLeft] = pSrcIndex[i]`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L158) **assignment_expression** `pLeft[(dwLeft*3)+0] = pSrc[(i*3)+0]`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L158) **binary_expression** `(dwLeft*3)+0`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L158) **binary_expression** `(i*3)+0`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L158) **binary_expression** `dwLeft*3`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L158) **binary_expression** `i*3`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L159) **assignment_expression** `pLeft[(dwLeft*3)+1] = pSrc[(i*3)+1]`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L159) **binary_expression** `(dwLeft*3)+1`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L159) **binary_expression** `(i*3)+1`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L159) **binary_expression** `dwLeft*3`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L159) **binary_expression** `i*3`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L160) **assignment_expression** `pLeft[(dwLeft*3)+2] = pSrc[(i*3)+2]`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L160) **binary_expression** `(dwLeft*3)+2`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L160) **binary_expression** `(i*3)+2`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L160) **binary_expression** `dwLeft*3`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L160) **binary_expression** `i*3`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L161) **update_expression** `++dwLeft`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L165) **assignment_expression** `pIndexR[dwRight] = pSrcIndex[i]`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L167) **assignment_expression** `pRight[(dwRight*3)+0] = pSrc[(i*3)+0]`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L167) **binary_expression** `(dwRight*3)+0`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L167) **binary_expression** `(i*3)+0`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L167) **binary_expression** `dwRight*3`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L167) **binary_expression** `i*3`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L168) **assignment_expression** `pRight[(dwRight*3)+1] = pSrc[(i*3)+1]`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L168) **binary_expression** `(dwRight*3)+1`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L168) **binary_expression** `(i*3)+1`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L168) **binary_expression** `dwRight*3`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L168) **binary_expression** `i*3`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L169) **assignment_expression** `pRight[(dwRight*3)+2] = pSrc[(i*3)+2]`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L169) **binary_expression** `(dwRight*3)+2`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L169) **binary_expression** `(i*3)+2`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L169) **binary_expression** `dwRight*3`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L169) **binary_expression** `i*3`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L170) **update_expression** `++dwRight`


### GetDividePOINT — [L175–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L175-L182)

`DWORD GetDividePOINT ( D3DXVECTOR3* pSrc, D3DXVECTOR3* pLeft, D3DXVECTOR3* pRight, WORD* pSrcIndex, WORD* pIndexL, WORD* pIndexR, DWORD dwFace, DWORD& dwLeft, DWORD& dwRight, const D3DXPLANE& sPlane )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L178) **call_expression** `DivideFace ( pSrc, pLeft, pRight, pSrcIndex, pIndexL, pIndexR, dwFace, dwLeft, dwRight, sPlane )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L180) **binary_expression** `dwLeft-dwRight`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L180) **binary_expression** `dwLeft>=dwRight`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L180) **if_statement** `if ( dwLeft>=dwRight )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L180) **return_statement** `return dwLeft-dwRight;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L181) **binary_expression** `dwRight-dwLeft`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L181) **return_statement** `return dwRight-dwLeft;`


### OptimizeDivide — [L184–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L184-L303)

`void OptimizeDivide ( DxFaceTree* pTree, D3DXVECTOR3* pLeft, D3DXVECTOR3* pRight, WORD* pIndexL, WORD* pIndexR, DWORD& dwLeft, DWORD& dwRight )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L186) **cast_expression** `(DWORD)INT_MAX`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L186) **init_declarator** `dwPOINT = (DWORD)INT_MAX`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L188) **init_declarator** `dwLeftFace = 0`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L189) **init_declarator** `dwRightFace = 0`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L190) **binary_expression** `pTree->dwFace*3`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L190) **init_declarator** `* pLeftVertex = new D3DXVECTOR3[pTree->dwFace*3]`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L190) **new_expression** `new D3DXVECTOR3[pTree->dwFace*3]`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L191) **binary_expression** `pTree->dwFace*3`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L191) **init_declarator** `* pRightVertex = new D3DXVECTOR3[pTree->dwFace*3]`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L191) **new_expression** `new D3DXVECTOR3[pTree->dwFace*3]`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L192) **init_declarator** `* pLeftIndex = new WORD[pTree->dwFace]`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L192) **new_expression** `new WORD[pTree->dwFace]`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L193) **init_declarator** `* pRightIndex = new WORD[pTree->dwFace]`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L193) **new_expression** `new WORD[pTree->dwFace]`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L196) **init_declarator** `vCenter = pTree->vMin`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L197) **assignment_expression** `vCenter.x += (pTree->fDisX*0.5f)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L197) **binary_expression** `pTree->fDisX*0.5f`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L198) **assignment_expression** `vCenter.y += (pTree->fDisY*0.5f)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L198) **binary_expression** `pTree->fDisY*0.5f`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L199) **assignment_expression** `vCenter.z += (pTree->fDisZ*0.5f)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L199) **binary_expression** `pTree->fDisZ*0.5f`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L201) **binary_expression** `pTree->fDisY>0.f`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L201) **if_statement** `if ( (pTree->fDisY>0.f) )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L203) **init_declarator** `v0 = vCenter`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L204) **init_declarator** `v1 = vCenter`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L205) **init_declarator** `v2 = vCenter`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L206) **assignment_expression** `v1.x += 1.f`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L207) **assignment_expression** `v2.z += 1.f`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L208) **call_expression** `D3DXPlaneFromPoints ( &sPlane, &v0, &v1, &v2 )`
- [L209–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L209-L218) **call_expression** `GetDividePOINT( pTree->pVertex, pLeftVertex, pRightVertex, pTree->pIndex, pLeftIndex, pRightIndex, pTree->dwFace, dwLeftFace, dwRightFace, sPlane )`
- [L209–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L209-L218) **init_declarator** `dwDivePoint = GetDividePOINT( pTree->pVertex, pLeftVertex, pRightVertex, pTree->pIndex, pLeftIndex, pRightIndex, pTree->dwFace, dwLeftFace, dwRightFace, sPlane )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L219) **binary_expression** `dwPOINT > dwDivePoint`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L219) **if_statement** `if ( dwPOINT > dwDivePoint )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L221) **binary_expression** `sizeof(D3DXVECTOR3)*dwLeftFace`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L221) **binary_expression** `sizeof(D3DXVECTOR3)*dwLeftFace*3`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L221) **call_expression** `memcpy ( pLeft, pLeftVertex, sizeof(D3DXVECTOR3)*dwLeftFace*3 )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L221) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L222) **binary_expression** `sizeof(D3DXVECTOR3)*dwRightFace`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L222) **binary_expression** `sizeof(D3DXVECTOR3)*dwRightFace*3`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L222) **call_expression** `memcpy ( pRight, pRightVertex, sizeof(D3DXVECTOR3)*dwRightFace*3 )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L222) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L223) **binary_expression** `sizeof(WORD)*dwLeftFace`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L223) **call_expression** `memcpy ( pIndexL, pLeftIndex, sizeof(WORD)*dwLeftFace )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L223) **sizeof_expression** `sizeof(WORD)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L224) **binary_expression** `sizeof(WORD)*dwRightFace`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L224) **call_expression** `memcpy ( pIndexR, pRightIndex, sizeof(WORD)*dwRightFace )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L224) **sizeof_expression** `sizeof(WORD)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L225) **assignment_expression** `dwLeft = dwLeftFace`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L226) **assignment_expression** `dwRight = dwRightFace`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L228) **assignment_expression** `dwPOINT = dwDivePoint`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L230) **binary_expression** `dwPOINT <= 1`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L230) **goto_statement** `goto _RETURN;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L230) **if_statement** `if ( dwPOINT <= 1 )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L233) **binary_expression** `pTree->fDisZ>0.f`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L233) **if_statement** `if ( (pTree->fDisZ>0.f) )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L235) **init_declarator** `v0 = vCenter`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L236) **init_declarator** `v1 = vCenter`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L237) **init_declarator** `v2 = vCenter`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L238) **assignment_expression** `v1.x += 1.f`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L239) **assignment_expression** `v2.y += 1.f`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L240) **call_expression** `D3DXPlaneFromPoints ( &sPlane, &v0, &v1, &v2 )`
- [L241–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L241-L250) **call_expression** `GetDividePOINT( pTree->pVertex, pLeftVertex, pRightVertex, pTree->pIndex, pLeftIndex, pRightIndex, pTree->dwFace, dwLeftFace, dwRightFace, sPlane )`
- [L241–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L241-L250) **init_declarator** `dwDivePoint = GetDividePOINT( pTree->pVertex, pLeftVertex, pRightVertex, pTree->pIndex, pLeftIndex, pRightIndex, pTree->dwFace, dwLeftFace, dwRightFace, sPlane )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L251) **binary_expression** `dwPOINT > dwDivePoint`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L251) **if_statement** `if ( dwPOINT > dwDivePoint )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L253) **binary_expression** `sizeof(D3DXVECTOR3)*dwLeftFace`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L253) **binary_expression** `sizeof(D3DXVECTOR3)*dwLeftFace*3`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L253) **call_expression** `memcpy ( pLeft, pLeftVertex, sizeof(D3DXVECTOR3)*dwLeftFace*3 )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L253) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L254) **binary_expression** `sizeof(D3DXVECTOR3)*dwRightFace`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L254) **binary_expression** `sizeof(D3DXVECTOR3)*dwRightFace*3`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L254) **call_expression** `memcpy ( pRight, pRightVertex, sizeof(D3DXVECTOR3)*dwRightFace*3 )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L254) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L255) **binary_expression** `sizeof(WORD)*dwLeftFace`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L255) **call_expression** `memcpy ( pIndexL, pLeftIndex, sizeof(WORD)*dwLeftFace )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L255) **sizeof_expression** `sizeof(WORD)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L256) **binary_expression** `sizeof(WORD)*dwRightFace`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L256) **call_expression** `memcpy ( pIndexR, pRightIndex, sizeof(WORD)*dwRightFace )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L256) **sizeof_expression** `sizeof(WORD)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L257) **assignment_expression** `dwLeft = dwLeftFace`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L258) **assignment_expression** `dwRight = dwRightFace`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L260) **assignment_expression** `dwPOINT = dwDivePoint`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L262) **binary_expression** `dwPOINT <= 1`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L262) **goto_statement** `goto _RETURN;`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L262) **if_statement** `if ( dwPOINT <= 1 )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L265) **binary_expression** `pTree->fDisX>0.f`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L265) **if_statement** `if ( (pTree->fDisX>0.f) )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L267) **init_declarator** `v0 = vCenter`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L268) **init_declarator** `v1 = vCenter`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L269) **init_declarator** `v2 = vCenter`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L270) **assignment_expression** `v1.z += 1.f`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L271) **assignment_expression** `v2.y += 1.f`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L272) **call_expression** `D3DXPlaneFromPoints ( &sPlane, &v0, &v1, &v2 )`
- [L273–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L273-L282) **call_expression** `GetDividePOINT( pTree->pVertex, pLeftVertex, pRightVertex, pTree->pIndex, pLeftIndex, pRightIndex, pTree->dwFace, dwLeftFace, dwRightFace, sPlane )`
- [L273–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L273-L282) **init_declarator** `dwDivePoint = GetDividePOINT( pTree->pVertex, pLeftVertex, pRightVertex, pTree->pIndex, pLeftIndex, pRightIndex, pTree->dwFace, dwLeftFace, dwRightFace, sPlane )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L283) **binary_expression** `dwPOINT > dwDivePoint`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L283) **if_statement** `if ( dwPOINT > dwDivePoint )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L285) **binary_expression** `sizeof(D3DXVECTOR3)*dwLeftFace`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L285) **binary_expression** `sizeof(D3DXVECTOR3)*dwLeftFace*3`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L285) **call_expression** `memcpy ( pLeft, pLeftVertex, sizeof(D3DXVECTOR3)*dwLeftFace*3 )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L285) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L286) **binary_expression** `sizeof(D3DXVECTOR3)*dwRightFace`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L286) **binary_expression** `sizeof(D3DXVECTOR3)*dwRightFace*3`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L286) **call_expression** `memcpy ( pRight, pRightVertex, sizeof(D3DXVECTOR3)*dwRightFace*3 )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L286) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L287) **binary_expression** `sizeof(WORD)*dwLeftFace`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L287) **call_expression** `memcpy ( pIndexL, pLeftIndex, sizeof(WORD)*dwLeftFace )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L287) **sizeof_expression** `sizeof(WORD)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L288) **binary_expression** `sizeof(WORD)*dwRightFace`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L288) **call_expression** `memcpy ( pIndexR, pRightIndex, sizeof(WORD)*dwRightFace )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L288) **sizeof_expression** `sizeof(WORD)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L289) **assignment_expression** `dwLeft = dwLeftFace`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L290) **assignment_expression** `dwRight = dwRightFace`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L292) **assignment_expression** `dwPOINT = dwDivePoint`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L294) **binary_expression** `dwPOINT <= 1`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L294) **goto_statement** `goto _RETURN;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L294) **if_statement** `if ( dwPOINT <= 1 )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L299) **call_expression** `SAFE_DELETE_ARRAY ( pLeftVertex )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L300) **call_expression** `SAFE_DELETE_ARRAY ( pRightVertex )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L301) **call_expression** `SAFE_DELETE_ARRAY ( pLeftIndex )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L302) **call_expression** `SAFE_DELETE_ARRAY ( pRightIndex )`


### MakeCollisionMap — [L305–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L305-L400)

`void MakeCollisionMap ( DxFaceTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L308) **binary_expression** `pTree->dwFace<=1`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L308) **if_statement** `if ( pTree->dwFace<=1 )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L308) **return_statement** `return;`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L312) **init_declarator** `dwLeftFace = 0`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L313) **init_declarator** `dwRightFace = 0`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L314) **binary_expression** `pTree->dwFace*3`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L314) **init_declarator** `* pLeftVertex = new D3DXVECTOR3[pTree->dwFace*3]`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L314) **new_expression** `new D3DXVECTOR3[pTree->dwFace*3]`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L315) **binary_expression** `pTree->dwFace*3`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L315) **init_declarator** `* pRightVertex = new D3DXVECTOR3[pTree->dwFace*3]`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L315) **new_expression** `new D3DXVECTOR3[pTree->dwFace*3]`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L316) **init_declarator** `* pLeftIndex = new WORD[pTree->dwFace]`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L316) **new_expression** `new WORD[pTree->dwFace]`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L317) **init_declarator** `* pRightIndex = new WORD[pTree->dwFace]`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L317) **new_expression** `new WORD[pTree->dwFace]`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L318) **call_expression** `OptimizeDivide ( pTree, pLeftVertex, pRightVertex, pLeftIndex, pRightIndex, dwLeftFace, dwRightFace )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L321) **binary_expression** `!dwLeftFace \|\| !dwRightFace`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L321) **if_statement** `if ( !dwLeftFace \|\| !dwRightFace )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L321) **unary_expression** `!dwLeftFace`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L321) **unary_expression** `!dwRightFace`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L323) **call_expression** `SAFE_DELETE_ARRAY ( pLeftVertex )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L324) **call_expression** `SAFE_DELETE_ARRAY ( pRightVertex )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L325) **call_expression** `SAFE_DELETE_ARRAY ( pLeftIndex )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L326) **call_expression** `SAFE_DELETE_ARRAY ( pRightIndex )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L327) **return_statement** `return;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L331) **call_expression** `D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L331) **init_declarator** `vMax_L = D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L331) **unary_expression** `-FLT_MAX`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L332) **call_expression** `D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L332) **init_declarator** `vMin_L = D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L333) **binary_expression** `dwLeftFace*3`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L333) **binary_expression** `i<dwLeftFace*3`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L333) **for_statement** `for ( DWORD i=0; i<dwLeftFace*3; ++i )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L333) **init_declarator** `i=0`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L333) **update_expression** `++i`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L335) **assignment_expression** `vMax_L.x = pLeftVertex[i].x`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L335) **binary_expression** `vMax_L.x < pLeftVertex[i].x`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L335) **if_statement** `if ( vMax_L.x < pLeftVertex[i].x )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L336) **assignment_expression** `vMax_L.y = pLeftVertex[i].y`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L336) **binary_expression** `vMax_L.y < pLeftVertex[i].y`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L336) **if_statement** `if ( vMax_L.y < pLeftVertex[i].y )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L337) **assignment_expression** `vMax_L.z = pLeftVertex[i].z`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L337) **binary_expression** `vMax_L.z < pLeftVertex[i].z`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L337) **if_statement** `if ( vMax_L.z < pLeftVertex[i].z )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L339) **assignment_expression** `vMin_L.x = pLeftVertex[i].x`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L339) **binary_expression** `vMin_L.x > pLeftVertex[i].x`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L339) **if_statement** `if ( vMin_L.x > pLeftVertex[i].x )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L340) **assignment_expression** `vMin_L.y = pLeftVertex[i].y`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L340) **binary_expression** `vMin_L.y > pLeftVertex[i].y`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L340) **if_statement** `if ( vMin_L.y > pLeftVertex[i].y )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L341) **assignment_expression** `vMin_L.z = pLeftVertex[i].z`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L341) **binary_expression** `vMin_L.z > pLeftVertex[i].z`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L341) **if_statement** `if ( vMin_L.z > pLeftVertex[i].z )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L344) **call_expression** `D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L344) **init_declarator** `vMax_R = D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L344) **unary_expression** `-FLT_MAX`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L345) **call_expression** `D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L345) **init_declarator** `vMin_R = D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L346) **binary_expression** `dwRightFace*3`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L346) **binary_expression** `i<dwRightFace*3`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L346) **for_statement** `for ( DWORD i=0; i<dwRightFace*3; ++i )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L346) **init_declarator** `i=0`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L346) **update_expression** `++i`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L348) **assignment_expression** `vMax_R.x = pRightVertex[i].x`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L348) **binary_expression** `vMax_R.x < pRightVertex[i].x`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L348) **if_statement** `if ( vMax_R.x < pRightVertex[i].x )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L349) **assignment_expression** `vMax_R.y = pRightVertex[i].y`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L349) **binary_expression** `vMax_R.y < pRightVertex[i].y`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L349) **if_statement** `if ( vMax_R.y < pRightVertex[i].y )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L350) **assignment_expression** `vMax_R.z = pRightVertex[i].z`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L350) **binary_expression** `vMax_R.z < pRightVertex[i].z`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L350) **if_statement** `if ( vMax_R.z < pRightVertex[i].z )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L352) **assignment_expression** `vMin_R.x = pRightVertex[i].x`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L352) **binary_expression** `vMin_R.x > pRightVertex[i].x`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L352) **if_statement** `if ( vMin_R.x > pRightVertex[i].x )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L353) **assignment_expression** `vMin_R.y = pRightVertex[i].y`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L353) **binary_expression** `vMin_R.y > pRightVertex[i].y`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L353) **if_statement** `if ( vMin_R.y > pRightVertex[i].y )`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L354) **assignment_expression** `vMin_R.z = pRightVertex[i].z`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L354) **binary_expression** `vMin_R.z > pRightVertex[i].z`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L354) **if_statement** `if ( vMin_R.z > pRightVertex[i].z )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L358) **binary_expression** `(vMax_L.x==vMax_R.x) && (vMax_L.y==vMax_R.y)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L358) **binary_expression** `(vMax_L.x==vMax_R.x) && (vMax_L.y==vMax_R.y) && (vMax_L.z==vMax_R.z)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L358) **binary_expression** `vMax_L.x==vMax_R.x`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L358) **binary_expression** `vMax_L.y==vMax_R.y`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L358) **binary_expression** `vMax_L.z==vMax_R.z`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L358) **if_statement** `if ( (vMax_L.x==vMax_R.x) && (vMax_L.y==vMax_R.y) && (vMax_L.z==vMax_R.z) && (vMin_L.x==vMin_R.x) && (vMin_L.y==vMin_R.y) && (vMin_L.z==vMin_R.z) )`
- [L358–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L358-L359) **binary_expression** `(vMax_L.x==vMax_R.x) && (vMax_L.y==vMax_R.y) && (vMax_L.z==vMax_R.z) && (vMin_L.x==vMin_R.x)`
- [L358–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L358-L359) **binary_expression** `(vMax_L.x==vMax_R.x) && (vMax_L.y==vMax_R.y) && (vMax_L.z==vMax_R.z) && (vMin_L.x==vMin_R.x) && (vMin_L.y==vMin_R.y)`
- [L358–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L358-L359) **binary_expression** `(vMax_L.x==vMax_R.x) && (vMax_L.y==vMax_R.y) && (vMax_L.z==vMax_R.z) && (vMin_L.x==vMin_R.x) && (vMin_L.y==vMin_R.y) && (vMin_L.z==vMin_R.z)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L359) **binary_expression** `vMin_L.x==vMin_R.x`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L359) **binary_expression** `vMin_L.y==vMin_R.y`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L359) **binary_expression** `vMin_L.z==vMin_R.z`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L363) **call_expression** `SAFE_DELETE_ARRAY ( pLeftVertex )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L364) **call_expression** `SAFE_DELETE_ARRAY ( pRightVertex )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L365) **call_expression** `SAFE_DELETE_ARRAY ( pLeftIndex )`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L366) **call_expression** `SAFE_DELETE_ARRAY ( pRightIndex )`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L367) **return_statement** `return;`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L371) **call_expression** `SAFE_DELETE_ARRAY ( pTree->pVertex )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L372) **call_expression** `SAFE_DELETE_ARRAY ( pTree->pIndex )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L373) **assignment_expression** `pTree->dwFace = 0`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L376) **assignment_expression** `pTree->pLeftChild = new DxFaceTree`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L376) **new_expression** `new DxFaceTree`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L377) **assignment_expression** `pTree->pLeftChild->vMax = vMax_L`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L378) **assignment_expression** `pTree->pLeftChild->vMin = vMin_L`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L379) **assignment_expression** `pTree->pLeftChild->fDisX = vMax_L.x - vMin_L.x`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L379) **binary_expression** `vMax_L.x - vMin_L.x`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L380) **assignment_expression** `pTree->pLeftChild->fDisY = vMax_L.y - vMin_L.y`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L380) **binary_expression** `vMax_L.y - vMin_L.y`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L381) **assignment_expression** `pTree->pLeftChild->fDisZ = vMax_L.z - vMin_L.z`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L381) **binary_expression** `vMax_L.z - vMin_L.z`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L382) **assignment_expression** `pTree->pLeftChild->pVertex = pLeftVertex`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L383) **assignment_expression** `pTree->pLeftChild->pIndex = pLeftIndex`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L384) **assignment_expression** `pTree->pLeftChild->dwFace = dwLeftFace`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L386) **call_expression** `MakeCollisionMap ( pTree->pLeftChild )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L389) **assignment_expression** `pTree->pRightChild = new DxFaceTree`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L389) **new_expression** `new DxFaceTree`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L390) **assignment_expression** `pTree->pRightChild->vMax = vMax_R`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L391) **assignment_expression** `pTree->pRightChild->vMin = vMin_R`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L392) **assignment_expression** `pTree->pRightChild->fDisX = vMax_R.x - vMin_R.x`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L392) **binary_expression** `vMax_R.x - vMin_R.x`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L393) **assignment_expression** `pTree->pRightChild->fDisY = vMax_R.y - vMin_R.y`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L393) **binary_expression** `vMax_R.y - vMin_R.y`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L394) **assignment_expression** `pTree->pRightChild->fDisZ = vMax_R.z - vMin_R.z`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L394) **binary_expression** `vMax_R.z - vMin_R.z`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L395) **assignment_expression** `pTree->pRightChild->pVertex = pRightVertex`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L396) **assignment_expression** `pTree->pRightChild->pIndex = pRightIndex`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L397) **assignment_expression** `pTree->pRightChild->dwFace = dwRightFace`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L399) **call_expression** `MakeCollisionMap ( pTree->pRightChild )`


### MakeCollisionMap — [L402–436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L402-L436)

`void MakeCollisionMap ( PDXFACETREE& pTree, D3DXVECTOR3* pVertex, WORD* pIndex, DWORD dwFace )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L404) **call_expression** `D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L404) **init_declarator** `vMax = D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L404) **unary_expression** `-FLT_MAX`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L405) **call_expression** `D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L405) **init_declarator** `vMin = D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L406) **binary_expression** `dwFace*3`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L406) **binary_expression** `i<dwFace*3`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L406) **for_statement** `for ( DWORD i=0; i<dwFace*3; ++i )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L406) **init_declarator** `i=0`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L406) **update_expression** `++i`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L408) **assignment_expression** `vMax.x = pVertex[i].x`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L408) **binary_expression** `vMax.x < pVertex[i].x`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L408) **if_statement** `if ( vMax.x < pVertex[i].x )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L409) **assignment_expression** `vMax.y = pVertex[i].y`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L409) **binary_expression** `vMax.y < pVertex[i].y`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L409) **if_statement** `if ( vMax.y < pVertex[i].y )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L410) **assignment_expression** `vMax.z = pVertex[i].z`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L410) **binary_expression** `vMax.z < pVertex[i].z`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L410) **if_statement** `if ( vMax.z < pVertex[i].z )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L412) **assignment_expression** `vMin.x = pVertex[i].x`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L412) **binary_expression** `vMin.x > pVertex[i].x`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L412) **if_statement** `if ( vMin.x > pVertex[i].x )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L413) **assignment_expression** `vMin.y = pVertex[i].y`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L413) **binary_expression** `vMin.y > pVertex[i].y`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L413) **if_statement** `if ( vMin.y > pVertex[i].y )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L414) **assignment_expression** `vMin.z = pVertex[i].z`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L414) **binary_expression** `vMin.z > pVertex[i].z`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L414) **if_statement** `if ( vMin.z > pVertex[i].z )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L417) **assignment_expression** `pTree = new DxFaceTree`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L417) **new_expression** `new DxFaceTree`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L418) **assignment_expression** `pTree->vMax = vMax`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L419) **assignment_expression** `pTree->vMin = vMin`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L420) **assignment_expression** `pTree->fDisX = vMax.x - vMin.x`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L420) **binary_expression** `vMax.x - vMin.x`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L421) **assignment_expression** `pTree->fDisY = vMax.y - vMin.y`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L421) **binary_expression** `vMax.y - vMin.y`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L422) **assignment_expression** `pTree->fDisZ = vMax.z - vMin.z`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L422) **binary_expression** `vMax.z - vMin.z`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L423) **assignment_expression** `pTree->pVertex = new D3DXVECTOR3[dwFace*3]`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L423) **binary_expression** `dwFace*3`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L423) **new_expression** `new D3DXVECTOR3[dwFace*3]`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L424) **binary_expression** `dwFace*3`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L424) **binary_expression** `i<dwFace*3`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L424) **for_statement** `for ( DWORD i=0; i<dwFace*3; ++i )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L424) **init_declarator** `i=0`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L424) **update_expression** `++i`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L426) **assignment_expression** `pTree->pVertex[i] = pVertex[i]`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L428) **assignment_expression** `pTree->pIndex = new WORD[dwFace]`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L428) **new_expression** `new WORD[dwFace]`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L429) **binary_expression** `i<dwFace`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L429) **for_statement** `for ( DWORD i=0; i<dwFace; ++i )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L429) **init_declarator** `i=0`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L429) **update_expression** `++i`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L431) **assignment_expression** `pTree->pIndex[i] = pIndex[i]`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L433) **assignment_expression** `pTree->dwFace = dwFace`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L435) **call_expression** `MakeCollisionMap ( pTree )`


### MakeStaticMesh2 — [L441–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L441-L507)

`void MakeStaticMesh2 ( VERTEX* pVertices, DWORD* pIndices, DWORD dwFaceCount, D3DXMATRIX& matWorld, LPD3DXVECTOR3& pVertex, LPWORD& pIndex, DWORD& dwFaces, int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L443) **if_statement** `if ( !dwFaces )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L443) **unary_expression** `!dwFaces`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L445) **assignment_expression** `dwFaces = dwFaceCount`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L446) **call_expression** `SAFE_DELETE_ARRAY ( pVertex )`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L447) **assignment_expression** `pVertex = new D3DXVECTOR3[dwFaces*3]`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L447) **binary_expression** `dwFaces*3`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L447) **new_expression** `new D3DXVECTOR3[dwFaces*3]`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L448) **assignment_expression** `pIndex = new WORD[dwFaces]`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L448) **new_expression** `new WORD[dwFaces]`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L450) **init_declarator** `dwCount=0`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L452) **binary_expression** `i<dwFaceCount`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L452) **for_statement** `for ( DWORD i=0; i<dwFaceCount; ++i )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L452) **init_declarator** `i=0`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L452) **update_expression** `++i`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L454) **assignment_expression** `pIndex[i] = nIndex`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L456) **binary_expression** `(i*3)+0`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L456) **binary_expression** `i*3`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L456) **call_expression** `D3DXVec3TransformCoord ( &pVertex[dwCount], &pVertices[pIndices[(i*3)+0]].vPos, &matWorld )`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L457) **update_expression** `++dwCount`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L459) **binary_expression** `(i*3)+1`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L459) **binary_expression** `i*3`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L459) **call_expression** `D3DXVec3TransformCoord ( &pVertex[dwCount], &pVertices[pIndices[(i*3)+1]].vPos, &matWorld )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L460) **update_expression** `++dwCount`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L462) **binary_expression** `(i*3)+2`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L462) **binary_expression** `i*3`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L462) **call_expression** `D3DXVec3TransformCoord ( &pVertex[dwCount], &pVertices[pIndices[(i*3)+2]].vPos, &matWorld )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L463) **update_expression** `++dwCount`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L469) **init_declarator** `dwTempFaces = dwFaces`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L470) **binary_expression** `dwFaces*3`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L470) **init_declarator** `* pTempVertex = new D3DXVECTOR3[dwFaces*3]`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L470) **new_expression** `new D3DXVECTOR3[dwFaces*3]`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L471) **binary_expression** `sizeof(D3DXVECTOR3)*dwFaces`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L471) **binary_expression** `sizeof(D3DXVECTOR3)*dwFaces*3`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L471) **call_expression** `memcpy ( pTempVertex, pVertex, sizeof(D3DXVECTOR3)*dwFaces*3 )`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L471) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L473) **init_declarator** `* pTempIndex = new WORD[dwFaces]`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L473) **new_expression** `new WORD[dwFaces]`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L474) **binary_expression** `sizeof(WORD)*dwFaces`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L474) **call_expression** `memcpy ( pTempIndex, pIndex, sizeof(WORD)*dwFaces )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L474) **sizeof_expression** `sizeof(WORD)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L477) **assignment_expression** `dwFaces += dwFaceCount`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L478) **call_expression** `SAFE_DELETE_ARRAY ( pVertex )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L479) **assignment_expression** `pVertex = new D3DXVECTOR3[dwFaces*3]`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L479) **binary_expression** `dwFaces*3`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L479) **new_expression** `new D3DXVECTOR3[dwFaces*3]`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L480) **binary_expression** `sizeof(D3DXVECTOR3)*dwTempFaces`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L480) **binary_expression** `sizeof(D3DXVECTOR3)*dwTempFaces*3`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L480) **call_expression** `memcpy ( pVertex, pTempVertex, sizeof(D3DXVECTOR3)*dwTempFaces*3 )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L480) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L481) **call_expression** `SAFE_DELETE_ARRAY ( pTempVertex )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L483) **call_expression** `SAFE_DELETE_ARRAY ( pIndex )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L484) **assignment_expression** `pIndex = new WORD[dwFaces]`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L484) **new_expression** `new WORD[dwFaces]`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L485) **binary_expression** `sizeof(WORD)*dwTempFaces`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L485) **call_expression** `memcpy ( pIndex, pTempIndex, sizeof(WORD)*dwTempFaces )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L485) **sizeof_expression** `sizeof(WORD)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L486) **call_expression** `SAFE_DELETE_ARRAY ( pTempIndex )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L489) **init_declarator** `dwCountIndex=dwTempFaces`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L490) **binary_expression** `dwTempFaces*3`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L490) **init_declarator** `dwCount=dwTempFaces*3`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L492) **binary_expression** `i<dwFaceCount`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L492) **for_statement** `for ( DWORD i=0; i<dwFaceCount; ++i )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L492) **init_declarator** `i=0`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L492) **update_expression** `++i`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L494) **assignment_expression** `pIndex[dwCountIndex] = nIndex`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L495) **update_expression** `++dwCountIndex`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L497) **binary_expression** `(i*3)+0`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L497) **binary_expression** `i*3`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L497) **call_expression** `D3DXVec3TransformCoord ( &pVertex[dwCount], &pVertices[pIndices[(i*3)+0]].vPos, &matWorld )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L498) **update_expression** `++dwCount`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L500) **binary_expression** `(i*3)+1`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L500) **binary_expression** `i*3`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L500) **call_expression** `D3DXVec3TransformCoord ( &pVertex[dwCount], &pVertices[pIndices[(i*3)+1]].vPos, &matWorld )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L501) **update_expression** `++dwCount`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L503) **binary_expression** `(i*3)+2`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L503) **binary_expression** `i*3`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L503) **call_expression** `D3DXVec3TransformCoord ( &pVertex[dwCount], &pVertices[pIndices[(i*3)+2]].vPos, &matWorld )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L504) **update_expression** `++dwCount`


### MakeStaticMesh1 — [L509–574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L509-L574)

`void MakeStaticMesh1 ( DxMeshes* pMesh, D3DXMATRIX& matWorld, LPD3DXVECTOR3& pVertex, LPWORD& pIndex, DWORD& dwFace, MAPTEXINDEX& mapTexIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L511) **call_expression** `pMesh->m_pLocalMesh->GetNumFaces()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L511) **init_declarator** `dwFaces = pMesh->m_pLocalMesh->GetNumFaces()`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L513) **binary_expression** `dwFaces*3`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L513) **init_declarator** `* pIndices = new DWORD[dwFaces*3]`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L513) **new_expression** `new DWORD[dwFaces*3]`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L514) **binary_expression** `pMesh->m_pLocalMesh->GetOptions()&D3DXMESH_32BIT`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L514) **call_expression** `pMesh->m_pLocalMesh->GetOptions()`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L514) **if_statement** `if ( pMesh->m_pLocalMesh->GetOptions()&D3DXMESH_32BIT )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L517) **call_expression** `pMesh->m_pLocalMesh->LockIndexBuffer ( 0L, (VOID**)&pIndex32 )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L517) **cast_expression** `(VOID**)&pIndex32`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L518) **binary_expression** `sizeof(DWORD)*dwFaces`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L518) **binary_expression** `sizeof(DWORD)*dwFaces*3`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L518) **call_expression** `memcpy ( pIndices, pIndex32, sizeof(DWORD)*dwFaces*3 )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L518) **sizeof_expression** `sizeof(DWORD)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L519) **call_expression** `pMesh->m_pLocalMesh->UnlockIndexBuffer ()`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L524) **call_expression** `pMesh->m_pLocalMesh->LockIndexBuffer ( 0L, (VOID**)&pIndex16 )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L524) **cast_expression** `(VOID**)&pIndex16`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L525) **binary_expression** `dwFaces*3`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L525) **binary_expression** `i<dwFaces*3`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L525) **for_statement** `for ( DWORD i=0; i<dwFaces*3; ++i )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L525) **init_declarator** `i=0`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L525) **update_expression** `++i`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L527) **assignment_expression** `pIndices[i] = (DWORD)pIndex16[i]`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L527) **cast_expression** `(DWORD)pIndex16[i]`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L529) **call_expression** `pMesh->m_pLocalMesh->UnlockIndexBuffer ()`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L533) **call_expression** `pMesh->m_pLocalMesh->LockVertexBuffer ( 0L, (VOID**)&pVertices )`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L533) **cast_expression** `(VOID**)&pVertices`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L536) **call_expression** `pMesh->m_pLocalMesh->GetAttributeTable ( NULL, &dwAttibTableSize )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L537) **init_declarator** `pAttribTable = NULL`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L538) **assignment_expression** `pAttribTable = new D3DXATTRIBUTERANGE [ dwAttibTableSize ]`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L538) **new_expression** `new D3DXATTRIBUTERANGE [ dwAttibTableSize ]`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L539) **call_expression** `pMesh->m_pLocalMesh->GetAttributeTable ( pAttribTable, &dwAttibTableSize )`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L540) **binary_expression** `i<dwAttibTableSize`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L540) **for_statement** `for ( DWORD i=0; i<dwAttibTableSize; ++i )`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L540) **init_declarator** `i=0`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L540) **update_expression** `++i`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L542) **init_declarator** `szName[MAX_PATH] = "<string>"`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L543) **init_declarator** `dwAttribID = pAttribTable[i].AttribId`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L544) **call_expression** `StringCchCopy( szName, MAX_PATH, pMesh->strTextureFiles[dwAttribID].GetString() )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L544) **call_expression** `pMesh->strTextureFiles[dwAttribID].GetString()`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L546) **call_expression** `mapTexIndex.find( szName )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L546) **init_declarator** `iter = mapTexIndex.find( szName )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L547) **binary_expression** `iter != mapTexIndex.end()`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L547) **call_expression** `mapTexIndex.end()`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L547) **if_statement** `if ( iter != mapTexIndex.end() )`
- [L549–556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L549-L556) **call_expression** `MakeStaticMesh2( pVertices, pIndices + (pAttribTable[i].FaceStart*3), pAttribTable[i].FaceCount, matWorld, pVertex, pIndex, dwFace, (*iter).second )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L550) **binary_expression** `pAttribTable[i].FaceStart*3`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L550) **binary_expression** `pIndices + (pAttribTable[i].FaceStart*3)`
- [L560–567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L560-L567) **call_expression** `MakeStaticMesh2( pVertices, pIndices + (pAttribTable[i].FaceStart*3), pAttribTable[i].FaceCount, matWorld, pVertex, pIndex, dwFace, 0 )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L561) **binary_expression** `pAttribTable[i].FaceStart*3`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L561) **binary_expression** `pIndices + (pAttribTable[i].FaceStart*3)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L570) **call_expression** `pMesh->m_pLocalMesh->UnlockVertexBuffer()`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L572) **call_expression** `SAFE_DELETE_ARRAY ( pAttribTable )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L573) **call_expression** `SAFE_DELETE_ARRAY ( pIndices )`


### MakeStaticMesh — [L576–592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L576-L592)

`void MakeStaticMesh ( DxFrame *pframeCur, LPD3DXVECTOR3& pVertex, LPWORD& pIndex, DWORD& dwFace, MAPTEXINDEX& mapTexIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L578) **init_declarator** `* pMesh = pframeCur->pmsMeshs`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L579) **while_statement** `while ( pMesh )`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L581) **call_expression** `MakeStaticMesh1 ( pMesh, pframeCur->matCombined, pVertex, pIndex, dwFace, mapTexIndex )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L582) **assignment_expression** `pMesh = pMesh->pMeshNext`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L586) **init_declarator** `*pframeChild = pframeCur->pframeFirstChild`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L587) **binary_expression** `pframeChild != NULL`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L587) **while_statement** `while (pframeChild != NULL)`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L589) **call_expression** `MakeStaticMesh ( pframeChild, pVertex, pIndex, dwFace, mapTexIndex )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L590) **assignment_expression** `pframeChild = pframeChild->pframeSibling`


### CheckIndexTex — [L594–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L594-L630)

`void CheckIndexTex ( DxFrame *pframeCur, MAPTEXINDEX& mapTexIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L596) **init_declarator** `* pMesh = pframeCur->pmsMeshs`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L597) **while_statement** `while ( pMesh )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L600) **call_expression** `pMesh->m_pLocalMesh->LockVertexBuffer ( 0L, (VOID**)&pVertices )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L600) **cast_expression** `(VOID**)&pVertices`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L603) **call_expression** `pMesh->m_pLocalMesh->GetAttributeTable ( NULL, &dwAttibTableSize )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L605) **init_declarator** `pAttribTable = NULL`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L606) **assignment_expression** `pAttribTable = new D3DXATTRIBUTERANGE [ dwAttibTableSize ]`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L606) **new_expression** `new D3DXATTRIBUTERANGE [ dwAttibTableSize ]`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L607) **call_expression** `pMesh->m_pLocalMesh->GetAttributeTable ( pAttribTable, &dwAttibTableSize )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L608) **binary_expression** `i<dwAttibTableSize`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L608) **for_statement** `for ( DWORD i=0; i<dwAttibTableSize; ++i )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L608) **init_declarator** `i=0`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L608) **update_expression** `++i`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L610) **init_declarator** `szName[MAX_PATH] = "<string>"`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L611) **init_declarator** `dwAttribID = pAttribTable[i].AttribId`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L612) **call_expression** `StringCchCopy( szName, MAX_PATH, pMesh->strTextureFiles[dwAttribID].GetString() )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L612) **call_expression** `pMesh->strTextureFiles[dwAttribID].GetString()`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L614) **call_expression** `mapTexIndex.size()`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L614) **cast_expression** `(DWORD)mapTexIndex.size()`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L614) **init_declarator** `dwSize = (DWORD)mapTexIndex.size()`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L615) **call_expression** `mapTexIndex.insert ( std::make_pair(szName,dwSize) )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L615) **call_expression** `std::make_pair(szName,dwSize)`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L618) **call_expression** `pMesh->m_pLocalMesh->UnlockVertexBuffer()`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L620) **assignment_expression** `pMesh = pMesh->pMeshNext`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L624) **init_declarator** `*pframeChild = pframeCur->pframeFirstChild`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L625) **binary_expression** `pframeChild != NULL`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L625) **while_statement** `while (pframeChild != NULL)`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L627) **call_expression** `CheckIndexTex ( pframeChild, mapTexIndex )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L628) **assignment_expression** `pframeChild = pframeChild->pframeSibling`


### ExportCollision — [L632–658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L632-L658)

`void ExportCollision ( DxFrameMesh* pFrameMesh, LPD3DXVECTOR3& pVertex, LPWORD& pIndex, DWORD& dwFace, MAPINDEXTEX& mapIndexTex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L634) **call_expression** `SAFE_DELETE_ARRAY ( pVertex )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L635) **assignment_expression** `dwFace = 0`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L637) **call_expression** `pFrameMesh->GetFrameRoot()`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L637) **init_declarator** `* pFrameRoot = pFrameMesh->GetFrameRoot()`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L638) **if_statement** `if ( pFrameRoot )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L642) **call_expression** `CheckIndexTex ( pFrameRoot, mapTexIndex )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L645) **call_expression** `MakeStaticMesh ( pFrameRoot, pVertex, pIndex, dwFace, mapTexIndex )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L648) **call_expression** `mapIndexTex.clear()`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L649) **call_expression** `mapTexIndex.begin()`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L649) **init_declarator** `iter = mapTexIndex.begin()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L650) **binary_expression** `iter!=mapTexIndex.end()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L650) **call_expression** `mapTexIndex.end()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L650) **for_statement** `for ( ; iter!=mapTexIndex.end(); ++iter )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L650) **update_expression** `++iter`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L652) **call_expression** `(*iter).first.c_str()`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L652) **call_expression** `mapIndexTex.insert( std::make_pair( (*iter).second, (*iter).first.c_str() ) )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L652) **call_expression** `std::make_pair( (*iter).second, (*iter).first.c_str() )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L656) **call_expression** `mapTexIndex.clear()`


### IntersectTriangle — [L660–710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L660-L710)

`BOOL IntersectTriangle ( const D3DXVECTOR3& orig, const D3DXVECTOR3& dir, D3DXVECTOR3& v0, D3DXVECTOR3& v1, D3DXVECTOR3& v2, FLOAT* t, FLOAT* u, FLOAT* v )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L664) **binary_expression** `v1 - v0`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L664) **init_declarator** `edge1 = v1 - v0`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L665) **binary_expression** `v2 - v0`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L665) **init_declarator** `edge2 = v2 - v0`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L669) **call_expression** `D3DXVec3Cross( &pvec, &dir, &edge2 )`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L672) **call_expression** `D3DXVec3Dot( &edge1, &pvec )`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L672) **init_declarator** `det = D3DXVec3Dot( &edge1, &pvec )`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L675) **binary_expression** `det > 0`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L675) **if_statement** `if( det > 0 )`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L677) **assignment_expression** `tvec = orig - v0`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L677) **binary_expression** `orig - v0`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L681) **assignment_expression** `tvec = v0 - orig`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L681) **binary_expression** `v0 - orig`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L682) **assignment_expression** `det = -det`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L682) **unary_expression** `-det`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L685) **binary_expression** `det < 0.000001f`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L685) **if_statement** `if( det < 0.000001f )`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L686) **return_statement** `return FALSE;`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L689) **assignment_expression** `*u = D3DXVec3Dot( &tvec, &pvec )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L689) **call_expression** `D3DXVec3Dot( &tvec, &pvec )`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L690) **binary_expression** `*u < 0.0f`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L690) **binary_expression** `*u < 0.0f \|\| *u > det`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L690) **binary_expression** `*u > det`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L690) **if_statement** `if( *u < 0.0f \|\| *u > det )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L691) **return_statement** `return FALSE;`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L695) **call_expression** `D3DXVec3Cross( &qvec, &tvec, &edge1 )`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L698) **assignment_expression** `*v = D3DXVec3Dot( &dir, &qvec )`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L698) **call_expression** `D3DXVec3Dot( &dir, &qvec )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L699) **binary_expression** `*u + *v`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L699) **binary_expression** `*u + *v > det`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L699) **binary_expression** `*v < 0.0f`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L699) **binary_expression** `*v < 0.0f \|\| *u + *v > det`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L699) **if_statement** `if( *v < 0.0f \|\| *u + *v > det )`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L700) **return_statement** `return FALSE;`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L703) **assignment_expression** `*t = D3DXVec3Dot( &edge2, &qvec )`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L703) **call_expression** `D3DXVec3Dot( &edge2, &qvec )`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L704) **binary_expression** `1.0f / det`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L704) **init_declarator** `fInvDet = 1.0f / det`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L705) **assignment_expression** `*t *= fInvDet`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L706) **assignment_expression** `*u *= fInvDet`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L707) **assignment_expression** `*v *= fInvDet`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L709) **return_statement** `return TRUE;`


### CollisionLine — [L712–793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L712-L793)

`void CollisionLine ( DxFaceTree* pTree, const D3DXVECTOR3& vStart, const D3DXVECTOR3& vEnd, BOOL& bColl, D3DXVECTOR3 &vColl, D3DXVECTOR3 &vNor, WORD& wTexIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L714) **if_statement** `if ( !pTree )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L714) **return_statement** `return;`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L714) **unary_expression** `!pTree`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L717) **call_expression** `COLLISION::IsCollisionLineToAABB ( vStart, vEnd, pTree->vMax, pTree->vMin )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L717) **if_statement** `if ( !COLLISION::IsCollisionLineToAABB ( vStart, vEnd, pTree->vMax, pTree->vMin ) )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L717) **return_statement** `return;`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L717) **unary_expression** `!COLLISION::IsCollisionLineToAABB ( vStart, vEnd, pTree->vMax, pTree->vMin )`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L719) **if_statement** `if ( pTree->pVertex )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L723) **binary_expression** `vEnd - vStart`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L723) **init_declarator** `vDir = vEnd - vStart`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L724) **call_expression** `D3DXVec3Normalize ( &vDir, &vDir )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L725) **binary_expression** `i<pTree->dwFace`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L725) **for_statement** `for ( DWORD i=0; i<pTree->dwFace; ++i )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L725) **init_declarator** `i=0`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L725) **update_expression** `++i`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L728) **binary_expression** `i*3`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L728) **binary_expression** `i*3+0`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L728) **binary_expression** `i*3+1`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L728) **binary_expression** `i*3+2`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L728) **call_expression** `IntersectTriangle ( vStart, vDir, pTree->pVertex[i*3+0], pTree->pVertex[i*3+1], pTree->pVertex[i*3+2], &t, &u, &v )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L728) **if_statement** `if ( IntersectTriangle ( vStart, vDir, pTree->pVertex[i*3+0], pTree->pVertex[i*3+1], pTree->pVertex[i*3+2], &t, &u, &v ) )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L730) **assignment_expression** `bColl = TRUE`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L732) **assignment_expression** `vEdge1 = pTree->pVertex[i*3+1] - pTree->pVertex[i*3+0]`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L732) **binary_expression** `i*3`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L732) **binary_expression** `i*3+0`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L732) **binary_expression** `i*3+1`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L732) **binary_expression** `pTree->pVertex[i*3+1] - pTree->pVertex[i*3+0]`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L733) **assignment_expression** `vEdge2 = pTree->pVertex[i*3+2] - pTree->pVertex[i*3+0]`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L733) **binary_expression** `i*3`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L733) **binary_expression** `i*3+0`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L733) **binary_expression** `i*3+2`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L733) **binary_expression** `pTree->pVertex[i*3+2] - pTree->pVertex[i*3+0]`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L734) **assignment_expression** `vColl = pTree->pVertex[i*3+0] + (vEdge1*u) + (vEdge2*v)`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L734) **binary_expression** `i*3`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L734) **binary_expression** `i*3+0`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L734) **binary_expression** `pTree->pVertex[i*3+0] + (vEdge1*u)`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L734) **binary_expression** `pTree->pVertex[i*3+0] + (vEdge1*u) + (vEdge2*v)`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L734) **binary_expression** `vEdge1*u`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L734) **binary_expression** `vEdge2*v`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L736) **assignment_expression** `wTexIndex = pTree->pIndex[i]`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L738) **return_statement** `return;`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L741) **return_statement** `return;`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L744) **init_declarator** `bColl_1 = FALSE`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L745) **call_expression** `D3DXVECTOR3 ( 0.f,0.f,0.f )`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L745) **init_declarator** `vColl_1 = D3DXVECTOR3 ( 0.f,0.f,0.f )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L746) **call_expression** `D3DXVECTOR3 ( 0.f,1.f,0.f )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L746) **init_declarator** `vNor_1 = D3DXVECTOR3 ( 0.f,1.f,0.f )`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L747) **init_declarator** `bColl_2 = FALSE`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L748) **call_expression** `D3DXVECTOR3 ( 0.f,0.f,0.f )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L748) **init_declarator** `vColl_2 = D3DXVECTOR3 ( 0.f,0.f,0.f )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L749) **call_expression** `D3DXVECTOR3 ( 0.f,1.f,0.f )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L749) **init_declarator** `vNor_2 = D3DXVECTOR3 ( 0.f,1.f,0.f )`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L751) **call_expression** `CollisionLine ( pTree->pLeftChild, vStart, vEnd, bColl_1, vColl_1, vNor_1, wTexIndex )`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L751) **if_statement** `if ( pTree->pLeftChild )`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L752) **call_expression** `CollisionLine ( pTree->pRightChild, vStart, vEnd, bColl_2, vColl_2, vNor_2, wTexIndex )`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L752) **if_statement** `if ( pTree->pRightChild )`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L755) **binary_expression** `bColl_1 && bColl_2`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L755) **if_statement** `if ( bColl_1 && bColl_2 )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L757) **binary_expression** `vColl_1-vStart`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L757) **init_declarator** `vLength_1 = vColl_1-vStart`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L758) **binary_expression** `vColl_2-vStart`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L758) **init_declarator** `vLength_2 = vColl_2-vStart`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L759) **call_expression** `D3DXVec3Length ( &vLength_1 )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L759) **init_declarator** `fLength_1 = D3DXVec3Length ( &vLength_1 )`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L760) **call_expression** `D3DXVec3Length ( &vLength_2 )`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L760) **init_declarator** `fLength_2 = D3DXVec3Length ( &vLength_2 )`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L762) **binary_expression** `fLength_1 <= fLength_2`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp#L762) **if_statement** `if ( fLength_1 <= fLength_2 )`
