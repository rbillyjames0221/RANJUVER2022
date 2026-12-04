# RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp

Source: [RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp)

- Encoding: `cp949`; lines: 246
- Parsed function definitions: 19; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L2) `basestream.h` — basename-candidate: [RanSource/BugTrap/BaseStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h), [RanSource/Lib_Engine/Common/basestream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/basestream.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L4) `../DxCommon/TextureManager.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/TextureManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/TextureManager.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L5) `DxMaterialHLSL.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxMaterialHLSL.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.h)

## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L9-L10) **preproc_def** `#define new DEBUG_NEW`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L107) **declaration** `const DWORD DxMaterialHLSL::VERSION = 0x0100;`

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L8) `#ifdef _DEBUG`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L9) `#define new DEBUG_NEW`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L10) `#endif`

## Function list
- [L12–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L12-L25) `DXMATERIAL_HLSL::DXMATERIAL_HLSL() : m_emRenderType(EMNT_BASE), m_fNormalPower(1.f), m_fSpecPower(1.f), m_fIllumiPower(1.f), m_pNormalMapTex(NULL), m_pSpecularMapTex(NULL), m_pIlluminationTex(NULL)` → [`DXMATERIAL_HLSL`](../../../symbols/12.md#sym-125c5afce60f73f49da6627ea5504f6a8bf9cc5d)
- [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L27-L30) `DXMATERIAL_HLSL::~DXMATERIAL_HLSL()` → [`~DXMATERIAL_HLSL`](../../../symbols/7e.md#sym-7e286aa12f4a5c37a2efdbfa97e63fc23f7c76f9)
- [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L32-L35) `void DXMATERIAL_HLSL::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L37–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L37-L51) `void DXMATERIAL_HLSL::LodingTexture( LPDIRECT3DDEVICEQ pd3dDevice )` → [`LodingTexture`](../../../symbols/59.md#sym-59d4c4b35f9fcfe7ff1f9ead0680016c393b816c)
- [L53–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L53-L58) `void DXMATERIAL_HLSL::ReleaseTexture()` → [`ReleaseTexture`](../../../symbols/34.md#sym-34173ccf84896183112c54bf64008a06705d7115)
- [L60–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L60-L69) `void DXMATERIAL_HLSL::Clone( LPDIRECT3DDEVICEQ pd3dDevice, DXMATERIAL_HLSL* pSrc )` → [`Clone`](../../../symbols/d8.md#sym-d8cdb573350de78596e4852bc9cacfc94e8d17ed)
- [L71–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L71-L83) `void DXMATERIAL_HLSL::Save( basestream& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L85–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L85-L102) `void DXMATERIAL_HLSL::Load( LPDIRECT3DDEVICEQ pd3dDevice, basestream& SFile )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L109–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L109-L113) `DxMaterialHLSL::DxMaterialHLSL() : m_pMaterials(NULL), m_dwMaterialNUM(0L)` → [`DxMaterialHLSL`](../../../symbols/f8.md#sym-f8b5cb29bcd78691e6f52c75bd3242d0c13b0a84)
- [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L115-L118) `DxMaterialHLSL::~DxMaterialHLSL()` → [`~DxMaterialHLSL`](../../../symbols/98.md#sym-9892456a8510ff7b675bd24e690553b7e1773629)
- [L120–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L120-L124) `void DxMaterialHLSL::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L126–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L126-L142) `void CloneSameSrcTex( DXMATERIAL_HLSL& sDest, DXMATERIAL_HLSL* pSrc, DWORD dwMaterialSRC )` → [`CloneSameSrcTex`](../../../symbols/c6.md#sym-c6d143eee52c4adb803c72f58ff8858d858de20b)
- [L144–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L144-L165) `void DxMaterialHLSL::OnCreateDevice( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMATERIAL pMaterials, DWORD dwMaterialNUM )` → [`OnCreateDevice`](../../../symbols/de.md#sym-dec482f4da91eafc5a371bfbff30046b55e47b97)
- [L167–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L167-L174) `void DxMaterialHLSL::OnDestroyDevice()` → [`OnDestroyDevice`](../../../symbols/e0.md#sym-e05aae8e7089144ce4ad8256756a386d89a8a309)
- [L176–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L176-L182) `void DxMaterialHLSL::ReleaseTexture()` → [`ReleaseTexture`](../../../symbols/34.md#sym-34173ccf84896183112c54bf64008a06705d7115)
- [L184–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L184-L192) `void DxMaterialHLSL::ReloadTexture()` → [`ReloadTexture`](../../../symbols/9f.md#sym-9ffa3f92a4f5cee52498a032f62777d3ca9b24da)
- [L194–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L194-L205) `void DxMaterialHLSL::Clone( LPDIRECT3DDEVICEQ pd3dDevice, DxMaterialHLSL* pSrc )` → [`Clone`](../../../symbols/d8.md#sym-d8cdb573350de78596e4852bc9cacfc94e8d17ed)
- [L207–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L207-L219) `void DxMaterialHLSL::Save( basestream& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L221–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L221-L245) `void DxMaterialHLSL::Load( LPDIRECT3DDEVICEQ pd3dDevice, basestream& SFile )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)

### DXMATERIAL_HLSL::DXMATERIAL_HLSL — [L12–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L12-L25)

`DXMATERIAL_HLSL::DXMATERIAL_HLSL() : m_emRenderType(EMNT_BASE), m_fNormalPower(1.f), m_fSpecPower(1.f), m_fIllumiPower(1.f), m_pNormalMapTex(NULL), m_pSpecularMapTex(NULL), m_pIlluminationTex(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L21) **assignment_expression** `m_strSrcTex = _T("<string>")`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L21) **call_expression** `_T("<string>")`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L22) **assignment_expression** `m_strNormal = _T("<string>")`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L22) **call_expression** `_T("<string>")`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L23) **assignment_expression** `m_strSpecular = _T("<string>")`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L23) **call_expression** `_T("<string>")`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L24) **assignment_expression** `m_strIllumination = _T("<string>")`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L24) **call_expression** `_T("<string>")`

### DXMATERIAL_HLSL::~DXMATERIAL_HLSL — [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L27-L30)

`DXMATERIAL_HLSL::~DXMATERIAL_HLSL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L29) **call_expression** `CleanUp()`

### DXMATERIAL_HLSL::CleanUp — [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L32-L35)

`void DXMATERIAL_HLSL::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L34) **call_expression** `ReleaseTexture()`

### DXMATERIAL_HLSL::LodingTexture — [L37–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L37-L51)

`void DXMATERIAL_HLSL::LodingTexture( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L39) **call_expression** `m_strNormal.empty()`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L39) **if_statement** `if( !m_strNormal.empty() )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L39) **unary_expression** `!m_strNormal.empty()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L41) **call_expression** `TextureManager::LoadTexture( m_strNormal.c_str(), pd3dDevice, m_pNormalMapTex, 0, 0, TRUE )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L41) **call_expression** `m_strNormal.c_str()`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L43) **call_expression** `m_strSpecular.empty()`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L43) **if_statement** `if( !m_strSpecular.empty() )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L43) **unary_expression** `!m_strSpecular.empty()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L45) **call_expression** `TextureManager::LoadTexture( m_strSpecular.c_str(), pd3dDevice, m_pSpecularMapTex, 0, 0, TRUE )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L45) **call_expression** `m_strSpecular.c_str()`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L47) **call_expression** `m_strIllumination.empty()`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L47) **if_statement** `if( !m_strIllumination.empty() )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L47) **unary_expression** `!m_strIllumination.empty()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L49) **call_expression** `TextureManager::LoadTexture( m_strIllumination.c_str(), pd3dDevice, m_pIlluminationTex, 0, 0, TRUE )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L49) **call_expression** `m_strIllumination.c_str()`

### DXMATERIAL_HLSL::ReleaseTexture — [L53–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L53-L58)

`void DXMATERIAL_HLSL::ReleaseTexture()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L55) **call_expression** `TextureManager::ReleaseTexture( m_strNormal.c_str(), m_pNormalMapTex )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L55) **call_expression** `m_strNormal.c_str()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L55) **if_statement** `if( m_pNormalMapTex )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L56) **call_expression** `TextureManager::ReleaseTexture( m_strSpecular.c_str(), m_pSpecularMapTex )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L56) **call_expression** `m_strSpecular.c_str()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L56) **if_statement** `if( m_pSpecularMapTex )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L57) **call_expression** `TextureManager::ReleaseTexture( m_strIllumination.c_str(), m_pIlluminationTex )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L57) **call_expression** `m_strIllumination.c_str()`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L57) **if_statement** `if( m_pIlluminationTex )`

### DXMATERIAL_HLSL::Clone — [L60–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L60-L69)

`void DXMATERIAL_HLSL::Clone( LPDIRECT3DDEVICEQ pd3dDevice, DXMATERIAL_HLSL* pSrc )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L62) **assignment_expression** `*this = *pSrc`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L64) **assignment_expression** `m_pNormalMapTex = NULL`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L65) **assignment_expression** `m_pSpecularMapTex = NULL`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L66) **assignment_expression** `m_pIlluminationTex = NULL`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L68) **call_expression** `LodingTexture( pd3dDevice )`

### DXMATERIAL_HLSL::Save — [L71–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L71-L83)

`void DXMATERIAL_HLSL::Save( basestream& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L73) **binary_expression** `SFile << m_emRenderType`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L75) **binary_expression** `SFile << m_fNormalPower`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L76) **binary_expression** `SFile << m_fSpecPower`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L77) **binary_expression** `SFile << m_fIllumiPower`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L79) **binary_expression** `SFile << m_strSrcTex`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L80) **binary_expression** `SFile << m_strNormal`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L81) **binary_expression** `SFile << m_strSpecular`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L82) **binary_expression** `SFile << m_strIllumination`

### DXMATERIAL_HLSL::Load — [L85–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L85-L102)

`void DXMATERIAL_HLSL::Load( LPDIRECT3DDEVICEQ pd3dDevice, basestream& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L88) **binary_expression** `SFile >> dwType`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L89) **assignment_expression** `m_emRenderType = (EMNORMALTYPE)dwType`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L89) **cast_expression** `(EMNORMALTYPE)dwType`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L91) **binary_expression** `SFile >> m_fNormalPower`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L92) **binary_expression** `SFile >> m_fSpecPower`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L93) **binary_expression** `SFile >> m_fIllumiPower`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L95) **binary_expression** `SFile >> m_strSrcTex`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L96) **binary_expression** `SFile >> m_strNormal`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L97) **binary_expression** `SFile >> m_strSpecular`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L98) **binary_expression** `SFile >> m_strIllumination`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L101) **call_expression** `LodingTexture( pd3dDevice )`

### DxMaterialHLSL::DxMaterialHLSL — [L109–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L109-L113)

`DxMaterialHLSL::DxMaterialHLSL() : m_pMaterials(NULL), m_dwMaterialNUM(0L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxMaterialHLSL::~DxMaterialHLSL — [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L115-L118)

`DxMaterialHLSL::~DxMaterialHLSL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L117) **call_expression** `CleanUp()`

### DxMaterialHLSL::CleanUp — [L120–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L120-L124)

`void DxMaterialHLSL::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L122) **assignment_expression** `m_dwMaterialNUM = 0`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L123) **call_expression** `SAFE_DELETE_ARRAY( m_pMaterials )`

### CloneSameSrcTex — [L126–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L126-L142)

`void CloneSameSrcTex( DXMATERIAL_HLSL& sDest, DXMATERIAL_HLSL* pSrc, DWORD dwMaterialSRC )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L128) **if_statement** `if( !pSrc )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L128) **return_statement** `return;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L128) **unary_expression** `!pSrc`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L130) **binary_expression** `i<dwMaterialSRC`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L130) **for_statement** `for( DWORD i=0; i<dwMaterialSRC; ++i )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L130) **init_declarator** `i=0`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L130) **update_expression** `++i`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L132) **binary_expression** `sDest.m_strSrcTex == pSrc[i].m_strSrcTex`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L132) **if_statement** `if( sDest.m_strSrcTex == pSrc[i].m_strSrcTex )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L134) **assignment_expression** `sDest = pSrc[i]`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L135) **assignment_expression** `sDest.m_pNormalMapTex = NULL`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L136) **assignment_expression** `sDest.m_pSpecularMapTex = NULL`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L137) **assignment_expression** `sDest.m_pIlluminationTex = NULL`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L139) **return_statement** `return;`

### DxMaterialHLSL::OnCreateDevice — [L144–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L144-L165)

`void DxMaterialHLSL::OnCreateDevice( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMATERIAL pMaterials, DWORD dwMaterialNUM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L146) **init_declarator** `* m_pTemp = new DXMATERIAL_HLSL[ dwMaterialNUM ]`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L146) **new_expression** `new DXMATERIAL_HLSL[ dwMaterialNUM ]`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L149) **binary_expression** `i<dwMaterialNUM`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L149) **for_statement** `for( DWORD i=0; i<dwMaterialNUM; ++i )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L149) **init_declarator** `i=0`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L149) **update_expression** `++i`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L151) **assignment_expression** `m_pTemp[i].m_strSrcTex = pMaterials[i].pTextureFilename`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L152) **call_expression** `CloneSameSrcTex( m_pTemp[i], m_pMaterials, m_dwMaterialNUM )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L156) **binary_expression** `i<dwMaterialNUM`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L156) **for_statement** `for( DWORD i=0; i<dwMaterialNUM; ++i )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L156) **init_declarator** `i=0`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L156) **update_expression** `++i`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L158) **call_expression** `m_pTemp[i].LodingTexture( pd3dDevice )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L162) **call_expression** `CleanUp()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L163) **assignment_expression** `m_dwMaterialNUM = dwMaterialNUM`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L164) **assignment_expression** `m_pMaterials = m_pTemp`

### DxMaterialHLSL::OnDestroyDevice — [L167–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L167-L174)

`void DxMaterialHLSL::OnDestroyDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L170) **binary_expression** `i<m_dwMaterialNUM`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L170) **for_statement** `for( DWORD i=0; i<m_dwMaterialNUM; ++i )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L170) **init_declarator** `i=0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L170) **update_expression** `++i`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L172) **call_expression** `m_pMaterials[i].ReleaseTexture()`

### DxMaterialHLSL::ReleaseTexture — [L176–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L176-L182)

`void DxMaterialHLSL::ReleaseTexture()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L178) **binary_expression** `i<m_dwMaterialNUM`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L178) **for_statement** `for ( DWORD i=0; i<m_dwMaterialNUM; i++ )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L178) **init_declarator** `i=0`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L178) **update_expression** `i++`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L180) **call_expression** `m_pMaterials[i].ReleaseTexture()`

### DxMaterialHLSL::ReloadTexture — [L184–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L184-L192)

`void DxMaterialHLSL::ReloadTexture()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L186) **binary_expression** `i<m_dwMaterialNUM`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L186) **for_statement** `for ( DWORD i=0; i<m_dwMaterialNUM; i++ )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L186) **init_declarator** `i=0`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L186) **update_expression** `i++`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L188) **call_expression** `TextureManager::GetTexture( m_pMaterials[i].m_strNormal.c_str(), m_pMaterials[i].m_pNormalMapTex )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L188) **call_expression** `m_pMaterials[i].m_strNormal.c_str()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L188) **if_statement** `if( !m_pMaterials[i].m_pNormalMapTex )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L188) **unary_expression** `!m_pMaterials[i].m_pNormalMapTex`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L189) **call_expression** `TextureManager::GetTexture( m_pMaterials[i].m_strSpecular.c_str(), m_pMaterials[i].m_pSpecularMapTex )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L189) **call_expression** `m_pMaterials[i].m_strSpecular.c_str()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L189) **if_statement** `if( !m_pMaterials[i].m_pSpecularMapTex )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L189) **unary_expression** `!m_pMaterials[i].m_pSpecularMapTex`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L190) **call_expression** `TextureManager::GetTexture( m_pMaterials[i].m_strIllumination.c_str(), m_pMaterials[i].m_pIlluminationTex )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L190) **call_expression** `m_pMaterials[i].m_strIllumination.c_str()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L190) **if_statement** `if( !m_pMaterials[i].m_pIlluminationTex )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L190) **unary_expression** `!m_pMaterials[i].m_pIlluminationTex`

### DxMaterialHLSL::Clone — [L194–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L194-L205)

`void DxMaterialHLSL::Clone( LPDIRECT3DDEVICEQ pd3dDevice, DxMaterialHLSL* pSrc )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L196) **call_expression** `CleanUp()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L198) **assignment_expression** `m_dwMaterialNUM = pSrc->m_dwMaterialNUM`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L200) **assignment_expression** `m_pMaterials = new DXMATERIAL_HLSL[ m_dwMaterialNUM ]`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L200) **new_expression** `new DXMATERIAL_HLSL[ m_dwMaterialNUM ]`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L201) **binary_expression** `i<m_dwMaterialNUM`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L201) **for_statement** `for( DWORD i=0; i<m_dwMaterialNUM; ++i )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L201) **init_declarator** `i=0`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L201) **update_expression** `++i`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L203) **call_expression** `m_pMaterials[i].Clone( pd3dDevice, &pSrc->m_pMaterials[i] )`

### DxMaterialHLSL::Save — [L207–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L207-L219)

`void DxMaterialHLSL::Save( basestream& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L209) **binary_expression** `SFile << VERSION`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L210) **call_expression** `SFile.BeginBlock( EMBLOCK_01 )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L212) **binary_expression** `SFile << m_dwMaterialNUM`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L213) **binary_expression** `i<m_dwMaterialNUM`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L213) **for_statement** `for( DWORD i=0; i<m_dwMaterialNUM; ++i )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L213) **init_declarator** `i=0`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L213) **update_expression** `++i`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L215) **call_expression** `m_pMaterials[i].Save( SFile )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L218) **call_expression** `SFile.EndBlock( EMBLOCK_01 )`

### DxMaterialHLSL::Load — [L221–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L221-L245)

`void DxMaterialHLSL::Load( LPDIRECT3DDEVICEQ pd3dDevice, basestream& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L223) **call_expression** `CleanUp()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L225) **init_declarator** `dwVER(0L)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L226) **init_declarator** `dwBufferSize(0L)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L228) **binary_expression** `SFile >> dwVER`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L229) **binary_expression** `SFile >> dwBufferSize`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L231) **binary_expression** `dwVER==VERSION`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L231) **if_statement** `if( dwVER==VERSION )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L233) **binary_expression** `SFile >> m_dwMaterialNUM`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L235) **assignment_expression** `m_pMaterials = new DXMATERIAL_HLSL[ m_dwMaterialNUM ]`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L235) **new_expression** `new DXMATERIAL_HLSL[ m_dwMaterialNUM ]`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L236) **binary_expression** `i<m_dwMaterialNUM`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L236) **for_statement** `for( DWORD i=0; i<m_dwMaterialNUM; ++i )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L236) **init_declarator** `i=0`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L236) **update_expression** `++i`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L238) **call_expression** `m_pMaterials[i].Load( pd3dDevice, SFile )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L243) **binary_expression** `SFile.GetfTell() + dwBufferSize`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L243) **call_expression** `SFile.GetfTell()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L243) **call_expression** `SFile.SetOffSet( SFile.GetfTell() + dwBufferSize )`

## Global, member initializer and inline expression evidence
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L107) **init_declarator** `DxMaterialHLSL::VERSION = 0x0100`

## Call-name cross-reference candidates
- [`BeginBlock`](../../../symbols/14.md#sym-14752cf98c654bceb6740996dae1b8f65fdfdefc): [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L210)
- [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L29), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L117), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L162), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L196), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L223)
- [`Clone`](../../../symbols/d8.md#sym-d8cdb573350de78596e4852bc9cacfc94e8d17ed): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L203)
- [`CloneSameSrcTex`](../../../symbols/c6.md#sym-c6d143eee52c4adb803c72f58ff8858d858de20b): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L152)
- [`EndBlock`](../../../symbols/f1.md#sym-f106195508155dc2ce9583ee301da36bc226d90e): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L218)
- [`GetTexture`](../../../symbols/38.md#sym-384a329994743ba88df06334c666168473ee1391): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L188), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L189), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L190)
- [`GetfTell`](../../../symbols/83.md#sym-836a3cdfbb5868d350652a7a6b21321bfac52d95): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L243)
- [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa): [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L238)
- [`LoadTexture`](../../../symbols/e6.md#sym-e6fb5b5938b524d9bf7e67f2f9ec1815ad5afcf1): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L41), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L45), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L49)
- [`LodingTexture`](../../../symbols/59.md#sym-59d4c4b35f9fcfe7ff1f9ead0680016c393b816c): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L68), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L101), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L158)
- [`ReleaseTexture`](../../../symbols/34.md#sym-34173ccf84896183112c54bf64008a06705d7115): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L34), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L55), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L56), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L57), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L172), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L180)
- [`SAFE_DELETE_ARRAY`](../../../symbols/28.md#sym-286ad9bf6f23a6016914363c7f6478364ab875e9): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L123)
- [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873): [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L215)
- [`SetOffSet`](../../../symbols/9d.md#sym-9dd94844827ecf51433076fa5bf28cdfb49d1c59): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L243)
- [`_T`](../../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L21), [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L22), [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L23), [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L24)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L41), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L45), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L49), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L55), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L56), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L57), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L188), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L189), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L190)
- [`empty`](../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L39), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L43), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L47)

## Lexical fallback (review macro or parser coverage)
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L60) `void DXMATERIAL_HLSL::Clone( LPDIRECT3DDEVICEQ pd3dDevice, DXMATERIAL_HLSL* pSrc )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L126) `void CloneSameSrcTex( DXMATERIAL_HLSL& sDest, DXMATERIAL_HLSL* pSrc, DWORD dwMaterialSRC )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L194) `void DxMaterialHLSL::Clone( LPDIRECT3DDEVICEQ pd3dDevice, DxMaterialHLSL* pSrc )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp#L241) `else`
