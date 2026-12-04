# RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp

Source: [RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp)

- Encoding: `cp949`; lines: 248
- Parsed function definitions: 17; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L2) `.\vngainsyspage.h` — relative-casefold: [RanSource/Lib_ClientUI/Interface/VNGainSysPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L4) `ItemSlot.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/ItemSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemSlot.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L5) `BasicScrollBarEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicScrollBarEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollBarEx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L6) `./BasicScrollThumbFrame.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrame.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrame.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L7) `GLGaeaClient.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLGaeaClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L8) `GLItemMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L11-L12) **preproc_def** `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L14) **declaration** `const int CVNGainInvenPage::nSTARTLINE = 0;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L15) **declaration** `const int CVNGainInvenPage::nOUTOFRANGE = -1;`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L10) `#ifdef _DEBUG`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L11) `#define new DEBUG_NEW`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L12) `#endif`

## Function list
- [L17–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L17-L23) `CVNGainInvenPage::CVNGainInvenPage () //: m_pScrollBar ( NULL ) : m_nCurPos ( -1 )` → [`CVNGainInvenPage`](../../../symbols/92.md#sym-92200271cad528d4a0445729ebb9a220c52eab0a)
- [L25–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L25-L27) `CVNGainInvenPage::~CVNGainInvenPage ()` → [`~CVNGainInvenPage`](../../../symbols/b1.md#sym-b10b71bc0e7c2b8af749881b82ca1196a7e00f57)
- [L29–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L29-L35) `CUIControl* CVNGainInvenPage::CreateControl ( const char* szControl )` → [`CreateControl`](../../../symbols/61.md#sym-6191166fc370a8911e1cfc03b103687243aa4e25)
- [L37–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L37-L66) `void CVNGainInvenPage::CreateSubControl ()` → [`CreateSubControl`](../../../symbols/47.md#sym-47e09c42ed3fd37f8c3b0688301a5947c34d8786)
- [L68–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L68-L72) `void CVNGainInvenPage::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )` → [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)
- [L74–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L74-L93) `void CVNGainInvenPage::UpdateBLOCK ()` → [`UpdateBLOCK`](../../../symbols/c0.md#sym-c0d3c454f1566b6d52abd0e9d560c088f6477052)
- [L96–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L96-L108) `void CVNGainInvenPage::ResetAllItemSlotRender ( int nTotal )` → [`ResetAllItemSlotRender`](../../../symbols/f5.md#sym-f5b4cd9de6fde568ab2781bdedda5e6366d97145)
- [L110–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L110-L133) `void CVNGainInvenPage::SetItemSlotRender ( int nStartIndex, int nTotal )` → [`SetItemSlotRender`](../../../symbols/bc.md#sym-bc175e04984a704909941f01a4f5e68fe2fce903)
- [L135–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L135-L143) `CItemSlot* CVNGainInvenPage::CreateItemSlot ( CString strKeyword, UIGUID ControlID )` → [`CreateItemSlot`](../../../symbols/c8.md#sym-c8e2aff49aecedab021a78201818bf3df9df3538)
- [L145–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L145-L150) `void CVNGainInvenPage::LoadItem ( SINVENITEM& ref_InvenItem )` → [`LoadItem`](../../../symbols/b1.md#sym-b1bb2cdc4c7b3df7e17d2efce1960d0b3eb26df2)
- [L152–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L152-L198) `void CVNGainInvenPage::LoadItemPage ( GLInventory &ItemData )` → [`LoadItemPage`](../../../symbols/9d.md#sym-9d4999f463db4c71c50da42fb7e3fd6092421388)
- [L200–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L200-L209) `void CVNGainInvenPage::UnLoadItemPage ()` → [`UnLoadItemPage`](../../../symbols/a8.md#sym-a88211fb2453521518945d018176e2ff9a1f8e8f)
- [L211–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L211-L214) `SINVENITEM& CVNGainInvenPage::GetItem ( int nPosX, int nPosY )` → [`GetItem`](../../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99)
- [L216–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L216-L219) `void CVNGainInvenPage::UnLoadItem ( int nPosX, int nPosY )` → [`UnLoadItem`](../../../symbols/35.md#sym-3555ee3dd278b1c2990d98f02c5ab455b130361c)
- [L221–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L221-L236) `void CVNGainInvenPage::TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg )` → [`TranslateUIMessage`](../../../symbols/22.md#sym-2278064f72fe141298bd46e24104ff55f181c2b4)
- [L238–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L238-L242) `void CVNGainInvenPage::SetItemIndex ( int nPosX, int nPosY )` → [`SetItemIndex`](../../../symbols/24.md#sym-24dc1c7b9c011adcdcf1658ceb88c1eb2cb2c7c4)
- [L244–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L244-L248) `void CVNGainInvenPage::GetItemIndex ( int* pnPosX, int* pnPosY )` → [`GetItemIndex`](../../../symbols/28.md#sym-281fc975eab3831d19922fb327a002b316b359e3)

### CVNGainInvenPage::CVNGainInvenPage — [L17–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L17-L23)

`CVNGainInvenPage::CVNGainInvenPage () //: m_pScrollBar ( NULL ) : m_nCurPos ( -1 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L21) **call_expression** `memset( m_pItemSlotArray, 0, sizeof( m_pItemSlotArray ) )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L21) **sizeof_expression** `sizeof( m_pItemSlotArray )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L22) **call_expression** `memset( m_pItemSlotArrayDummy, 0, sizeof( m_pItemSlotArrayDummy ) )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L22) **sizeof_expression** `sizeof( m_pItemSlotArrayDummy )`

### CVNGainInvenPage::~CVNGainInvenPage — [L25–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L25-L27)

`CVNGainInvenPage::~CVNGainInvenPage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CVNGainInvenPage::CreateControl — [L29–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L29-L35)

`CUIControl* CVNGainInvenPage::CreateControl ( const char* szControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L31) **init_declarator** `* pControl = new CUIControl`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L31) **new_expression** `new CUIControl`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L32) **call_expression** `pControl->CreateSub ( this, szControl )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L33) **call_expression** `RegisterControl ( pControl )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L34) **return_statement** `return pControl;`

### CVNGainInvenPage::CreateSubControl — [L37–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L37-L66)

`void CVNGainInvenPage::CreateSubControl ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L39-L51) **init_declarator** `strSlotKeyword[nMAX_ONE_VIEW_SLOT] = { "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>" }`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L54) **binary_expression** `i < nMAX_ONE_VIEW_SLOT`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L54) **for_statement** `for ( int i = 0; i < nMAX_ONE_VIEW_SLOT; i++ )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L54) **init_declarator** `i = 0`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L54) **update_expression** `i++`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L56) **assignment_expression** `m_pItemSlotArrayDummy[i] = CreateControl ( strSlotKeyword[i].GetString () )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L56) **call_expression** `CreateControl ( strSlotKeyword[i].GetString () )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L56) **call_expression** `strSlotKeyword[i].GetString ()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L60) **binary_expression** `i < VNGAINSYS_INVEN_Y`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L60) **for_statement** `for ( int i = 0; i < VNGAINSYS_INVEN_Y; i++ )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L60) **init_declarator** `i = 0`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L60) **update_expression** `i++`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L62) **assignment_expression** `m_pItemSlotArray[i] = CreateItemSlot ( strSlotKeyword[0], ITEM_SLOT0 + i )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L62) **binary_expression** `ITEM_SLOT0 + i`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L62) **call_expression** `CreateItemSlot ( strSlotKeyword[0], ITEM_SLOT0 + i )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L65) **call_expression** `SetItemSlotRender ( nSTARTLINE, nMAX_ONE_VIEW_SLOT )`

### CVNGainInvenPage::Update — [L68–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L68-L72)

`void CVNGainInvenPage::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L70) **call_expression** `SetItemIndex ( nOUTOFRANGE, nOUTOFRANGE )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L71) **call_expression** `CUIGroup::Update ( x, y, LB, MB, RB, nScroll, fElapsedTime, bFirstControl )`

### CVNGainInvenPage::UpdateBLOCK — [L74–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L74-L93)

`void CVNGainInvenPage::UpdateBLOCK ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CVNGainInvenPage::ResetAllItemSlotRender — [L96–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L96-L108)

`void CVNGainInvenPage::ResetAllItemSlotRender ( int nTotal )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L98) **binary_expression** `nTotal < 0`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L98) **if_statement** `if ( nTotal < 0 )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L98) **return_statement** `return ;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L100) **binary_expression** `i < nTotal`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L100) **for_statement** `for ( int i = 0; i < nTotal; i++ )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L100) **init_declarator** `i = 0`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L100) **update_expression** `i++`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L102) **init_declarator** `* pItemSlot = m_pItemSlotArray[i]`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L103) **if_statement** `if ( pItemSlot )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L105) **call_expression** `pItemSlot->SetVisibleSingle ( FALSE )`

### CVNGainInvenPage::SetItemSlotRender — [L110–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L110-L133)

`void CVNGainInvenPage::SetItemSlotRender ( int nStartIndex, int nTotal )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L112) **binary_expression** `nTotal < 0`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L112) **if_statement** `if ( nTotal < 0 )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L112) **return_statement** `return ;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L114) **call_expression** `GetGlobalPos ()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L114) **init_declarator** `& rcParentPos = GetGlobalPos ()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L116) **binary_expression** `i < nTotal`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L116) **for_statement** `for ( int i = nStartIndex; i < nTotal; i++ )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L116) **init_declarator** `i = nStartIndex`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L116) **update_expression** `i++`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L118) **init_declarator** `* pItemSlot = m_pItemSlotArray[i]`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L119) **if_statement** `if ( pItemSlot )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L121) **binary_expression** `i - nStartIndex`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L121) **init_declarator** `nAbsoluteIndex = i - nStartIndex`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L123) **init_declarator** `* pDummyControl = m_pItemSlotArrayDummy[nAbsoluteIndex]`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L124) **call_expression** `pDummyControl->GetGlobalPos ()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L124) **init_declarator** `& rcSlotPos = pDummyControl->GetGlobalPos ()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L125) **call_expression** `pDummyControl->GetLocalPos ()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L125) **init_declarator** `& rcSlotLocalPos = pDummyControl->GetLocalPos ()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L127) **call_expression** `pItemSlot->SetLocalPos ( rcSlotLocalPos )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L128) **call_expression** `pItemSlot->SetGlobalPos ( rcSlotPos )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L130) **call_expression** `pItemSlot->SetVisibleSingle ( TRUE )`

### CVNGainInvenPage::CreateItemSlot — [L135–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L135-L143)

`CItemSlot* CVNGainInvenPage::CreateItemSlot ( CString strKeyword, UIGUID ControlID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L137) **init_declarator** `* pItemSlot = new CItemSlot`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L137) **new_expression** `new CItemSlot`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L138) **call_expression** `pItemSlot->CreateSub ( this, strKeyword.GetString (), UI_FLAG_DEFAULT, ControlID )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L138) **call_expression** `strKeyword.GetString ()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L139) **call_expression** `pItemSlot->CreateSubControl ( VNGAINSYS_INVEN_X, TRUE )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L140) **call_expression** `RegisterControl ( pItemSlot )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L142) **return_statement** `return pItemSlot;`

### CVNGainInvenPage::LoadItem — [L145–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L145-L150)

`void CVNGainInvenPage::LoadItem ( SINVENITEM& ref_InvenItem )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L147) **init_declarator** `nPosX = ref_InvenItem.wPosX`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L148) **init_declarator** `nPosY = ref_InvenItem.wPosY`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L149) **call_expression** `m_pItemSlotArray[nPosY]->SetItemImage ( nPosX, ref_InvenItem )`

### CVNGainInvenPage::LoadItemPage — [L152–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L152-L198)

`void CVNGainInvenPage::LoadItemPage ( GLInventory &ItemData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L154) **call_expression** `ItemData.GetItemList()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L154) **init_declarator** `*pItemList = ItemData.GetItemList()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L156) **binary_expression** `VNGAINSYS_INVEN_Y * VNGAINSYS_INVEN_X`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L156) **binary_expression** `pItemList->size () > (VNGAINSYS_INVEN_Y * VNGAINSYS_INVEN_X)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L156) **call_expression** `pItemList->size ()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L156) **if_statement** `if ( pItemList->size () > (VNGAINSYS_INVEN_Y * VNGAINSYS_INVEN_X) )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L158) **binary_expression** `0 && "<string>"`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L158) **call_expression** `GASSERT ( 0 && "<string>" )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L159) **return_statement** `return ;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L164) **call_expression** `pItemList->begin()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L164) **init_declarator** `iter = pItemList->begin()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L165) **call_expression** `pItemList->end()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L165) **init_declarator** `iter_end = pItemList->end()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L167) **binary_expression** `y < VNGAINSYS_INVEN_Y`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L167) **for_statement** `for ( WORD y = 0; y < VNGAINSYS_INVEN_Y; y++ )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L167) **init_declarator** `y = 0`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L167) **update_expression** `y++`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L169) **binary_expression** `x < VNGAINSYS_INVEN_X`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L169) **for_statement** `for ( WORD x = 0; x < VNGAINSYS_INVEN_X; x++ )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L169) **init_declarator** `x = 0`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L169) **update_expression** `x++`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L171) **call_expression** `GetItem ( x, y )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L171) **init_declarator** `& ref_InvenItem = GetItem ( x, y )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L172) **binary_expression** `ref_InvenItem.sItemCustom.sNativeID != NATIVEID_NULL()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L172) **call_expression** `NATIVEID_NULL()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L172) **if_statement** `if ( ref_InvenItem.sItemCustom.sNativeID != NATIVEID_NULL() )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L175) **call_expression** `pItemList->find ( foundkey )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L175) **init_declarator** `found = pItemList->find ( foundkey )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L176) **binary_expression** `found == iter_end`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L176) **if_statement** `if ( found == iter_end )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L178) **call_expression** `UnLoadItem ( x, y )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L186) **call_expression** `pItemList->begin()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L186) **init_declarator** `iter = pItemList->begin()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L187) **call_expression** `pItemList->end()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L187) **init_declarator** `iter_end = pItemList->end()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L189) **binary_expression** `iter!=iter_end`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L189) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L189) **update_expression** `++iter`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L191) **init_declarator** `* pInvenItem = (*iter).second`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L192) **call_expression** `GetItem ( pInvenItem->wPosX, pInvenItem->wPosY )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L192) **init_declarator** `& ref_InvenItemOld = GetItem ( pInvenItem->wPosX, pInvenItem->wPosY )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L193) **binary_expression** `*pInvenItem != ref_InvenItemOld`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L193) **if_statement** `if ( *pInvenItem != ref_InvenItemOld )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L195) **call_expression** `LoadItem ( *pInvenItem )`

### CVNGainInvenPage::UnLoadItemPage — [L200–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L200-L209)

`void CVNGainInvenPage::UnLoadItemPage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L202) **binary_expression** `y < VNGAINSYS_INVEN_Y`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L202) **for_statement** `for ( int y = 0; y < VNGAINSYS_INVEN_Y; y++ )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L202) **init_declarator** `y = 0`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L202) **update_expression** `y++`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L204) **binary_expression** `x < VNGAINSYS_INVEN_X`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L204) **for_statement** `for ( int x = 0; x < VNGAINSYS_INVEN_X; x++ )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L204) **init_declarator** `x = 0`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L204) **update_expression** `x++`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L206) **call_expression** `UnLoadItem ( x, y )`

### CVNGainInvenPage::GetItem — [L211–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L211-L214)

`SINVENITEM& CVNGainInvenPage::GetItem ( int nPosX, int nPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L213) **call_expression** `m_pItemSlotArray[nPosY]->GetItemImage ( nPosX )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L213) **return_statement** `return m_pItemSlotArray[nPosY]->GetItemImage ( nPosX );`

### CVNGainInvenPage::UnLoadItem — [L216–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L216-L219)

`void CVNGainInvenPage::UnLoadItem ( int nPosX, int nPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L218) **call_expression** `m_pItemSlotArray[nPosY]->ResetItemImage ( nPosX )`

### CVNGainInvenPage::TranslateUIMessage — [L221–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L221-L236)

`void CVNGainInvenPage::TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L223) **binary_expression** `ControlID < ITEM_SLOT_END`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L223) **binary_expression** `ITEM_SLOT0 <= ControlID`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L223) **binary_expression** `ITEM_SLOT0 <= ControlID && ControlID < ITEM_SLOT_END`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L223) **if_statement** `if ( ITEM_SLOT0 <= ControlID && ControlID < ITEM_SLOT_END )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L225) **call_expression** `CHECK_MOUSE_IN ( dwMsg )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L225) **if_statement** `if ( CHECK_MOUSE_IN ( dwMsg ) )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L227) **binary_expression** `ControlID - ITEM_SLOT0`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L227) **init_declarator** `nPosY = ControlID - ITEM_SLOT0`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L228) **init_declarator** `* pSlot = m_pItemSlotArray[nPosY]`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L229) **call_expression** `pSlot->GetItemIndex ()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L229) **init_declarator** `nPosX = pSlot->GetItemIndex ()`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L231) **binary_expression** `nPosX < 0`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L231) **binary_expression** `nPosY < 0`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L231) **binary_expression** `nPosY < 0 \|\| nPosX < 0`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L231) **if_statement** `if ( nPosY < 0 \|\| nPosX < 0 )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L231) **return_statement** `return ;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L233) **call_expression** `SetItemIndex ( nPosX, nPosY )`

### CVNGainInvenPage::SetItemIndex — [L238–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L238-L242)

`void CVNGainInvenPage::SetItemIndex ( int nPosX, int nPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L240) **assignment_expression** `m_nPosX = nPosX`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L241) **assignment_expression** `m_nPosY = nPosY`

### CVNGainInvenPage::GetItemIndex — [L244–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L244-L248)

`void CVNGainInvenPage::GetItemIndex ( int* pnPosX, int* pnPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L246) **assignment_expression** `*pnPosX = m_nPosX`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L247) **assignment_expression** `*pnPosY = m_nPosY`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L14) **init_declarator** `CVNGainInvenPage::nSTARTLINE = 0`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L15) **init_declarator** `CVNGainInvenPage::nOUTOFRANGE = -1`

## Call-name cross-reference candidates
- [`CHECK_MOUSE_IN`](../../../symbols/98.md#sym-982dac5f4ade0db0f5b81298dfcf647eee5e560c): [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L225)
- [`CreateControl`](../../../symbols/61.md#sym-6191166fc370a8911e1cfc03b103687243aa4e25): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L56)
- [`CreateItemSlot`](../../../symbols/c8.md#sym-c8e2aff49aecedab021a78201818bf3df9df3538): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L62)
- [`CreateSub`](../../../symbols/ec.md#sym-ec24376aa744dd757e9f9538b3e46a832e890e2b): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L32), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L138)
- [`CreateSubControl`](../../../symbols/47.md#sym-47e09c42ed3fd37f8c3b0688301a5947c34d8786): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L139)
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L158)
- [`GetGlobalPos`](../../../symbols/e6.md#sym-e69849f3bb7486854069bac6d85de2066fef2209): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L114), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L124)
- [`GetItem`](../../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L171), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L192)
- [`GetItemImage`](../../../symbols/d5.md#sym-d52a8a3af6ecc1abff473071fc4e355a5a70f4cb): [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L213)
- [`GetItemIndex`](../../../symbols/28.md#sym-281fc975eab3831d19922fb327a002b316b359e3): [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L229)
- [`GetItemList`](../../../symbols/de.md#sym-ded3c68851cbd6eae29d3ef0e888d7e10830643e): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L154)
- [`GetLocalPos`](../../../symbols/61.md#sym-61186715fab1ff55f073dfc28e3497341bfea5e3): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L125)
- [`GetString`](../../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L56), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L138)
- [`LoadItem`](../../../symbols/b1.md#sym-b1bb2cdc4c7b3df7e17d2efce1960d0b3eb26df2): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L195)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L172)
- [`RegisterControl`](../../../symbols/45.md#sym-45b24828088a9cc079ecbea2b49f43733b7fe808): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L33), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L140)
- [`ResetItemImage`](../../../symbols/94.md#sym-943a4971444a7fedeb861a1741c2ef350531f88e): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L218)
- [`SetGlobalPos`](../../../symbols/e5.md#sym-e5de93b0d2cdba0758ec400b5c032b3562c1c421): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L128)
- [`SetItemImage`](../../../symbols/75.md#sym-75fdade6550e3412ae66658d79d42eeef2917c00): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L149)
- [`SetItemIndex`](../../../symbols/24.md#sym-24dc1c7b9c011adcdcf1658ceb88c1eb2cb2c7c4): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L70), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L233)
- [`SetItemSlotRender`](../../../symbols/bc.md#sym-bc175e04984a704909941f01a4f5e68fe2fce903): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L65)
- [`SetLocalPos`](../../../symbols/37.md#sym-37d2549b9a5b23757e6ba1d9996c98a114940b92): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L127)
- [`SetVisibleSingle`](../../../symbols/6a.md#sym-6a89a4a926458422592c69b35cb4b8c61b29a61a): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L105), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L130)
- [`UnLoadItem`](../../../symbols/35.md#sym-3555ee3dd278b1c2990d98f02c5ab455b130361c): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L178), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L206)
- [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L71)
- [`begin`](../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L164), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L186)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L165), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L187)
- [`find`](../../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11): [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L175)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L21), [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L22)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L156)

## Lexical fallback (review macro or parser coverage)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L19) `: m_nCurPos ( -1 )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L29) `CUIControl* CVNGainInvenPage::CreateControl ( const char* szControl )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L135) `CItemSlot* CVNGainInvenPage::CreateItemSlot ( CString strKeyword, UIGUID ControlID )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp#L244) `void CVNGainInvenPage::GetItemIndex ( int* pnPosX, int* pnPosY )`
