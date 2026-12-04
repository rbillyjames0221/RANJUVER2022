# RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp

Source: [RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp)

- Encoding: `cp949`; lines: 698
- Parsed function definitions: 15; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L2) `algorithm` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L4) `../Common/StlFunctions.h` — relative-exact: [RanSource/Lib_Engine/Common/StlFunctions.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StlFunctions.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L5) `../Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L7) `../DxCommon/EDITMESHS.h` — relative-casefold: [RanSource/Lib_Engine/DxCommon/EditMeshs.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/EditMeshs.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L8) `../DxCommon/DxRenderStates.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxRenderStates.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L9) `./DxStaticPisMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxStaticPisMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.h)

## Types, fields, declarations, enumerators and macros
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L13-L14) **preproc_def** `#define new DEBUG_NEW`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L19) **declaration** `const DWORD DxPieceMan::VERSION = 0x100;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L21) **declaration** `D3DXVECTOR3 DxPieceMan::m_vPOINT = D3DXVECTOR3 ( 0.f, 0.f, 0.f );`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L22) **declaration** `D3DXVECTOR3 DxPieceMan::m_vROTATE = D3DXVECTOR3 ( 0.f, 0.f, 0.f );`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L23) **declaration** `D3DXVECTOR3 DxPieceMan::m_vSTARTPOS = D3DXVECTOR3 ( 0.f, 0.f, 0.f );`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L24) **declaration** `D3DXVECTOR3 DxPieceMan::m_vENDPOS = D3DXVECTOR3 ( 0.f, 0.f, 0.f );`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L25) **declaration** `D3DXMATRIX DxPieceMan::m_matWorld;`

## Conditional compilation and directives
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L12) `#ifdef _DEBUG`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L13) `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L14) `#endif`

## Function list
- [L27–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L27-L32) `DxPieceMan::DxPieceMan() : m_pAABBPieceTree(NULL), m_pSelectOBJ(NULL)` → [`DxPieceMan`](../../../symbols/33.md#sym-33799f098788c660e2e19f9566336c0e6700e728)
- [L34–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L34-L39) `DxPieceMan::~DxPieceMan()` → [`~DxPieceMan`](../../../symbols/a9.md#sym-a980ba24fe7a08a1f6088d21292f5641b20a8520)
- [L41–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L41-L72) `void DxPieceMan::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L74–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L74-L79) `HRESULT DxPieceMan::InitDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice)` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L81–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L81-L86) `HRESULT DxPieceMan::DeleteDeviceObjects()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L88–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L88-L160) `HRESULT DxPieceMan::Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L162–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L162-L194) `HRESULT DxPieceMan::Render_EDIT ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )` → [`Render_EDIT`](../../../symbols/55.md#sym-55b2dc3c36dd3466dec0c922817b0daa7f9688ed)
- [L196–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L196-L223) `HRESULT DxPieceMan::Render_SELECT ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )` → [`Render_SELECT`](../../../symbols/b8.md#sym-b853435089e2b5a26e707db53e0d5074ee184aef)
- [L225–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L225-L231) `void DxPieceMan::SetPisName ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szName )` → [`SetPisName`](../../../symbols/78.md#sym-78f4ada098ddcd745361e502ccf41fa5ea90e2d6)
- [L233–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L233-L237) `void DxPieceMan::SetPickRay ( D3DXVECTOR3& vPickRayOrig, D3DXVECTOR3& vPickRayDir )` → [`SetPickRay`](../../../symbols/f0.md#sym-f0d89e2ec71c694553cc97e85a8ff3066175894d)
- [L239–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L239-L261) `void DxPieceMan::SetLButtonClick ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`SetLButtonClick`](../../../symbols/03.md#sym-03558c059c9af0458be0d0f4b8cff1ac31282524)
- [L263–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L263-L305) `BOOL DxPieceMan::SetPiece ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szName, D3DXMATRIX& matWorld )` → [`SetPiece`](../../../symbols/55.md#sym-55fc0fd4486560dcb3cf80ca147f1f27157d690f)
- [L307–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L307-L337) `void DxPieceMan::Save ( const char* szName )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L339–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L339-L371) `void DxPieceMan::Load ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szName, const char* szDir )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L684–696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L684-L696) `void ConvertMAPtoList ( PDXAABBPIECE& pHead, MAPAABBPIECE& mapData )` → [`ConvertMAPtoList`](../../../symbols/c1.md#sym-c12805542a847373d767e435e54bee529b30f879)

### DxPieceMan::DxPieceMan — [L27–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L27-L32)

`DxPieceMan::DxPieceMan() : m_pAABBPieceTree(NULL), m_pSelectOBJ(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L31) **assignment_expression** `m_szName = "<string>"`

### DxPieceMan::~DxPieceMan — [L34–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L34-L39)

`DxPieceMan::~DxPieceMan()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L36) **call_expression** `DxPieceContainer::GetInstance()`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L36) **call_expression** `DxPieceContainer::GetInstance().ReleasePiece ( m_szNamePis.c_str() )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L36) **call_expression** `m_szNamePis.c_str()`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L38) **call_expression** `CleanUp()`

### DxPieceMan::CleanUp — [L41–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L41-L72)

`void DxPieceMan::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L43) **call_expression** `SAFE_DELETE ( m_pAABBPieceTree )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L44) **call_expression** `m_mapAABBPiece.begin()`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L44) **call_expression** `m_mapAABBPiece.end()`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L44) **call_expression** `std::for_each ( m_mapAABBPiece.begin(), m_mapAABBPiece.end(), std_afunc::DeleteMapObject() )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L44) **call_expression** `std_afunc::DeleteMapObject()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L45) **call_expression** `m_mapAABBPiece.clear()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L71) **assignment_expression** `m_pSelectOBJ = NULL`

### DxPieceMan::InitDeviceObjects — [L74–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L74-L79)

`HRESULT DxPieceMan::InitDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L76) **call_expression** `m_sLoadingThread.StartThread ( pd3dDevice )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L78) **return_statement** `return S_OK;`

### DxPieceMan::DeleteDeviceObjects — [L81–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L81-L86)

`HRESULT DxPieceMan::DeleteDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L83) **call_expression** `m_sLoadingThread.EndThread ()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L85) **return_statement** `return S_OK;`

### DxPieceMan::Render — [L88–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L88-L160)

`HRESULT DxPieceMan::Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L90) **call_expression** `PROFILE_BEGIN("<string>")`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L157) **call_expression** `PROFILE_END("<string>")`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L159) **return_statement** `return S_OK;`

### DxPieceMan::Render_EDIT — [L162–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L162-L194)

`HRESULT DxPieceMan::Render_EDIT ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L164) **call_expression** `PROFILE_BEGIN("<string>")`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L166) **call_expression** `COLLISION::RenderAABBTree ( pd3dDevice, pCV, m_pAABBPieceTree, FALSE )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L191) **call_expression** `PROFILE_END("<string>")`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L193) **return_statement** `return S_OK;`

### DxPieceMan::Render_SELECT — [L196–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L196-L223)

`HRESULT DxPieceMan::Render_SELECT ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L198) **init_declarator** `* pSelectOBJAABB = NULL`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L199) **call_expression** `D3DXVECTOR3(0.f,0.f,0.f)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L199) **init_declarator** `vColl = D3DXVECTOR3(0.f,0.f,0.f)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L200) **call_expression** `D3DXVECTOR3(0.f,1.f,0.f)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L200) **init_declarator** `vNor = D3DXVECTOR3(0.f,1.f,0.f)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L201) **call_expression** `COLLISION::CollisionLineToTreePARENT ( m_pAABBPieceTree, m_vSTARTPOS, m_vENDPOS, pSelectOBJAABB, vColl, vNor )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L203) **if_statement** `if ( pSelectOBJAABB )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L205) **cast_expression** `(DxAABBPieceOBJ*)pSelectOBJAABB`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L205) **init_declarator** `* pSelectOBJ = (DxAABBPieceOBJ*)pSelectOBJAABB`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L206) **call_expression** `EDITMESHS::RENDERSPHERE ( pd3dDevice, vColl, 1.f )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L207) **call_expression** `EDITMESHS::RENDERAABB ( pd3dDevice, pSelectOBJ->vMax, pSelectOBJ->vMin )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L211) **call_expression** `DxPieceContainer::GetInstance()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L211) **call_expression** `DxPieceContainer::GetInstance().LoadPiece ( pd3dDevice, m_szNamePis.c_str() )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L211) **call_expression** `m_szNamePis.c_str()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L211) **init_declarator** `* pPis = DxPieceContainer::GetInstance().LoadPiece ( pd3dDevice, m_szNamePis.c_str() )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L212) **if_statement** `if ( !pPis )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L212) **return_statement** `return S_OK;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L212) **unary_expression** `!pPis`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L214) **call_expression** `D3DXMatrixRotationYawPitchRoll ( &m_matWorld, m_vROTATE.y, m_vROTATE.x, m_vROTATE.z )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L215) **assignment_expression** `m_matWorld._41 = m_vPOINT.x`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L216) **assignment_expression** `m_matWorld._42 = m_vPOINT.y`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L217) **assignment_expression** `m_matWorld._43 = m_vPOINT.z`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L219) **call_expression** `pPis->Render ( pd3dDevice, *pCV, m_matWorld )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L222) **return_statement** `return S_OK;`

### DxPieceMan::SetPisName — [L225–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L225-L231)

`void DxPieceMan::SetPisName ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L227) **call_expression** `DxPieceContainer::GetInstance()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L227) **call_expression** `DxPieceContainer::GetInstance().ReleasePiece ( m_szNamePis.c_str() )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L227) **call_expression** `m_szNamePis.c_str()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L229) **assignment_expression** `m_szNamePis = szName`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L230) **call_expression** `DxPieceContainer::GetInstance()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L230) **call_expression** `DxPieceContainer::GetInstance().LoadPiece ( pd3dDevice, m_szNamePis.c_str() )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L230) **call_expression** `m_szNamePis.c_str()`

### DxPieceMan::SetPickRay — [L233–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L233-L237)

`void DxPieceMan::SetPickRay ( D3DXVECTOR3& vPickRayOrig, D3DXVECTOR3& vPickRayDir )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L235) **assignment_expression** `m_vSTARTPOS = vPickRayOrig`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L236) **assignment_expression** `m_vENDPOS = m_vSTARTPOS + (vPickRayDir*1000000.f)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L236) **binary_expression** `m_vSTARTPOS + (vPickRayDir*1000000.f)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L236) **binary_expression** `vPickRayDir*1000000.f`

### DxPieceMan::SetLButtonClick — [L239–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L239-L261)

`void DxPieceMan::SetLButtonClick ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L241) **init_declarator** `* pSelectOBJAABB = NULL`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L242) **call_expression** `D3DXVECTOR3(0.f,0.f,0.f)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L242) **init_declarator** `vColl = D3DXVECTOR3(0.f,0.f,0.f)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L243) **call_expression** `D3DXVECTOR3(0.f,1.f,0.f)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L243) **init_declarator** `vNor = D3DXVECTOR3(0.f,1.f,0.f)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L244) **call_expression** `COLLISION::CollisionLineToTreePARENT ( m_pAABBPieceTree, m_vSTARTPOS, m_vENDPOS, pSelectOBJAABB, vColl, vNor )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L246) **if_statement** `if ( pSelectOBJAABB )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L248) **cast_expression** `(DxAABBPieceOBJ*)pSelectOBJAABB`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L248) **init_declarator** `* pSelectOBJ = (DxAABBPieceOBJ*)pSelectOBJAABB`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L249) **call_expression** `SetPisName ( pd3dDevice, pSelectOBJ->szSrcName.c_str() )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L249) **call_expression** `pSelectOBJ->szSrcName.c_str()`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L253) **call_expression** `D3DXMatrixRotationYawPitchRoll ( &m_matWorld, m_vROTATE.y, m_vROTATE.x, m_vROTATE.z )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L255) **assignment_expression** `m_matWorld._41 = m_vPOINT.x`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L256) **assignment_expression** `m_matWorld._42 = m_vPOINT.y`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L257) **assignment_expression** `m_matWorld._43 = m_vPOINT.z`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L259) **call_expression** `SetPiece ( pd3dDevice, m_szNamePis.c_str(), m_matWorld )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L259) **call_expression** `m_szNamePis.c_str()`

### DxPieceMan::SetPiece — [L263–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L263-L305)

`BOOL DxPieceMan::SetPiece ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szName, D3DXMATRIX& matWorld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L265) **call_expression** `strcmp(szName,"<string>")`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L265) **if_statement** `if ( !strcmp(szName,"<string>") )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L265) **return_statement** `return FALSE;`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L265) **unary_expression** `!strcmp(szName,"<string>")`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L268) **init_declarator** `* pNew = new DxAABBPiece`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L268) **new_expression** `new DxAABBPiece`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L269) **init_declarator** `* pObj = new DxAABBPieceOBJ`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L269) **new_expression** `new DxAABBPieceOBJ`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L270) **assignment_expression** `pObj->matWorld = matWorld`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L271) **assignment_expression** `pObj->szSrcName = szName`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L272) **call_expression** `pObj->Create ( pd3dDevice )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L275) **call_expression** `m_mapAABBPiece.find ( szName )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L275) **init_declarator** `iter = m_mapAABBPiece.find ( szName )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L277) **binary_expression** `iter != m_mapAABBPiece.end()`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L277) **call_expression** `m_mapAABBPiece.end()`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L277) **if_statement** `if ( iter != m_mapAABBPiece.end() ) //데이터 추가`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L279) **assignment_expression** `pObj->pNext = (*iter).second->pAABBList`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L280) **assignment_expression** `(*iter).second->pAABBList = pObj`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L282) **assignment_expression** `(*iter).second->vMax.x = pObj->vMax.x`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L282) **binary_expression** `(*iter).second->vMax.x < pObj->vMax.x`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L282) **if_statement** `if ( (*iter).second->vMax.x < pObj->vMax.x )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L283) **assignment_expression** `(*iter).second->vMax.y = pObj->vMax.y`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L283) **binary_expression** `(*iter).second->vMax.y < pObj->vMax.y`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L283) **if_statement** `if ( (*iter).second->vMax.y < pObj->vMax.y )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L284) **assignment_expression** `(*iter).second->vMax.z = pObj->vMax.z`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L284) **binary_expression** `(*iter).second->vMax.z < pObj->vMax.z`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L284) **if_statement** `if ( (*iter).second->vMax.z < pObj->vMax.z )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L286) **assignment_expression** `(*iter).second->vMin.x = pObj->vMin.x`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L286) **binary_expression** `(*iter).second->vMin.x > pObj->vMin.x`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L286) **if_statement** `if ( (*iter).second->vMin.x > pObj->vMin.x )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L287) **assignment_expression** `(*iter).second->vMin.y = pObj->vMin.y`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L287) **binary_expression** `(*iter).second->vMin.y > pObj->vMin.y`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L287) **if_statement** `if ( (*iter).second->vMin.y > pObj->vMin.y )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L288) **assignment_expression** `(*iter).second->vMin.z = pObj->vMin.z`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L288) **binary_expression** `(*iter).second->vMin.z > pObj->vMin.z`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L288) **if_statement** `if ( (*iter).second->vMin.z > pObj->vMin.z )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L290) **call_expression** `COLLISION::MakeAABBTree ( (*iter).second->pAABBTree, (*iter).second->pAABBList )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L294) **assignment_expression** `pNew->pAABBList = pObj`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L295) **assignment_expression** `pNew->vMax = pObj->vMax`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L296) **assignment_expression** `pNew->vMin = pObj->vMin`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L297) **call_expression** `m_mapAABBPiece.insert( std::make_pair( szName, pNew ) )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L297) **call_expression** `std::make_pair( szName, pNew )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L300) **init_declarator** `* pList = NULL`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L301) **call_expression** `NSMATERIALMESH::ConvertMAPtoList ( pList, m_mapAABBPiece )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L302) **call_expression** `COLLISION::MakeAABBTree ( m_pAABBPieceTree, pList )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L304) **return_statement** `return TRUE;`

### DxPieceMan::Save — [L307–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L307-L337)

`void DxPieceMan::Save ( const char* szName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L311) **call_expression** `SFile.OpenFile ( FOT_WRITE, szName )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L311) **init_declarator** `bOpened = SFile.OpenFile ( FOT_WRITE, szName )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L312) **if_statement** `if ( !bOpened )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L312) **unary_expression** `!bOpened`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L314) **call_expression** `MessageBox ( NULL, "<string>", "<string>", MB_OK )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L315) **return_statement** `return;`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L318) **binary_expression** `SFile << VERSION`

### DxPieceMan::Load — [L339–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L339-L371)

`void DxPieceMan::Load ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szName, const char* szDir )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L341) **call_expression** `CleanUp()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L345) **call_expression** `SFile.OpenFile ( FOT_READ, szName )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L345) **init_declarator** `bOpened = SFile.OpenFile ( FOT_READ, szName )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L346) **if_statement** `if ( !bOpened )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L346) **unary_expression** `!bOpened`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L348) **call_expression** `MessageBox ( NULL, "<string>", "<string>", MB_OK )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L349) **return_statement** `return;`

### ConvertMAPtoList — [L684–696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L684-L696)

`void ConvertMAPtoList ( PDXAABBPIECE& pHead, MAPAABBPIECE& mapData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L686) **call_expression** `mapData.begin()`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L686) **init_declarator** `iter = mapData.begin()`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L687) **binary_expression** `iter!=mapData.end()`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L687) **call_expression** `mapData.end()`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L687) **for_statement** `for ( ; iter!=mapData.end(); ++iter )`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L687) **update_expression** `++iter`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L689) **assignment_expression** `(*iter).second->pNext = pHead`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L690) **assignment_expression** `pHead = (*iter).second`

## Global, member initializer and inline expression evidence
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L19) **init_declarator** `DxPieceMan::VERSION = 0x100`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L21) **call_expression** `D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L21) **init_declarator** `DxPieceMan::m_vPOINT = D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L22) **call_expression** `D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L22) **init_declarator** `DxPieceMan::m_vROTATE = D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L23) **call_expression** `D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L23) **init_declarator** `DxPieceMan::m_vSTARTPOS = D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L24) **call_expression** `D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L24) **init_declarator** `DxPieceMan::m_vENDPOS = D3DXVECTOR3 ( 0.f, 0.f, 0.f )`

## Call-name cross-reference candidates
- [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L38), [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L341)
- [`CollisionLineToTreePARENT`](../../../symbols/76.md#sym-76104493238f40e6e87fb8b2c01c956b65b245e0): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L201), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L244)
- [`ConvertMAPtoList`](../../../symbols/c1.md#sym-c12805542a847373d767e435e54bee529b30f879): [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L301)
- [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L272)
- [`D3DXMatrixRotationYawPitchRoll`](../../../symbols/ae.md#sym-ae4b6549632d3fb9c9d77a2f8d4aa8dbc55ed781): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L214), [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L253)
- [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L21), [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L22), [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L23), [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L24), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L199), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L200), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L242), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L243)
- [`DeleteMapObject`](../../../symbols/3b.md#sym-3be03d68ccbd83617468731661c8d55b13fa0425): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L44)
- [`EndThread`](../../../symbols/f4.md#sym-f48450d10db9f039b320191bc1169e8628f2c8fb): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L83)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L36), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L211), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L227), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L230)
- [`LoadPiece`](../../../symbols/be.md#sym-be42e58443a527dbc568976848c16a3e810595c3): [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L211), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L230)
- [`MakeAABBTree`](../../../symbols/52.md#sym-52ccaae0f72313ace2d2ddd77860f19fa4a2d91d): [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L290), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L302)
- [`MessageBox`](../../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L314), [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L348)
- [`OpenFile`](../../../symbols/f8.md#sym-f89511e6449f4d72c17e5b2730171b3d593b5ed7): [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L311), [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L345)
- [`PROFILE_BEGIN`](../../../symbols/57.md#sym-57d71e733c7c7836da620c88ac095c2db053dd1b): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L90), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L164)
- [`PROFILE_END`](../../../symbols/38.md#sym-38fafed5c7c27602d635ba66f8d53941335a61da): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L157), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L191)
- [`RENDERAABB`](../../../symbols/b7.md#sym-b7e0808e4f877b33da95cc3a41e0adc4e3968244): [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L207)
- [`RENDERSPHERE`](../../../symbols/94.md#sym-94634f29db03175bd278d05eb804684a1708f5c8): [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L206)
- [`ReleasePiece`](../../../symbols/56.md#sym-569ebc86a6896a6caa2fd8b76576b20c926cddab): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L36), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L227)
- [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf): [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L219)
- [`RenderAABBTree`](../../../symbols/47.md#sym-4733ba2f33fc58f81c2d583adea1c57c998ebf5c): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L166)
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L43)
- [`SetPiece`](../../../symbols/55.md#sym-55fc0fd4486560dcb3cf80ca147f1f27157d690f): [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L259)
- [`SetPisName`](../../../symbols/78.md#sym-78f4ada098ddcd745361e502ccf41fa5ea90e2d6): [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L249)
- [`StartThread`](../../../symbols/ba.md#sym-bad2e6a8d175894988e9771a09574ad21d9cfdb1): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L76)
- [`begin`](../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L44), [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L686)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L36), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L211), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L227), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L230), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L249), [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L259)
- [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L45)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L44), [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L277), [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L687)
- [`find`](../../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11): [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L275)
- [`for_each`](../../../symbols/ea.md#sym-eaa7b46519bfcc73f5bcdb878bb298fdafcfdecf): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L44)
- [`insert`](../../../symbols/a2.md#sym-a26aafc1f521420b84a65c0884ceaff6c083f05b): [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L297)
- [`make_pair`](../../../symbols/c0.md#sym-c087b8a383720ea953fd432f3aea9b33ff23014c): [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L297)
- [`strcmp`](../../../symbols/32.md#sym-3289abc05c29277963cd4055ebe06c540bfdc397): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L265)

## Lexical fallback (review macro or parser coverage)
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L88) `HRESULT DxPieceMan::Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L162) `HRESULT DxPieceMan::Render_EDIT ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L196) `HRESULT DxPieceMan::Render_SELECT ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L209) `else`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L225) `void DxPieceMan::SetPisName ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szName )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L251) `else`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L263) `BOOL DxPieceMan::SetPiece ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szName, D3DXMATRIX& matWorld )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L292) `else`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L307) `void DxPieceMan::Save ( const char* szName )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp#L339) `void DxPieceMan::Load ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szName, const char* szDir )`
