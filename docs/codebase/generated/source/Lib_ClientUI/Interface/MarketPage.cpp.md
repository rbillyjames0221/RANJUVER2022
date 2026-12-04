# RanSource/Lib_ClientUI/Interface/MarketPage.cpp

Source: [RanSource/Lib_ClientUI/Interface/MarketPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp)

- Encoding: `cp949`; lines: 243
- Parsed function definitions: 16; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L2) `MarketPage.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/MarketPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L3) `ItemSlot.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/ItemSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemSlot.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L4) `BasicScrollBarEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicScrollBarEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollBarEx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L5) `./BasicScrollThumbFrame.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrame.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrame.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L6) `GLItemMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L7) `GLGaeaClient.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLGaeaClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.h)

## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L10-L11) **preproc_def** `#define new DEBUG_NEW`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L13) **declaration** `const int CMarketPage::nSTARTLINE = 0;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L14) **declaration** `const int CMarketPage::nOUTOFRANGE = -1;`

## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L9) `#ifdef _DEBUG`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L10) `#define new DEBUG_NEW`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L11) `#endif`

## Function list
- [L16–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L16-L23) `CMarketPage::CMarketPage () : m_pScrollBar ( NULL ), m_nCurPos ( -1 )` → [`CMarketPage`](../../../symbols/66.md#sym-66945f032fe9d793373ad67a1024f28922df72d4)
- [L25–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L25-L27) `CMarketPage::~CMarketPage ()` → [`~CMarketPage`](../../../symbols/c1.md#sym-c1890b87f640b54f45e8c2e6fc63c424b24439ce)
- [L29–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L29-L35) `CUIControl* CMarketPage::CreateControl ( const char* szControl )` → [`CreateControl`](../../../symbols/61.md#sym-6191166fc370a8911e1cfc03b103687243aa4e25)
- [L37–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L37-L76) `void CMarketPage::CreateSubControl ()` → [`CreateSubControl`](../../../symbols/47.md#sym-47e09c42ed3fd37f8c3b0688301a5947c34d8786)
- [L78–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L78-L109) `void CMarketPage::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )` → [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)
- [L111–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L111-L123) `void CMarketPage::ResetAllItemSlotRender ( int nTotal )` → [`ResetAllItemSlotRender`](../../../symbols/f5.md#sym-f5b4cd9de6fde568ab2781bdedda5e6366d97145)
- [L125–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L125-L148) `void CMarketPage::SetItemSlotRender ( int nStartIndex, int nTotal )` → [`SetItemSlotRender`](../../../symbols/bc.md#sym-bc175e04984a704909941f01a4f5e68fe2fce903)
- [L150–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L150-L157) `CItemSlot* CMarketPage::CreateItemSlot ( CString strKeyword, UIGUID ControlID )` → [`CreateItemSlot`](../../../symbols/c8.md#sym-c8e2aff49aecedab021a78201818bf3df9df3538)
- [L159–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L159-L163) `void CMarketPage::SetItemIndex ( int nPosX, int nPosY )` → [`SetItemIndex`](../../../symbols/24.md#sym-24dc1c7b9c011adcdcf1658ceb88c1eb2cb2c7c4)
- [L165–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L165-L169) `void CMarketPage::GetItemIndex ( int* pnPosX, int* pnPosY )` → [`GetItemIndex`](../../../symbols/28.md#sym-281fc975eab3831d19922fb327a002b316b359e3)
- [L171–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L171-L184) `void CMarketPage::TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg )` → [`TranslateUIMessage`](../../../symbols/22.md#sym-2278064f72fe141298bd46e24104ff55f181c2b4)
- [L186–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L186-L191) `void CMarketPage::LoadItem ( SINVENITEM& ref_InvenItem )` → [`LoadItem`](../../../symbols/b1.md#sym-b1bb2cdc4c7b3df7e17d2efce1960d0b3eb26df2)
- [L193–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L193-L221) `void CMarketPage::LoadItemPage ( GLInventory &ItemData )` → [`LoadItemPage`](../../../symbols/9d.md#sym-9d4999f463db4c71c50da42fb7e3fd6092421388)
- [L224–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L224-L233) `void CMarketPage::UnLoadItemPage ()` → [`UnLoadItemPage`](../../../symbols/a8.md#sym-a88211fb2453521518945d018176e2ff9a1f8e8f)
- [L235–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L235-L238) `SINVENITEM& CMarketPage::GetItem ( int nPosX, int nPosY )` → [`GetItem`](../../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99)
- [L240–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L240-L243) `void CMarketPage::UnLoadItem ( int nPosX, int nPosY )` → [`UnLoadItem`](../../../symbols/35.md#sym-3555ee3dd278b1c2990d98f02c5ab455b130361c)

### CMarketPage::CMarketPage — [L16–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L16-L23)

`CMarketPage::CMarketPage () : m_pScrollBar ( NULL ), m_nCurPos ( -1 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L21) **binary_expression** `sizeof ( CItemSlot* ) * SALE_INVEN_Y`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L21) **call_expression** `memset ( m_pItemSlotArray, 0, sizeof ( CItemSlot* ) * SALE_INVEN_Y )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L21) **sizeof_expression** `sizeof ( CItemSlot* )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L22) **binary_expression** `sizeof ( CUIControl* ) * nMAX_ONE_VIEW_SLOT`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L22) **call_expression** `memset ( m_pItemSlotArrayDummy, 0, sizeof ( CUIControl* ) * nMAX_ONE_VIEW_SLOT )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L22) **sizeof_expression** `sizeof ( CUIControl* )`

### CMarketPage::~CMarketPage — [L25–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L25-L27)

`CMarketPage::~CMarketPage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CMarketPage::CreateControl — [L29–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L29-L35)

`CUIControl* CMarketPage::CreateControl ( const char* szControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L31) **init_declarator** `* pControl = new CUIControl`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L31) **new_expression** `new CUIControl`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L32) **call_expression** `pControl->CreateSub ( this, szControl )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L33) **call_expression** `RegisterControl ( pControl )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L34) **return_statement** `return pControl;`

### CMarketPage::CreateSubControl — [L37–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L37-L76)

`void CMarketPage::CreateSubControl ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L39-L49) **init_declarator** `strSlotKeyword[nMAX_ONE_VIEW_SLOT] = { "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", }`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L52) **binary_expression** `i < nMAX_ONE_VIEW_SLOT`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L52) **for_statement** `for ( int i = 0; i < nMAX_ONE_VIEW_SLOT; i++ )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L52) **init_declarator** `i = 0`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L52) **update_expression** `i++`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L54) **assignment_expression** `m_pItemSlotArrayDummy[i] = CreateControl ( strSlotKeyword[i].GetString () )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L54) **call_expression** `CreateControl ( strSlotKeyword[i].GetString () )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L54) **call_expression** `strSlotKeyword[i].GetString ()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L58) **init_declarator** `nExampleCount = 8`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L60) **binary_expression** `i < nExampleCount`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L60) **for_statement** `for ( int i = 0; i < nExampleCount; i++ )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L60) **init_declarator** `i = 0`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L60) **update_expression** `i++`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L62) **assignment_expression** `m_pItemSlotArray[i] = CreateItemSlot ( strSlotKeyword[0], ITEM_SLOT0 + i )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L62) **binary_expression** `ITEM_SLOT0 + i`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L62) **call_expression** `CreateItemSlot ( strSlotKeyword[0], ITEM_SLOT0 + i )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L67) **init_declarator** `* pScrollBar = new CBasicScrollBarEx`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L67) **new_expression** `new CBasicScrollBarEx`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L68) **binary_expression** `UI_FLAG_RIGHT \| UI_FLAG_YSIZE`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L68) **call_expression** `pScrollBar->CreateSub ( this, "<string>", UI_FLAG_RIGHT \| UI_FLAG_YSIZE )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L69) **call_expression** `pScrollBar->CreateBaseScrollBar ( "<string>" )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L70) **call_expression** `pScrollBar->GetThumbFrame()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L70) **call_expression** `pScrollBar->GetThumbFrame()->SetState ( nExampleCount, nMAX_ONE_VIEW_SLOT )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L71) **call_expression** `RegisterControl ( pScrollBar )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L72) **assignment_expression** `m_pScrollBar = pScrollBar`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L75) **call_expression** `SetItemSlotRender ( nSTARTLINE, nMAX_ONE_VIEW_SLOT )`

### CMarketPage::Update — [L78–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L78-L109)

`void CMarketPage::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L80) **call_expression** `SetItemIndex ( nOUTOFRANGE, nOUTOFRANGE )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L81) **call_expression** `CUIGroup::Update ( x, y, LB, MB, RB, nScroll, fElapsedTime, bFirstControl )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L83) **if_statement** `if ( m_pScrollBar )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L85) **call_expression** `m_pScrollBar->GetThumbFrame ()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L85) **init_declarator** `* pThumbFrame = m_pScrollBar->GetThumbFrame ()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L86) **call_expression** `pThumbFrame->GetTotal ()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L86) **init_declarator** `nTotal = pThumbFrame->GetTotal ()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L88) **binary_expression** `nTotal <= nMAX_ONE_VIEW_SLOT`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L88) **if_statement** `if ( nTotal <= nMAX_ONE_VIEW_SLOT )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L88) **return_statement** `return ;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L90) **call_expression** `pThumbFrame->GetViewPerPage ()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L90) **init_declarator** `nViewPerPage = pThumbFrame->GetViewPerPage ()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L91) **binary_expression** `nViewPerPage < nTotal`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L91) **if_statement** `if ( nViewPerPage < nTotal )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L93) **init_declarator** `nCurPos = nSTARTLINE`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L94) **binary_expression** `nTotal - nViewPerPage`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L94) **init_declarator** `nMovableLine = nTotal - nViewPerPage`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L95) **call_expression** `pThumbFrame->GetPercent ()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L95) **init_declarator** `fPercent = pThumbFrame->GetPercent ()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L97) **assignment_expression** `nCurPos = (int)floor(fPercent * nMovableLine)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L97) **binary_expression** `fPercent * nMovableLine`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L97) **call_expression** `floor(fPercent * nMovableLine)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L97) **cast_expression** `(int)floor(fPercent * nMovableLine)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L98) **assignment_expression** `nCurPos = nSTARTLINE`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L98) **binary_expression** `nCurPos < nSTARTLINE`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L98) **if_statement** `if ( nCurPos < nSTARTLINE )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L100) **binary_expression** `m_nCurPos == nCurPos`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L100) **if_statement** `if ( m_nCurPos == nCurPos )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L100) **return_statement** `return;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L102) **assignment_expression** `m_nCurPos = nCurPos`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L104) **call_expression** `ResetAllItemSlotRender ( nTotal )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L105) **binary_expression** `nCurPos + nViewPerPage`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L105) **call_expression** `SetItemSlotRender ( nCurPos, nCurPos + nViewPerPage )`

### CMarketPage::ResetAllItemSlotRender — [L111–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L111-L123)

`void CMarketPage::ResetAllItemSlotRender ( int nTotal )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L113) **binary_expression** `nTotal < 0`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L113) **if_statement** `if ( nTotal < 0 )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L113) **return_statement** `return ;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L115) **binary_expression** `i < nTotal`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L115) **for_statement** `for ( int i = 0; i < nTotal; i++ )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L115) **init_declarator** `i = 0`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L115) **update_expression** `i++`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L117) **init_declarator** `* pItemSlot = m_pItemSlotArray[i]`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L118) **if_statement** `if ( pItemSlot )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L120) **call_expression** `pItemSlot->SetVisibleSingle ( FALSE )`

### CMarketPage::SetItemSlotRender — [L125–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L125-L148)

`void CMarketPage::SetItemSlotRender ( int nStartIndex, int nTotal )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L127) **binary_expression** `nTotal < 0`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L127) **if_statement** `if ( nTotal < 0 )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L127) **return_statement** `return ;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L129) **call_expression** `GetGlobalPos ()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L129) **init_declarator** `& rcParentPos = GetGlobalPos ()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L131) **binary_expression** `i < nTotal`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L131) **for_statement** `for ( int i = nStartIndex; i < nTotal; i++ )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L131) **init_declarator** `i = nStartIndex`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L131) **update_expression** `i++`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L133) **init_declarator** `* pItemSlot = m_pItemSlotArray[i]`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L134) **if_statement** `if ( pItemSlot )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L136) **binary_expression** `i - nStartIndex`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L136) **init_declarator** `nAbsoluteIndex = i - nStartIndex`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L138) **init_declarator** `* pDummyControl = m_pItemSlotArrayDummy[nAbsoluteIndex]`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L139) **call_expression** `pDummyControl->GetGlobalPos ()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L139) **init_declarator** `& rcSlotPos = pDummyControl->GetGlobalPos ()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L140) **call_expression** `pDummyControl->GetLocalPos ()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L140) **init_declarator** `& rcSlotLocalPos = pDummyControl->GetLocalPos ()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L142) **call_expression** `pItemSlot->SetLocalPos ( rcSlotLocalPos )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L143) **call_expression** `pItemSlot->SetGlobalPos ( rcSlotPos )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L145) **call_expression** `pItemSlot->SetVisibleSingle ( TRUE )`

### CMarketPage::CreateItemSlot — [L150–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L150-L157)

`CItemSlot* CMarketPage::CreateItemSlot ( CString strKeyword, UIGUID ControlID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L152) **init_declarator** `* pItemSlot = new CItemSlot`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L152) **new_expression** `new CItemSlot`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L153) **call_expression** `pItemSlot->CreateSub ( this, strKeyword.GetString (), UI_FLAG_DEFAULT, ControlID )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L153) **call_expression** `strKeyword.GetString ()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L154) **call_expression** `pItemSlot->CreateSubControl ( SALE_INVEN_X )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L155) **call_expression** `RegisterControl ( pItemSlot )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L156) **return_statement** `return pItemSlot;`

### CMarketPage::SetItemIndex — [L159–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L159-L163)

`void CMarketPage::SetItemIndex ( int nPosX, int nPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L161) **assignment_expression** `m_nPosX = nPosX`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L162) **assignment_expression** `m_nPosY = nPosY`

### CMarketPage::GetItemIndex — [L165–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L165-L169)

`void CMarketPage::GetItemIndex ( int* pnPosX, int* pnPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L167) **assignment_expression** `*pnPosX = m_nPosX`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L168) **assignment_expression** `*pnPosY = m_nPosY`

### CMarketPage::TranslateUIMessage — [L171–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L171-L184)

`void CMarketPage::TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L173) **binary_expression** `ControlID < ITEM_SLOT_END`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L173) **binary_expression** `ITEM_SLOT0 <= ControlID`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L173) **binary_expression** `ITEM_SLOT0 <= ControlID && ControlID < ITEM_SLOT_END`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L173) **if_statement** `if ( ITEM_SLOT0 <= ControlID && ControlID < ITEM_SLOT_END )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L175) **call_expression** `CHECK_MOUSE_IN ( dwMsg )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L175) **if_statement** `if ( CHECK_MOUSE_IN ( dwMsg ) )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L177) **binary_expression** `ControlID - ITEM_SLOT0`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L177) **init_declarator** `nPosY = ControlID - ITEM_SLOT0`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L178) **init_declarator** `* pSlot = m_pItemSlotArray[nPosY]`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L179) **call_expression** `pSlot->GetItemIndex ()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L179) **init_declarator** `nPosX = pSlot->GetItemIndex ()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L181) **call_expression** `SetItemIndex ( nPosX, nPosY )`

### CMarketPage::LoadItem — [L186–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L186-L191)

`void CMarketPage::LoadItem ( SINVENITEM& ref_InvenItem )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L188) **init_declarator** `nPosX = ref_InvenItem.wPosX`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L189) **init_declarator** `nPosY = ref_InvenItem.wPosY`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L190) **call_expression** `m_pItemSlotArray[nPosY]->SetItemImage ( nPosX, ref_InvenItem )`

### CMarketPage::LoadItemPage — [L193–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L193-L221)

`void CMarketPage::LoadItemPage ( GLInventory &ItemData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L197) **call_expression** `ItemData.GetItemList()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L197) **init_declarator** `*ItemList = ItemData.GetItemList()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L199) **binary_expression** `ItemList->size () > (SALE_INVEN_Y * SALE_INVEN_X)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L199) **binary_expression** `SALE_INVEN_Y * SALE_INVEN_X`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L199) **call_expression** `ItemList->size ()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L199) **if_statement** `if ( ItemList->size () > (SALE_INVEN_Y * SALE_INVEN_X) )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L201) **binary_expression** `0 && "<string>"`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L201) **call_expression** `GASSERT ( 0 && "<string>" )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L202) **return_statement** `return ;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L205) **call_expression** `ItemList->begin()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L205) **init_declarator** `iter = ItemList->begin()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L206) **call_expression** `ItemList->end()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L206) **init_declarator** `iter_end = ItemList->end()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L209) **binary_expression** `iter!=iter_end`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L209) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L209) **update_expression** `++iter`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L211) **init_declarator** `* pInvenItem = (*iter).second`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L212) **init_declarator** `&ref_ItemCustom = pInvenItem->sItemCustom`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L213) **call_expression** `GLItemMan::GetInstance()`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L213) **call_expression** `GLItemMan::GetInstance().GetItem ( ref_ItemCustom.sNativeID )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L213) **init_declarator** `* pItemData = GLItemMan::GetInstance().GetItem ( ref_ItemCustom.sNativeID )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L214) **continue_statement** `continue;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L214) **if_statement** `if ( !pItemData )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L214) **unary_expression** `!pItemData`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L219) **call_expression** `LoadItem ( *pInvenItem )`

### CMarketPage::UnLoadItemPage — [L224–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L224-L233)

`void CMarketPage::UnLoadItemPage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L226) **binary_expression** `y < SALE_INVEN_Y`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L226) **for_statement** `for ( int y = 0; y < SALE_INVEN_Y; y++ )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L226) **init_declarator** `y = 0`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L226) **update_expression** `y++`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L228) **binary_expression** `x < SALE_INVEN_X`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L228) **for_statement** `for ( int x = 0; x < SALE_INVEN_X; x++ )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L228) **init_declarator** `x = 0`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L228) **update_expression** `x++`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L230) **call_expression** `UnLoadItem ( x, y )`

### CMarketPage::GetItem — [L235–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L235-L238)

`SINVENITEM& CMarketPage::GetItem ( int nPosX, int nPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L237) **call_expression** `m_pItemSlotArray[nPosY]->GetItemImage ( nPosX )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L237) **return_statement** `return m_pItemSlotArray[nPosY]->GetItemImage ( nPosX );`

### CMarketPage::UnLoadItem — [L240–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L240-L243)

`void CMarketPage::UnLoadItem ( int nPosX, int nPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L242) **call_expression** `m_pItemSlotArray[nPosY]->ResetItemImage ( nPosX )`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L13) **init_declarator** `CMarketPage::nSTARTLINE = 0`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L14) **init_declarator** `CMarketPage::nOUTOFRANGE = -1`

## Call-name cross-reference candidates
- [`CHECK_MOUSE_IN`](../../../symbols/98.md#sym-982dac5f4ade0db0f5b81298dfcf647eee5e560c): [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L175)
- [`CreateBaseScrollBar`](../../../symbols/7f.md#sym-7fbabda95a310d30b446ca5d75785f86777b111a): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L69)
- [`CreateControl`](../../../symbols/61.md#sym-6191166fc370a8911e1cfc03b103687243aa4e25): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L54)
- [`CreateItemSlot`](../../../symbols/c8.md#sym-c8e2aff49aecedab021a78201818bf3df9df3538): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L62)
- [`CreateSub`](../../../symbols/ec.md#sym-ec24376aa744dd757e9f9538b3e46a832e890e2b): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L32), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L68), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L153)
- [`CreateSubControl`](../../../symbols/47.md#sym-47e09c42ed3fd37f8c3b0688301a5947c34d8786): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L154)
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L201)
- [`GetGlobalPos`](../../../symbols/e6.md#sym-e69849f3bb7486854069bac6d85de2066fef2209): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L129), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L139)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L213)
- [`GetItem`](../../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L213)
- [`GetItemImage`](../../../symbols/d5.md#sym-d52a8a3af6ecc1abff473071fc4e355a5a70f4cb): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L237)
- [`GetItemIndex`](../../../symbols/28.md#sym-281fc975eab3831d19922fb327a002b316b359e3): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L179)
- [`GetItemList`](../../../symbols/de.md#sym-ded3c68851cbd6eae29d3ef0e888d7e10830643e): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L197)
- [`GetLocalPos`](../../../symbols/61.md#sym-61186715fab1ff55f073dfc28e3497341bfea5e3): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L140)
- [`GetPercent`](../../../symbols/bd.md#sym-bd02e3c3748aa74ff83fa3a6153d0fbec00dd975): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L95)
- [`GetString`](../../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L54), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L153)
- [`GetThumbFrame`](../../../symbols/9d.md#sym-9dbd8943eb0f03aa43ee7c8b8ea2d1e70e4f5295): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L70), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L85)
- [`GetTotal`](../../../symbols/2c.md#sym-2c4fcddd250bb47707f6af15219bc6779d4a8389): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L86)
- [`GetViewPerPage`](../../../symbols/b9.md#sym-b9c5161fa50a27b5f7335c630255572ed7a9deed): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L90)
- [`LoadItem`](../../../symbols/b1.md#sym-b1bb2cdc4c7b3df7e17d2efce1960d0b3eb26df2): [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L219)
- [`RegisterControl`](../../../symbols/45.md#sym-45b24828088a9cc079ecbea2b49f43733b7fe808): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L33), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L71), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L155)
- [`ResetAllItemSlotRender`](../../../symbols/f5.md#sym-f5b4cd9de6fde568ab2781bdedda5e6366d97145): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L104)
- [`ResetItemImage`](../../../symbols/94.md#sym-943a4971444a7fedeb861a1741c2ef350531f88e): [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L242)
- [`SetGlobalPos`](../../../symbols/e5.md#sym-e5de93b0d2cdba0758ec400b5c032b3562c1c421): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L143)
- [`SetItemImage`](../../../symbols/75.md#sym-75fdade6550e3412ae66658d79d42eeef2917c00): [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L190)
- [`SetItemIndex`](../../../symbols/24.md#sym-24dc1c7b9c011adcdcf1658ceb88c1eb2cb2c7c4): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L80), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L181)
- [`SetItemSlotRender`](../../../symbols/bc.md#sym-bc175e04984a704909941f01a4f5e68fe2fce903): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L75), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L105)
- [`SetLocalPos`](../../../symbols/37.md#sym-37d2549b9a5b23757e6ba1d9996c98a114940b92): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L142)
- [`SetState`](../../../symbols/2e.md#sym-2ebcab5fdb718e6dafa47a3477b3eaa6f3fe0daa): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L70)
- [`SetVisibleSingle`](../../../symbols/6a.md#sym-6a89a4a926458422592c69b35cb4b8c61b29a61a): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L120), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L145)
- [`UnLoadItem`](../../../symbols/35.md#sym-3555ee3dd278b1c2990d98f02c5ab455b130361c): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L230)
- [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L81)
- [`begin`](../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L205)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L206)
- [`floor`](../../../symbols/36.md#sym-3684c9d3c05e7bee19e2728c6a5b2bbccf0cd9c7): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L97)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L21), [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L22)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L199)

## Lexical fallback (review macro or parser coverage)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L18) `m_nCurPos ( -1 )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L29) `CUIControl* CMarketPage::CreateControl ( const char* szControl )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L150) `CItemSlot* CMarketPage::CreateItemSlot ( CString strKeyword, UIGUID ControlID )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp#L165) `void CMarketPage::GetItemIndex ( int* pnPosX, int* pnPosY )`
