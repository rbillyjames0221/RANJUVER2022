# RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp

Source: [RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp)

- Encoding: `cp949`; lines: 169
- Parsed function definitions: 11; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L2) `algorithm` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L4) `../Common/StlFunctions.h` — relative-exact: [RanSource/Lib_Engine/Common/StlFunctions.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StlFunctions.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L5) `../Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L7) `./DxStaticPisMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxStaticPisMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L11-L12) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L10) `#ifdef _DEBUG`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L11) `#define new DEBUG_NEW`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L12) `#endif`

## Function list
- [L17–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L17-L24) `DxAABBPieceOBJ::DxAABBPieceOBJ() : vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), vMin(FLT_MAX,FLT_MAX,FLT_MAX), pStaticPisEdit(NULL), pNext(NULL)` → [`DxAABBPieceOBJ`](../../../symbols/f5.md#sym-f5eb235130b7904398174f41abffaa6176827ca0)
- [L26–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L26-L33) `DxAABBPieceOBJ::~DxAABBPieceOBJ()` → [`~DxAABBPieceOBJ`](../../../symbols/ca.md#sym-ca0e97c1cfe7f6063874883712b968fe11f6f9eb)
- [L35–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L35-L44) `void DxAABBPieceOBJ::Create ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szDir )` → [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L46–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L46-L74) `void DxAABBPieceOBJ::ModifyMaxMin ( D3DXVECTOR3& vMax, D3DXVECTOR3& vMin, const D3DXMATRIX& matWorld )` → [`ModifyMaxMin`](../../../symbols/f6.md#sym-f6be4c2f1b533b5e99f02eba323078847da9ba10)
- [L77–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L77-L82) `BOOL DxAABBPieceOBJ::IsCollisionLine ( const D3DXVECTOR3& vP1, const D3DXVECTOR3& vP2, D3DXVECTOR3 &vColl, D3DXVECTOR3 &vNor )` → [`IsCollisionLine`](../../../symbols/c6.md#sym-c6124d954187cd00825f111325ffd883da3cff1f)
- [L84–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L84-L90) `void DxAABBPieceOBJ::Save ( CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L92–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L92-L98) `void DxAABBPieceOBJ::Load ( CSerialFile& SFile )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L107–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L107-L114) `DxAABBPiece::DxAABBPiece() : vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), vMin(FLT_MAX,FLT_MAX,FLT_MAX), pAABBList(NULL), pAABBTree(NULL), pNext(NULL)` → [`DxAABBPiece`](../../../symbols/f1.md#sym-f1bbb87e87b99f10dd6112f824c44a0d40459ad5)
- [L116–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L116-L122) `DxAABBPiece::~DxAABBPiece()` → [`~DxAABBPiece`](../../../symbols/6f.md#sym-6fe5f067984ef30f160bd547269e38f73673eefa)
- [L124–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L124-L136) `BOOL DxAABBPiece::IsCollisionLine ( const D3DXVECTOR3& vP1, const D3DXVECTOR3& vP2, D3DXVECTOR3 &vColl, D3DXVECTOR3 &vNor, POBJAABB& pObj )` → [`IsCollisionLine`](../../../symbols/c6.md#sym-c6124d954187cd00825f111325ffd883da3cff1f)
- [L138–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L138-L169) `HRESULT DxAABBPiece::Render ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME& sCV )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)

### DxAABBPieceOBJ::DxAABBPieceOBJ — [L17–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L17-L24)

`DxAABBPieceOBJ::DxAABBPieceOBJ() : vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), vMin(FLT_MAX,FLT_MAX,FLT_MAX), pStaticPisEdit(NULL), pNext(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L18) **unary_expression** `-FLT_MAX`

### DxAABBPieceOBJ::~DxAABBPieceOBJ — [L26–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L26-L33)

`DxAABBPieceOBJ::~DxAABBPieceOBJ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L28) **call_expression** `DxPieceContainer::GetInstance()`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L28) **call_expression** `DxPieceContainer::GetInstance().ReleasePiece ( szSrcName.c_str() )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L28) **call_expression** `szSrcName.c_str()`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L29) **assignment_expression** `szSrcName = "<string>"`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L30) **call_expression** `D3DXMatrixIdentity ( &matWorld )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L32) **call_expression** `SAFE_DELETE ( pNext )`

### DxAABBPieceOBJ::Create — [L35–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L35-L44)

`void DxAABBPieceOBJ::Create ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szDir )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L37) **assignment_expression** `pStaticPisEdit = DxPieceContainer::GetInstance().LoadPiece ( pd3dDevice, szSrcName.c_str(), szDir )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L37) **call_expression** `DxPieceContainer::GetInstance()`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L37) **call_expression** `DxPieceContainer::GetInstance().LoadPiece ( pd3dDevice, szSrcName.c_str(), szDir )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L37) **call_expression** `szSrcName.c_str()`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L38) **if_statement** `if ( !pStaticPisEdit )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L38) **return_statement** `return;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L38) **unary_expression** `!pStaticPisEdit`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L40) **assignment_expression** `vMax = pStaticPisEdit->GetAABBMax()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L40) **call_expression** `pStaticPisEdit->GetAABBMax()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L41) **assignment_expression** `vMin = pStaticPisEdit->GetAABBMin()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L41) **call_expression** `pStaticPisEdit->GetAABBMin()`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L43) **call_expression** `ModifyMaxMin ( vMax, vMin, matWorld )`

### DxAABBPieceOBJ::ModifyMaxMin — [L46–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L46-L74)

`void DxAABBPieceOBJ::ModifyMaxMin ( D3DXVECTOR3& vMax, D3DXVECTOR3& vMin, const D3DXMATRIX& matWorld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L50) **assignment_expression** `vPos[0] = D3DXVECTOR3 ( vMax.x, vMax.y, vMax.z )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L50) **call_expression** `D3DXVECTOR3 ( vMax.x, vMax.y, vMax.z )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L51) **assignment_expression** `vPos[1] = D3DXVECTOR3 ( vMax.x, vMax.y, vMin.z )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L51) **call_expression** `D3DXVECTOR3 ( vMax.x, vMax.y, vMin.z )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L52) **assignment_expression** `vPos[2] = D3DXVECTOR3 ( vMax.x, vMin.y, vMax.z )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L52) **call_expression** `D3DXVECTOR3 ( vMax.x, vMin.y, vMax.z )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L53) **assignment_expression** `vPos[3] = D3DXVECTOR3 ( vMin.x, vMax.y, vMax.z )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L53) **call_expression** `D3DXVECTOR3 ( vMin.x, vMax.y, vMax.z )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L54) **assignment_expression** `vPos[4] = D3DXVECTOR3 ( vMax.x, vMin.y, vMin.z )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L54) **call_expression** `D3DXVECTOR3 ( vMax.x, vMin.y, vMin.z )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L55) **assignment_expression** `vPos[5] = D3DXVECTOR3 ( vMin.x, vMax.y, vMin.z )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L55) **call_expression** `D3DXVECTOR3 ( vMin.x, vMax.y, vMin.z )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L56) **assignment_expression** `vPos[6] = D3DXVECTOR3 ( vMin.x, vMin.y, vMax.z )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L56) **call_expression** `D3DXVECTOR3 ( vMin.x, vMin.y, vMax.z )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L57) **assignment_expression** `vPos[7] = D3DXVECTOR3 ( vMin.x, vMin.y, vMin.z )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L57) **call_expression** `D3DXVECTOR3 ( vMin.x, vMin.y, vMin.z )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L59) **assignment_expression** `vMax = D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L59) **call_expression** `D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L59) **unary_expression** `-FLT_MAX`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L60) **assignment_expression** `vMin = D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L60) **call_expression** `D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L62) **binary_expression** `i<8`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L62) **for_statement** `for ( DWORD i=0; i<8; ++i )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L62) **init_declarator** `i=0`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L62) **update_expression** `++i`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L64) **call_expression** `D3DXVec3TransformCoord ( &vPos[i], &vPos[i], &matWorld )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L66) **assignment_expression** `vMax.x = vPos[i].x`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L66) **binary_expression** `vMax.x < vPos[i].x`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L66) **if_statement** `if ( vMax.x < vPos[i].x )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L67) **assignment_expression** `vMax.y = vPos[i].y`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L67) **binary_expression** `vMax.y < vPos[i].y`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L67) **if_statement** `if ( vMax.y < vPos[i].y )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L68) **assignment_expression** `vMax.z = vPos[i].z`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L68) **binary_expression** `vMax.z < vPos[i].z`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L68) **if_statement** `if ( vMax.z < vPos[i].z )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L70) **assignment_expression** `vMin.x = vPos[i].x`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L70) **binary_expression** `vMin.x > vPos[i].x`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L70) **if_statement** `if ( vMin.x > vPos[i].x )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L71) **assignment_expression** `vMin.y = vPos[i].y`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L71) **binary_expression** `vMin.y > vPos[i].y`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L71) **if_statement** `if ( vMin.y > vPos[i].y )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L72) **assignment_expression** `vMin.z = vPos[i].z`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L72) **binary_expression** `vMin.z > vPos[i].z`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L72) **if_statement** `if ( vMin.z > vPos[i].z )`

### DxAABBPieceOBJ::IsCollisionLine — [L77–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L77-L82)

`BOOL DxAABBPieceOBJ::IsCollisionLine ( const D3DXVECTOR3& vP1, const D3DXVECTOR3& vP2, D3DXVECTOR3 &vColl, D3DXVECTOR3 &vNor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L81) **return_statement** `return TRUE;`

### DxAABBPieceOBJ::Save — [L84–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L84-L90)

`void DxAABBPieceOBJ::Save ( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L86) **binary_expression** `SFile << vMax`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L87) **binary_expression** `SFile << vMin`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L88) **binary_expression** `SFile << szSrcName`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L89) **call_expression** `SFile.WriteBuffer ( &matWorld, sizeof(D3DXMATRIX) )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L89) **sizeof_expression** `sizeof(D3DXMATRIX)`

### DxAABBPieceOBJ::Load — [L92–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L92-L98)

`void DxAABBPieceOBJ::Load ( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L94) **binary_expression** `SFile >> vMax`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L95) **binary_expression** `SFile >> vMin`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L96) **binary_expression** `SFile >> szSrcName`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L97) **call_expression** `SFile.ReadBuffer ( &matWorld, sizeof(D3DXMATRIX) )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L97) **sizeof_expression** `sizeof(D3DXMATRIX)`

### DxAABBPiece::DxAABBPiece — [L107–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L107-L114)

`DxAABBPiece::DxAABBPiece() : vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), vMin(FLT_MAX,FLT_MAX,FLT_MAX), pAABBList(NULL), pAABBTree(NULL), pNext(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L108) **unary_expression** `-FLT_MAX`

### DxAABBPiece::~DxAABBPiece — [L116–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L116-L122)

`DxAABBPiece::~DxAABBPiece()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L118) **call_expression** `SAFE_DELETE ( pAABBTree )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L119) **call_expression** `SAFE_DELETE ( pAABBList )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L121) **assignment_expression** `pNext = NULL`

### DxAABBPiece::IsCollisionLine — [L124–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L124-L136)

`BOOL DxAABBPiece::IsCollisionLine ( const D3DXVECTOR3& vP1, const D3DXVECTOR3& vP2, D3DXVECTOR3 &vColl, D3DXVECTOR3 &vNor, POBJAABB& pObj )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L126) **call_expression** `COLLISION::CollisionLineToTree( pAABBTree, vP1, vP2, pObj, vColl, vNor )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L128) **if_statement** `if ( pObj )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L128) **return_statement** `return TRUE;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L129) **return_statement** `return FALSE;`

### DxAABBPiece::Render — [L138–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L138-L169)

`HRESULT DxAABBPiece::Render ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME& sCV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L140) **if_statement** `if ( !pAABBList )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L140) **return_statement** `return S_OK;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L140) **unary_expression** `!pAABBList`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L168) **return_statement** `return S_OK;`

## Call-name cross-reference candidates
- [`CollisionLineToTree`](../../../symbols/38.md#sym-38176e39c53722c333919e5462771db2c9e600ca): [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L126)
- [`D3DXMatrixIdentity`](../../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L30)
- [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L51), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L52), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L53), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L54), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L55), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L56), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L57), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L59), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L60)
- [`D3DXVec3TransformCoord`](../../../symbols/dd.md#sym-dd068d78ad8c20d02997315585552bb0467d9c0c): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L64)
- [`GetAABBMax`](../../../symbols/03.md#sym-03f5cd6c3778efaad80d7dc8dbe5346b9d9e7465): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L40)
- [`GetAABBMin`](../../../symbols/43.md#sym-436fa76a67f19d248beb7262d0cffa0027172691): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L41)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L28), [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L37)
- [`LoadPiece`](../../../symbols/be.md#sym-be42e58443a527dbc568976848c16a3e810595c3): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L37)
- [`ModifyMaxMin`](../../../symbols/f6.md#sym-f6be4c2f1b533b5e99f02eba323078847da9ba10): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L43)
- [`ReadBuffer`](../../../symbols/f1.md#sym-f1e077638634abc3662a6f0c89d3f406f31baa23): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L97)
- [`ReleasePiece`](../../../symbols/56.md#sym-569ebc86a6896a6caa2fd8b76576b20c926cddab): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L28)
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L32), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L118), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L119)
- [`WriteBuffer`](../../../symbols/09.md#sym-09c7377b67eee34defdc1dd0804c879b090650d2): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L89)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L28), [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L37)

## Lexical fallback (review macro or parser coverage)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp#L35) `void DxAABBPieceOBJ::Create ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szDir )`
