# RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp

Source: [RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp)

- Encoding: `utf-8-sig`; lines: 133
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L2) `../G-Logic/GLDefine.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L4) `../Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L5) `./DxTexEffVisualMaterial.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L6) `../DxCommon/DxCubeMap.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxCubeMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCubeMap.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L7) `../DxCommon/DxDynamicVB.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxDynamicVB.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDynamicVB.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L8) `../G-Logic/glperiod.h` — relative-casefold: [RanSource/Lib_Engine/G-Logic/GLPeriod.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLPeriod.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L11-L12) **preproc_def** `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L14) **declaration** `const DWORD DxTexEffVisualMaterial::TYPEID = DEF_TEXEFF_VISUALMATERIAL;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L15) **declaration** `const DWORD DxTexEffVisualMaterial::VERSION = 0x00000102;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L16) **declaration** `const char DxTexEffVisualMaterial::NAME[] = "<string>";`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L10) `#ifdef _DEBUG`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L11) `#define new DEBUG_NEW`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L12) `#endif`

## Function list
- [L18–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L18-L27) `TEXEFF_VISUALMATERIAL_PROPERTY::TEXEFF_VISUALMATERIAL_PROPERTY() : dw0(0) , dw1(0)` → [`TEXEFF_VISUALMATERIAL_PROPERTY`](../../../symbols/96.md#sym-9606b5abd634e88748ea925ccf8f4546d8defa40)
- [L29–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L29-L31) `TEXEFF_VISUALMATERIAL_PROPERTY::~TEXEFF_VISUALMATERIAL_PROPERTY()` → [`~TEXEFF_VISUALMATERIAL_PROPERTY`](../../../symbols/2d.md#sym-2db198392f182cd0920adeac9ad6b991aa536b17)
- [L33–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L33-L46) `void TEXEFF_VISUALMATERIAL_PROPERTY::Save( CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L48–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L48-L58) `void TEXEFF_VISUALMATERIAL_PROPERTY::Load_100( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile )` → [`Load_100`](../../../symbols/5f.md#sym-5f4e774ff57a172ba822fa608ab8fb4872803f4c)
- [L60–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L60-L73) `void TEXEFF_VISUALMATERIAL_PROPERTY::Load_102( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile )` → [`Load_102`](../../../symbols/51.md#sym-519841b07ba2a4162d1367a9722da852f4e0ee69)
- [L76–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L76-L78) `DxTexEffVisualMaterial::DxTexEffVisualMaterial()` → [`DxTexEffVisualMaterial`](../../../symbols/af.md#sym-afbef758c35638b593892783fa016c0c5486347f)
- [L80–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L80-L82) `DxTexEffVisualMaterial::~DxTexEffVisualMaterial()` → [`~DxTexEffVisualMaterial`](../../../symbols/73.md#sym-733150a8c5995f901e55e54f05e056f72705d209)
- [L84–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L84-L96) `void DxTexEffVisualMaterial::SetProperty( LPDIRECT3DDEVICEQ pd3dDevice, PBYTE &pProp )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L98–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L98-L100) `void DxTexEffVisualMaterial::OnCreateDevice( LPDIRECT3DDEVICEQ pd3dDevice )` → [`OnCreateDevice`](../../../symbols/de.md#sym-dec482f4da91eafc5a371bfbff30046b55e47b97)
- [L102–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L102-L104) `void DxTexEffVisualMaterial::OnReleaseDevice( LPDIRECT3DDEVICEQ pd3dDevice )` → [`OnReleaseDevice`](../../../symbols/45.md#sym-4505c8b05ec08e41121ad35b384d296ea0287585)
- [L105–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L105-L111) `void DxTexEffVisualMaterial::SavePSF( CSerialFile& SFile )` → [`SavePSF`](../../../symbols/1a.md#sym-1a4c58a775434da9ca7cd290ed516a0f9f2a2c65)
- [L113–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L113-L133) `void DxTexEffVisualMaterial::LoadPSF( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile )` → [`LoadPSF`](../../../symbols/52.md#sym-5290a7d2fd20237f04f0234bfca41faa291c97da)

### TEXEFF_VISUALMATERIAL_PROPERTY::TEXEFF_VISUALMATERIAL_PROPERTY — [L18–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L18-L27)

`TEXEFF_VISUALMATERIAL_PROPERTY::TEXEFF_VISUALMATERIAL_PROPERTY() : dw0(0) , dw1(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L22) **assignment_expression** `strVisualMaterial ="<string>"`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L23) **binary_expression** `i<100`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L23) **for_statement** `for ( int i=0; i<100; ++i )`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L23) **init_declarator** `i=0`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L23) **update_expression** `++i`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L25) **assignment_expression** `strTextures[i] = "<string>"`

### TEXEFF_VISUALMATERIAL_PROPERTY::~TEXEFF_VISUALMATERIAL_PROPERTY — [L29–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L29-L31)

`TEXEFF_VISUALMATERIAL_PROPERTY::~TEXEFF_VISUALMATERIAL_PROPERTY()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### TEXEFF_VISUALMATERIAL_PROPERTY::Save — [L33–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L33-L46)

`void TEXEFF_VISUALMATERIAL_PROPERTY::Save( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L35) **binary_expression** `SFile << strVisualMaterial`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L36) **binary_expression** `SFile << dw0`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L37) **binary_expression** `SFile << dw1`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L39) **binary_expression** `i<dw0`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L39) **for_statement** `for ( DWORD i=0; i<dw0; ++i )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L39) **init_declarator** `i=0`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L39) **update_expression** `++i`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L41) **binary_expression** `SFile << strTextures[i]`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L44) **binary_expression** `SFile << DWORD(4)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L44) **call_expression** `DWORD(4)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L45) **binary_expression** `SFile << DWORD(0)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L45) **call_expression** `DWORD(0)`

### TEXEFF_VISUALMATERIAL_PROPERTY::Load_100 — [L48–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L48-L58)

`void TEXEFF_VISUALMATERIAL_PROPERTY::Load_100( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L50) **binary_expression** `SFile >> strVisualMaterial`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L51) **binary_expression** `SFile >> dw0`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L52) **binary_expression** `SFile >> dw1`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L54) **binary_expression** `i<dw0`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L54) **for_statement** `for ( DWORD i=0; i<dw0; ++i )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L54) **init_declarator** `i=0`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L54) **update_expression** `++i`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L56) **binary_expression** `SFile >> strTextures[i]`

### TEXEFF_VISUALMATERIAL_PROPERTY::Load_102 — [L60–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L60-L73)

`void TEXEFF_VISUALMATERIAL_PROPERTY::Load_102( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L62) **binary_expression** `SFile >> strVisualMaterial`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L63) **binary_expression** `SFile >> dw0`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L64) **binary_expression** `SFile >> dw1`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L66) **binary_expression** `i<dw0`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L66) **for_statement** `for ( DWORD i=0; i<dw0; ++i )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L66) **init_declarator** `i=0`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L66) **update_expression** `++i`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L68) **binary_expression** `SFile >> strTextures[i]`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L71) **call_expression** `SFile.ReadBlockSize()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L71) **init_declarator** `dwBlockSize = SFile.ReadBlockSize()`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L72) **binary_expression** `SFile.GetfTell()+dwBlockSize`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L72) **call_expression** `SFile.GetfTell()`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L72) **call_expression** `SFile.SetOffSet ( SFile.GetfTell()+dwBlockSize )`

### DxTexEffVisualMaterial::DxTexEffVisualMaterial — [L76–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L76-L78)

`DxTexEffVisualMaterial::DxTexEffVisualMaterial()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxTexEffVisualMaterial::~DxTexEffVisualMaterial — [L80–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L80-L82)

`DxTexEffVisualMaterial::~DxTexEffVisualMaterial()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxTexEffVisualMaterial::SetProperty — [L84–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L84-L96)

`void DxTexEffVisualMaterial::SetProperty( LPDIRECT3DDEVICEQ pd3dDevice, PBYTE &pProp )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L86) **cast_expression** `(TEXEFF_VISUALMATERIAL_PROPERTY*)pProp`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L86) **init_declarator** `* pTemp = (TEXEFF_VISUALMATERIAL_PROPERTY*)pProp`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L88) **assignment_expression** `m_sProp.strVisualMaterial = pTemp->strVisualMaterial`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L89) **assignment_expression** `m_sProp.dw0 = pTemp->dw0`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L90) **assignment_expression** `m_sProp.dw1 = pTemp->dw1`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L92) **binary_expression** `i<100`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L92) **for_statement** `for ( int i=0; i<100; ++i )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L92) **init_declarator** `i=0`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L92) **update_expression** `++i`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L94) **assignment_expression** `m_sProp.strTextures[i] = pTemp->strTextures[i]`

### DxTexEffVisualMaterial::OnCreateDevice — [L98–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L98-L100)

`void DxTexEffVisualMaterial::OnCreateDevice( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxTexEffVisualMaterial::OnReleaseDevice — [L102–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L102-L104)

`void DxTexEffVisualMaterial::OnReleaseDevice( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxTexEffVisualMaterial::SavePSF — [L105–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L105-L111)

`void DxTexEffVisualMaterial::SavePSF( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L107) **binary_expression** `SFile << VERSION`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L108) **call_expression** `SFile.BeginBlock( EMBLOCK_02 )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L109) **call_expression** `m_sProp.Save( SFile )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L110) **call_expression** `SFile.EndBlock( EMBLOCK_02 )`

### DxTexEffVisualMaterial::LoadPSF — [L113–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L113-L133)

`void DxTexEffVisualMaterial::LoadPSF( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L117) **binary_expression** `SFile >> dwVer`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L118) **binary_expression** `SFile >> dwSize`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L120) **binary_expression** `dwVer==VERSION`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L120) **if_statement** `if( dwVer==VERSION )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L122) **call_expression** `m_sProp.Load_102( pd3dDevice, SFile )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L124) **binary_expression** `dwVer==0x00000100`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L124) **if_statement** `if( dwVer==0x00000100 )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L126) **call_expression** `m_sProp.Load_100( pd3dDevice, SFile )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L130) **call_expression** `SFile.GetfTell()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L130) **init_declarator** `dwCurBuffer = SFile.GetfTell()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L131) **binary_expression** `dwCurBuffer+dwSize`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L131) **call_expression** `SFile.SetOffSet( dwCurBuffer+dwSize )`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L14) **init_declarator** `DxTexEffVisualMaterial::TYPEID = DEF_TEXEFF_VISUALMATERIAL`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L15) **init_declarator** `DxTexEffVisualMaterial::VERSION = 0x00000102`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L16) **init_declarator** `DxTexEffVisualMaterial::NAME[] = "<string>"`

## Call-name cross-reference candidates
- [`BeginBlock`](../../../symbols/14.md#sym-14752cf98c654bceb6740996dae1b8f65fdfdefc): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L108)
- [`DWORD`](../../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L45)
- [`EndBlock`](../../../symbols/f1.md#sym-f106195508155dc2ce9583ee301da36bc226d90e): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L110)
- [`GetfTell`](../../../symbols/83.md#sym-836a3cdfbb5868d350652a7a6b21321bfac52d95): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L72), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L130)
- [`Load_100`](../../../symbols/5f.md#sym-5f4e774ff57a172ba822fa608ab8fb4872803f4c): [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L126)
- [`Load_102`](../../../symbols/51.md#sym-519841b07ba2a4162d1367a9722da852f4e0ee69): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L122)
- [`ReadBlockSize`](../../../symbols/ee.md#sym-ee04e836ab18f100943b9f157152a67373f3646d): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L71)
- [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L109)
- [`SetOffSet`](../../../symbols/9d.md#sym-9dd94844827ecf51433076fa5bf28cdfb49d1c59): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L72), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L131)

## Lexical fallback (review macro or parser coverage)
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp#L128) `else`
