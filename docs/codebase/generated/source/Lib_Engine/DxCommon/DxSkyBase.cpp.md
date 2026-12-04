# RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp

Source: [RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp)

- Encoding: `cp949`; lines: 401
- Parsed function definitions: 19; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L2) `DxViewPort.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L4) `DxFogMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxFogMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFogMan.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L5) `./TextureManager.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/TextureManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/TextureManager.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L6) `DxSkyBase.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxSkyBase.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.h)

## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L10-L11) **preproc_def** `#define new DEBUG_NEW`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L51) **declaration** `const UINT DxSkyBase::VERTEXNUM = 34;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L52) **declaration** `const UINT DxSkyBase::FACESNUM = 32;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L54) **declaration** `LPDIRECT3DINDEXBUFFERQ DxSkyBase::m_pIB = NULL;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L277) **declaration** `const DWORD DxSkyBaseMan::SKY_NUM = 2;`

## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L9) `#ifdef _DEBUG`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L10) `#define new DEBUG_NEW`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L11) `#endif`

## Function list
- [L13–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L13-L46) `static void ColorUpDown( DWORD& dwColor, float fValue )` → [`ColorUpDown`](../../../symbols/48.md#sym-484788f1a41ad5be4bfd6cc2c868bfd6ccccf35c)
- [L56–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L56-L65) `DxSkyBase::DxSkyBase() : m_strTexName("<string>"), m_pTexture(NULL), m_pVB(NULL), m_fRotateADD(0.0005f), m_fRotateSUM(0.f), m_fUV_W(4.f), m_bNoInverseUV(TRUE)` → [`DxSkyBase`](../../../symbols/f0.md#sym-f04a9491ddc85354e400688ca4ba73ccfe89527e)
- [L67–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L67-L71) `DxSkyBase::~DxSkyBase()` → [`~DxSkyBase`](../../../symbols/f6.md#sym-f601db51a6ce1f0bd90d19eecd627cc7d87caaca)
- [L73–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L73-L78) `void DxSkyBase::FrameMove( float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L80–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L80-L103) `void DxSkyBase::Render( LPDIRECT3DDEVICEQ pd3dDevice, const BOOL bReverse, const D3DXMATRIX& matBase )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L105–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L105-L113) `void DxSkyBase::InitData( float fRotate, float fWidthRate, float fHeightRate, float fUV_W, BOOL bNoInverse, const char* pName )` → [`InitData`](../../../symbols/d3.md#sym-d367f3ed36a3c256af8c35605ca72bdefe91e45e)
- [L115–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L115-L255) `void DxSkyBase::OnCreateDevice( LPDIRECT3DDEVICEQ pd3dDevice )` → [`OnCreateDevice`](../../../symbols/de.md#sym-dec482f4da91eafc5a371bfbff30046b55e47b97)
- [L257–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L257-L260) `void DxSkyBase::OnResetDevice( LPDIRECT3DDEVICEQ pd3dDevice )` → [`OnResetDevice`](../../../symbols/b0.md#sym-b015f8ae59a38ad0f224b8d036c0b05b3dd0c9ac)
- [L262–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L262-L265) `void DxSkyBase::OnLostDevice()` → [`OnLostDevice`](../../../symbols/a0.md#sym-a04aba48b4d7b179738bc1960bc4eb89f9cbc313)
- [L267–271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L267-L271) `void DxSkyBase::OnDestroyDevice()` → [`OnDestroyDevice`](../../../symbols/e0.md#sym-e05aae8e7089144ce4ad8256756a386d89a8a309)
- [L279–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L279-L284) `DxSkyBaseMan::DxSkyBaseMan() : m_pSavedBaseSkySB(NULL), m_pDrawBaseSkySB(NULL), m_pSkyBase(NULL)` → [`DxSkyBaseMan`](../../../symbols/bf.md#sym-bf3f20750c1f4b78ecd3c4b39e121bf1c5000cd7)
- [L286–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L286-L289) `DxSkyBaseMan::~DxSkyBaseMan()` → [`~DxSkyBaseMan`](../../../symbols/ad.md#sym-ad552cf0b593f3acca8a0a647ac9a2f44245ed72)
- [L291–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L291-L303) `void DxSkyBaseMan::OnCreateDevice( LPDIRECT3DDEVICEQ pd3dDevice )` → [`OnCreateDevice`](../../../symbols/de.md#sym-dec482f4da91eafc5a371bfbff30046b55e47b97)
- [L305–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L305-L332) `void DxSkyBaseMan::OnResetDevice( LPDIRECT3DDEVICEQ pd3dDevice )` → [`OnResetDevice`](../../../symbols/b0.md#sym-b015f8ae59a38ad0f224b8d036c0b05b3dd0c9ac)
- [L334–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L334-L343) `void DxSkyBaseMan::OnLostDevice()` → [`OnLostDevice`](../../../symbols/a0.md#sym-a04aba48b4d7b179738bc1960bc4eb89f9cbc313)
- [L345–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L345-L353) `void DxSkyBaseMan::OnDestroyDevice()` → [`OnDestroyDevice`](../../../symbols/e0.md#sym-e05aae8e7089144ce4ad8256756a386d89a8a309)
- [L355–361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L355-L361) `void DxSkyBaseMan::FrameMove( float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L363–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L363-L380) `void DxSkyBaseMan::Render( LPDIRECT3DDEVICEQ pd3dDevice, const BOOL bReflect, const D3DXMATRIX& matBase )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L382–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L382-L399) `void DxSkyBaseMan::RenderReflect( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX& matBase )` → [`RenderReflect`](../../../symbols/15.md#sym-1552fc03855191da16e277fb4d54e948b4da8186)

### ColorUpDown — [L13–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L13-L46)

`static void ColorUpDown( DWORD& dwColor, float fValue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L15) **binary_expression** `(dwColor&0xff0000)>>16`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L15) **binary_expression** `dwColor&0xff0000`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L15) **init_declarator** `nR = ((dwColor&0xff0000)>>16)`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L16) **binary_expression** `(dwColor&0xff00)>>8`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L16) **binary_expression** `dwColor&0xff00`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L16) **init_declarator** `nG = ((dwColor&0xff00)>>8)`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L17) **binary_expression** `dwColor&0xff`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L17) **init_declarator** `nB = (dwColor&0xff)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L31) **assignment_expression** `nR = (int)(nR * fValue)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L31) **binary_expression** `nR * fValue`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L31) **cast_expression** `(int)(nR * fValue)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L32) **assignment_expression** `nG = (int)(nG * fValue)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L32) **binary_expression** `nG * fValue`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L32) **cast_expression** `(int)(nG * fValue)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L33) **assignment_expression** `nB = (int)(nB * fValue)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L33) **binary_expression** `nB * fValue`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L33) **cast_expression** `(int)(nB * fValue)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L35) **assignment_expression** `nR = 0`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L35) **binary_expression** `nR < 0`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L35) **if_statement** `if( nR < 0 )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L36) **assignment_expression** `nG = 0`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L36) **binary_expression** `nG < 0`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L36) **if_statement** `if( nG < 0 )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L37) **assignment_expression** `nB = 0`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L37) **binary_expression** `nB < 0`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L37) **if_statement** `if( nB < 0 )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L38) **assignment_expression** `nR = 255`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L38) **binary_expression** `nR > 255`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L38) **if_statement** `if( nR > 255 )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L39) **assignment_expression** `nG = 255`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L39) **binary_expression** `nG > 255`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L39) **if_statement** `if( nG > 255 )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L40) **assignment_expression** `nB = 255`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L40) **binary_expression** `nB > 255`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L40) **if_statement** `if( nB > 255 )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L42) **assignment_expression** `dwColor = 0xff000000`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L43) **assignment_expression** `dwColor += (nR<<16)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L43) **binary_expression** `nR<<16`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L44) **assignment_expression** `dwColor += (nG<<8)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L44) **binary_expression** `nG<<8`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L45) **assignment_expression** `dwColor += nB`

### DxSkyBase::DxSkyBase — [L56–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L56-L65)

`DxSkyBase::DxSkyBase() : m_strTexName("<string>"), m_pTexture(NULL), m_pVB(NULL), m_fRotateADD(0.0005f), m_fRotateSUM(0.f), m_fUV_W(4.f), m_bNoInverseUV(TRUE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxSkyBase::~DxSkyBase — [L67–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L67-L71)

`DxSkyBase::~DxSkyBase()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L69) **call_expression** `SAFE_RELEASE( m_pVB )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L70) **call_expression** `SAFE_RELEASE( m_pIB )`

### DxSkyBase::FrameMove — [L73–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L73-L78)

`void DxSkyBase::FrameMove( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L75) **assignment_expression** `m_fRotateSUM += m_fRotateADD*fElapsedTime`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L75) **binary_expression** `m_fRotateADD*fElapsedTime`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L77) **assignment_expression** `m_fRotateSUM -= D3DX_PI*2.f`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L77) **binary_expression** `D3DX_PI*2.f`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L77) **binary_expression** `m_fRotateSUM > FLT_MAX`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L77) **if_statement** `if( m_fRotateSUM > FLT_MAX )`

### DxSkyBase::Render — [L80–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L80-L103)

`void DxSkyBase::Render( LPDIRECT3DDEVICEQ pd3dDevice, const BOOL bReverse, const D3DXMATRIX& matBase )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L83) **call_expression** `D3DXMatrixMultiply_MIRROR( matWorld )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L83) **if_statement** `if( bReverse )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L85) **call_expression** `D3DXMatrixRotationY( &m_matRotate, m_fRotateSUM )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L86) **call_expression** `D3DXMatrixMultiply( &m_matRotate, &matWorld, &m_matRotate )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L88) **call_expression** `D3DXMatrixMultiply( &m_matRotate, &m_matRotate, &matBase )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L90) **call_expression** `DxViewPort::GetInstance()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L90) **call_expression** `DxViewPort::GetInstance().GetLookatPt()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L90) **init_declarator** `& vLookatPt = DxViewPort::GetInstance().GetLookatPt()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L91) **assignment_expression** `m_matRotate._41 = vLookatPt.x`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L92) **assignment_expression** `m_matRotate._42 = vLookatPt.y`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L93) **assignment_expression** `m_matRotate._43 = vLookatPt.z`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L94) **call_expression** `pd3dDevice->SetTransform( D3DTS_WORLD, &m_matRotate )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L96) **call_expression** `pd3dDevice->SetTexture( 0, m_pTexture )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L98) **call_expression** `pd3dDevice->SetFVF( POSTEX::FVF )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L99) **call_expression** `pd3dDevice->SetStreamSource( 0, m_pVB, 0, sizeof(POSTEX) )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L99) **sizeof_expression** `sizeof(POSTEX)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L100) **call_expression** `pd3dDevice->SetIndices( m_pIB )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L102) **call_expression** `pd3dDevice->DrawIndexedPrimitive( D3DPT_TRIANGLELIST, 0, 0, VERTEXNUM, 0, FACESNUM )`

### DxSkyBase::InitData — [L105–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L105-L113)

`void DxSkyBase::InitData( float fRotate, float fWidthRate, float fHeightRate, float fUV_W, BOOL bNoInverse, const char* pName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L107) **assignment_expression** `m_fRotateADD = fRotate`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L108) **call_expression** `D3DXMatrixScaling( &m_matScale, fWidthRate, fHeightRate, fWidthRate )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L110) **assignment_expression** `m_fUV_W = fUV_W`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L111) **assignment_expression** `m_bNoInverseUV = bNoInverse`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L112) **assignment_expression** `m_strTexName = pName`

### DxSkyBase::OnCreateDevice — [L115–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L115-L255)

`void DxSkyBase::OnCreateDevice( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L117-L154) **init_declarator** `sVertex[] = { 0.500000f,0.000000f,0.000000f, 0.461940f,0.000000f,0.191342f, 0.353553f,0.000000f,0.353553f, 0.191342f,0.000000f,0.461940f, -0.000000f,0.000000f,0.500000f, -0.191342f,0.000000f,0.461940f, -0.353553f,0.000000f,0.353553f, -0.461940f,0.000000f,0.191342f, -0.500000f,0.000000f,-0.000000f, -0.461940f,0.000000f,-0.191342f, -0.353553f,0.000000f,-0.353553f, -0.191342f,0.000000f,-0.461940f, 0.000000f,0.000000f,-0.500000f, 0.191342f,0.000000f,-0.461940f, 0.353553f,0.000000f,-0.353553f, 0.461940f,0.000000f,-0.191342f, 0.500000f,1.000000f,0.000000f, 0.461940f,1.000000f,0.191342f, 0.353553f,1.000000f,0.353553f, 0.191342f,1.000000f,0.461940f, -0.000000f,1.000000f,0.500000f, -0.191342f,1.000000f,0.461940f, -0.353553f,1.000000f,0.353553f, -0.461940f,1.000000f,0.191342f, -0.500000f,1.000000f,-0.000000f, -0.461940f,1.000000f,-0.191342f, -0.353553f,1.000000f,-0.353553f, -0.191342f,1.000000f,-0.461940f, 0.000000f,1.000000f,-0.500000f, 0.191342f,1.000000f,-0.461940f, 0.353553f,1.000000f,-0.353553f, 0.461940f,1.000000f,-0.191342f, -0.191342f,0.000000f,0.461940f, -0.191342f,1.000000f,0.461940f }`
- [L156–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L156-L192) **init_declarator** `sTex[] = { 0.750000f,0.999501f, 0.812500f,0.999501f, 0.875000f,0.999501f, 0.937500f,0.999501f, 1.000000f,0.999501f, 1.062500f,0.999501f, 0.125000f,0.999501f, 0.187500f,0.999501f, 0.250000f,0.999501f, 0.312500f,0.999501f, 0.375000f,0.999501f, 0.437500f,0.999501f, 0.500000f,0.999501f, 0.562500f,0.999501f, 0.625000f,0.999501f, 0.687500f,0.999501f, 0.750000f,0.000499f, 0.812500f,0.000499f, 0.875000f,0.000499f, 0.937500f,0.000499f, 1.000000f,0.000499f, 1.062500f,0.000499f, 0.125000f,0.000499f, 0.187500f,0.000499f, 0.250000f,0.000499f, 0.312500f,0.000499f, 0.375000f,0.000499f, 0.437500f,0.000499f, 0.500000f,0.000499f, 0.562500f,0.000499f, 0.625000f,0.000499f, 0.687500f,0.000499f, 0.062500f,0.999501f, 0.062500f,0.000499f }`
- [L194–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L194-L229) **init_declarator** `wIndices[] = { 0,17,16, 17,0,1, 1,18,17, 18,1,2, 2,19,18, 19,2,3, 3,20,19, 20,3,4, 4,21,20, 21,4,5, 32,22,33, 22,32,6, 6,23,22, 23,6,7, 7,24,23, 24,7,8, 8,25,24, 25,8,9, 9,26,25, 26,9,10, 10,27,26, 27,10,11, 11,28,27, 28,11,12, 12,29,28, 29,12,13, 13,30,29, 30,13,14, 14,31,30, 31,14,15, 15,16,31, 16,15,0 }`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L231) **call_expression** `SAFE_RELEASE( m_pVB )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L232) **binary_expression** `sizeof(POSTEX)*VERTEXNUM`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L232) **call_expression** `pd3dDevice->CreateVertexBuffer( sizeof(POSTEX)*VERTEXNUM, 0, POSTEX::FVF, D3DPOOL_MANAGED, &m_pVB, NULL )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L232) **sizeof_expression** `sizeof(POSTEX)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L234) **call_expression** `SAFE_RELEASE( m_pIB )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L235) **binary_expression** `sizeof(WORD)*FACESNUM`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L235) **binary_expression** `sizeof(WORD)*FACESNUM*3`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L235) **call_expression** `pd3dDevice->CreateIndexBuffer( sizeof(WORD)*FACESNUM*3, 0, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L235) **sizeof_expression** `sizeof(WORD)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L238) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pVertices, 0L )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L238) **cast_expression** `(VOID**)&pVertices`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L239) **binary_expression** `i<VERTEXNUM`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L239) **for_statement** `for( DWORD i=0; i<VERTEXNUM; ++i )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L239) **init_declarator** `i=0`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L239) **update_expression** `++i`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L241) **assignment_expression** `pVertices[i].vPos.x = sVertex[i*3+0]`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L241) **binary_expression** `i*3`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L241) **binary_expression** `i*3+0`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L242) **assignment_expression** `pVertices[i].vPos.y = sVertex[i*3+1]`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L242) **binary_expression** `i*3`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L242) **binary_expression** `i*3+1`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L243) **assignment_expression** `pVertices[i].vPos.z = sVertex[i*3+2]`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L243) **binary_expression** `i*3`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L243) **binary_expression** `i*3+2`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L244) **assignment_expression** `pVertices[i].vTex.x = sTex[i*2+0]*m_fUV_W`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L244) **binary_expression** `i*2`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L244) **binary_expression** `i*2+0`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L244) **binary_expression** `sTex[i*2+0]*m_fUV_W`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L246) **assignment_expression** `pVertices[i].vTex.y = sTex[i*2+1]`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L246) **binary_expression** `i*2`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L246) **binary_expression** `i*2+1`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L246) **if_statement** `if( m_bNoInverseUV )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L247) **assignment_expression** `pVertices[i].vTex.y = -sTex[i*2+1]`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L247) **binary_expression** `i*2`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L247) **binary_expression** `i*2+1`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L247) **unary_expression** `-sTex[i*2+1]`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L249) **call_expression** `m_pVB->Unlock()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L252) **call_expression** `m_pIB->Lock( 0, 0, (VOID**)&pIndices, 0L )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L252) **cast_expression** `(VOID**)&pIndices`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L253) **binary_expression** `sizeof(WORD)*FACESNUM`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L253) **binary_expression** `sizeof(WORD)*FACESNUM*3`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L253) **call_expression** `memcpy( pIndices, wIndices, sizeof(WORD)*FACESNUM*3 )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L253) **sizeof_expression** `sizeof(WORD)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L254) **call_expression** `m_pIB->Unlock()`

### DxSkyBase::OnResetDevice — [L257–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L257-L260)

`void DxSkyBase::OnResetDevice( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L259) **call_expression** `TextureManager::LoadTexture( m_strTexName.c_str(), pd3dDevice, m_pTexture, 0L, 1, FALSE )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L259) **call_expression** `m_strTexName.c_str()`

### DxSkyBase::OnLostDevice — [L262–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L262-L265)

`void DxSkyBase::OnLostDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L264) **call_expression** `TextureManager::ReleaseTexture( m_strTexName.c_str(), m_pTexture )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L264) **call_expression** `m_strTexName.c_str()`

### DxSkyBase::OnDestroyDevice — [L267–271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L267-L271)

`void DxSkyBase::OnDestroyDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L269) **call_expression** `SAFE_RELEASE( m_pVB )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L270) **call_expression** `SAFE_RELEASE( m_pIB )`

### DxSkyBaseMan::DxSkyBaseMan — [L279–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L279-L284)

`DxSkyBaseMan::DxSkyBaseMan() : m_pSavedBaseSkySB(NULL), m_pDrawBaseSkySB(NULL), m_pSkyBase(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxSkyBaseMan::~DxSkyBaseMan — [L286–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L286-L289)

`DxSkyBaseMan::~DxSkyBaseMan()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L288) **call_expression** `SAFE_DELETE_ARRAY( m_pSkyBase )`

### DxSkyBaseMan::OnCreateDevice — [L291–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L291-L303)

`void DxSkyBaseMan::OnCreateDevice( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L293) **call_expression** `SAFE_DELETE_ARRAY( m_pSkyBase )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L294) **assignment_expression** `m_pSkyBase = new DxSkyBase[SKY_NUM]`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L294) **new_expression** `new DxSkyBase[SKY_NUM]`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L296) **call_expression** `m_pSkyBase[0].InitData( 0.013f, 20000.f, 10000.f, 4.f, TRUE, "<string>" )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L297) **call_expression** `m_pSkyBase[1].InitData( -0.013f, 20000.f, 10000.f, 4.f, FALSE, "<string>" )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L299) **binary_expression** `i<SKY_NUM`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L299) **for_statement** `for( DWORD i=0; i<SKY_NUM; ++i )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L299) **init_declarator** `i=0`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L299) **update_expression** `++i`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L301) **call_expression** `m_pSkyBase[i].OnCreateDevice( pd3dDevice )`

### DxSkyBaseMan::OnResetDevice — [L305–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L305-L332)

`void DxSkyBaseMan::OnResetDevice( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L307) **binary_expression** `which<2`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L307) **for_statement** `for( UINT which=0; which<2; which++ )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L307) **init_declarator** `which=0`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L307) **update_expression** `which++`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L309) **call_expression** `pd3dDevice->BeginStateBlock()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L311) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ZENABLE, D3DZB_FALSE )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L312) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ZWRITEENABLE, FALSE )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L313) **call_expression** `pd3dDevice->SetRenderState( D3DRS_FOGENABLE, FALSE )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L314) **call_expression** `pd3dDevice->SetRenderState( D3DRS_LIGHTING, FALSE )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L315) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L317) **call_expression** `pd3dDevice->SetRenderState( D3DRS_SRCBLEND, D3DBLEND_ONE )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L318) **call_expression** `pd3dDevice->SetRenderState( D3DRS_DESTBLEND, D3DBLEND_ONE )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L320) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_COLORARG1, D3DTA_TEXTURE )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L321) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_COLORARG2, D3DTA_TFACTOR )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L322) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L324) **binary_expression** `which==0`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L324) **call_expression** `pd3dDevice->EndStateBlock( &m_pSavedBaseSkySB )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L324) **if_statement** `if( which==0 )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L325) **call_expression** `pd3dDevice->EndStateBlock( &m_pDrawBaseSkySB )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L328) **binary_expression** `i<SKY_NUM`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L328) **for_statement** `for( DWORD i=0; i<SKY_NUM; ++i )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L328) **init_declarator** `i=0`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L328) **update_expression** `++i`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L330) **call_expression** `m_pSkyBase[i].OnResetDevice( pd3dDevice )`

### DxSkyBaseMan::OnLostDevice — [L334–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L334-L343)

`void DxSkyBaseMan::OnLostDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L336) **call_expression** `SAFE_RELEASE( m_pSavedBaseSkySB )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L337) **call_expression** `SAFE_RELEASE( m_pDrawBaseSkySB )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L339) **binary_expression** `i<SKY_NUM`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L339) **for_statement** `for( DWORD i=0; i<SKY_NUM; ++i )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L339) **init_declarator** `i=0`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L339) **update_expression** `++i`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L341) **call_expression** `m_pSkyBase[i].OnLostDevice()`

### DxSkyBaseMan::OnDestroyDevice — [L345–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L345-L353)

`void DxSkyBaseMan::OnDestroyDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L347) **binary_expression** `i<SKY_NUM`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L347) **for_statement** `for( DWORD i=0; i<SKY_NUM; ++i )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L347) **init_declarator** `i=0`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L347) **update_expression** `++i`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L349) **call_expression** `m_pSkyBase[i].OnDestroyDevice()`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L352) **call_expression** `SAFE_DELETE_ARRAY( m_pSkyBase )`

### DxSkyBaseMan::FrameMove — [L355–361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L355-L361)

`void DxSkyBaseMan::FrameMove( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L357) **binary_expression** `i<SKY_NUM`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L357) **for_statement** `for( DWORD i=0; i<SKY_NUM; ++i )`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L357) **init_declarator** `i=0`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L357) **update_expression** `++i`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L359) **call_expression** `m_pSkyBase[i].FrameMove( fElapsedTime )`

### DxSkyBaseMan::Render — [L363–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L363-L380)

`void DxSkyBaseMan::Render( LPDIRECT3DDEVICEQ pd3dDevice, const BOOL bReflect, const D3DXMATRIX& matBase )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L365) **call_expression** `m_pSavedBaseSkySB->Capture()`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L366) **call_expression** `m_pDrawBaseSkySB->Apply()`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L368) **call_expression** `DxFogMan::GetInstance()`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L368) **call_expression** `DxFogMan::GetInstance().GetFogColor()`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L368) **init_declarator** `dwColor = DxFogMan::GetInstance().GetFogColor()`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L369) **call_expression** `ColorUpDown( dwColor, 0.6f )`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L369) **if_statement** `if( bReflect )`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L371) **call_expression** `pd3dDevice->SetRenderState( D3DRS_TEXTUREFACTOR, dwColor )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L373) **binary_expression** `i<SKY_NUM`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L373) **for_statement** `for( DWORD i=0; i<SKY_NUM; ++i )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L373) **init_declarator** `i=0`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L373) **update_expression** `++i`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L375) **init_declarator** `bReverse(FALSE)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L376) **call_expression** `m_pSkyBase[i].Render( pd3dDevice, bReverse, matBase )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L379) **call_expression** `m_pSavedBaseSkySB->Apply()`

### DxSkyBaseMan::RenderReflect — [L382–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L382-L399)

`void DxSkyBaseMan::RenderReflect( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX& matBase )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L384) **call_expression** `m_pSavedBaseSkySB->Capture()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L385) **call_expression** `m_pDrawBaseSkySB->Apply()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L387) **call_expression** `DxFogMan::GetInstance()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L387) **call_expression** `DxFogMan::GetInstance().GetFogColor()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L387) **init_declarator** `dwColor = DxFogMan::GetInstance().GetFogColor()`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L388) **call_expression** `ColorUpDown( dwColor, 0.6f )`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L390) **call_expression** `pd3dDevice->SetRenderState( D3DRS_TEXTUREFACTOR, dwColor )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L392) **binary_expression** `i<SKY_NUM`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L392) **for_statement** `for( DWORD i=0; i<SKY_NUM; ++i )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L392) **init_declarator** `i=0`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L392) **update_expression** `++i`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L394) **init_declarator** `bReverse(TRUE)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L395) **call_expression** `m_pSkyBase[i].Render( pd3dDevice, bReverse, matBase )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L398) **call_expression** `m_pSavedBaseSkySB->Apply()`

## Global, member initializer and inline expression evidence
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L51) **init_declarator** `DxSkyBase::VERTEXNUM = 34`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L52) **init_declarator** `DxSkyBase::FACESNUM = 32`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L54) **init_declarator** `DxSkyBase::m_pIB = NULL`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L277) **init_declarator** `DxSkyBaseMan::SKY_NUM = 2`

## Call-name cross-reference candidates
- [`Apply`](../../../symbols/cf.md#sym-cfea419c3b4e8b02ee586e70a28bf846e44cdda4): [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L366), [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L379), [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L385), [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L398)
- [`BeginStateBlock`](../../../symbols/f2.md#sym-f261b3e5bb8ef67bf256cd070d70fc2216eea821): [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L309)
- [`Capture`](../../../symbols/77.md#sym-772a4bcb6564702a3954bd84a80b8688f24e0663): [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L365), [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L384)
- [`ColorUpDown`](../../../symbols/48.md#sym-484788f1a41ad5be4bfd6cc2c868bfd6ccccf35c): [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L369), [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L388)
- [`CreateIndexBuffer`](../../../symbols/f1.md#sym-f10ec244bf9fc514d0f06ee6e0de2c0a7a61e4e3): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L235)
- [`CreateVertexBuffer`](../../../symbols/d3.md#sym-d3441ab8cfd63095889fe30cde36e690222b393a): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L232)
- [`D3DXMatrixMultiply`](../../../symbols/24.md#sym-249bdaa27ba4d76a1094804d2dd509339bb0fc29): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L86), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L88)
- [`D3DXMatrixMultiply_MIRROR`](../../../symbols/22.md#sym-22beef8df516be1feff43db0d46a9d7b5087080e): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L83)
- [`D3DXMatrixRotationY`](../../../symbols/85.md#sym-85ea85ca4ea35a7c6a8c94fbce8c0c527cace533): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L85)
- [`D3DXMatrixScaling`](../../../symbols/59.md#sym-593bcfbd947b9bb10aba3fcb068f6e48515def71): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L108)
- [`DrawIndexedPrimitive`](../../../symbols/f9.md#sym-f9a4acd3042f217652a7117a89f538668fc65fb3): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L102)
- [`EndStateBlock`](../../../symbols/86.md#sym-86dd2055ef9ec94530ab2eb675b07e1aca513d3a): [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L324), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L325)
- [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799): [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L359)
- [`GetFogColor`](../../../symbols/ee.md#sym-eea152a25599e8427dd299bf1ec48a0d5ce8fe81): [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L368), [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L387)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L90), [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L368), [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L387)
- [`GetLookatPt`](../../../symbols/cc.md#sym-cc249f58020a3f50fa440edd0e90f7e900d6064a): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L90)
- [`InitData`](../../../symbols/d3.md#sym-d367f3ed36a3c256af8c35605ca72bdefe91e45e): [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L296), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L297)
- [`LoadTexture`](../../../symbols/e6.md#sym-e6fb5b5938b524d9bf7e67f2f9ec1815ad5afcf1): [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L259)
- [`Lock`](../../../symbols/89.md#sym-891ebccd5baa32daed16fb5a0825ca7a4464931f): [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L238), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L252)
- [`OnCreateDevice`](../../../symbols/de.md#sym-dec482f4da91eafc5a371bfbff30046b55e47b97): [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L301)
- [`OnDestroyDevice`](../../../symbols/e0.md#sym-e05aae8e7089144ce4ad8256756a386d89a8a309): [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L349)
- [`OnLostDevice`](../../../symbols/a0.md#sym-a04aba48b4d7b179738bc1960bc4eb89f9cbc313): [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L341)
- [`OnResetDevice`](../../../symbols/b0.md#sym-b015f8ae59a38ad0f224b8d036c0b05b3dd0c9ac): [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L330)
- [`ReleaseTexture`](../../../symbols/34.md#sym-34173ccf84896183112c54bf64008a06705d7115): [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L264)
- [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf): [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L376), [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L395)
- [`SAFE_DELETE_ARRAY`](../../../symbols/28.md#sym-286ad9bf6f23a6016914363c7f6478364ab875e9): [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L288), [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L293), [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L352)
- [`SAFE_RELEASE`](../../../symbols/ff.md#sym-ff783a204496f5618ae07e8275080ee07c779df2): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L69), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L70), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L231), [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L234), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L269), [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L270), [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L336), [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L337)
- [`SetFVF`](../../../symbols/f3.md#sym-f3c1be28672d35b31c7e6db4869eaff18e8014fd): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L98)
- [`SetIndices`](../../../symbols/e2.md#sym-e24984fc54a5891a46789ada1527561e5eb3f1f9): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L100)
- [`SetRenderState`](../../../symbols/4e.md#sym-4e9a3abfd28baa7a3aad63c700e34066a063a6d7): [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L311), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L312), [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L313), [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L314), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L315), [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L317), [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L318), [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L371), [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L390)
- [`SetStreamSource`](../../../symbols/fc.md#sym-fc5c99443be5a94992c5f13bc302d6c67ee512e6): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L99)
- [`SetTexture`](../../../symbols/96.md#sym-965f6c9ad8b9de1a8fdfda44d9fc75bc6ecd7be0): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L96)
- [`SetTextureStageState`](../../../symbols/2b.md#sym-2b384e972eeab90a8990a0922d87ee98325cc8bf): [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L320), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L321), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L322)
- [`SetTransform`](../../../symbols/2c.md#sym-2c4e03e71c5b59c3ef8c75bfc7a638af92ff8e8b): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L94)
- [`Unlock`](../../../symbols/15.md#sym-1526a17ee7570e6235eb76a6fef8ce4b6d9a3486): [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L249), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L254)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L259), [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L264)
- [`memcpy`](../../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L253)

## Lexical fallback (review macro or parser coverage)
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L105) `void DxSkyBase::InitData( float fRotate, float fWidthRate, float fHeightRate, float fUV_W, BOOL bNoInverse, const char* pName )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L237) `POSTEX* pVertices(NULL);`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp#L251) `WORD* pIndices(NULL);`
