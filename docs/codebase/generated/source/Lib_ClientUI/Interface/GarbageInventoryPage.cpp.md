# RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp

Source: [RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp)

- Encoding: `cp949`; lines: 323
- Parsed function definitions: 21; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L2) `GarbageInventoryPage.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L3) `ItemSlotEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/ItemSlotEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemSlotEx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L5) `BasicScrollBarEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicScrollBarEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollBarEx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L6) `./BasicScrollThumbFrame.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrame.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrame.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L7) `GLGaeaClient.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLGaeaClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.h)

## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L10-L11) **preproc_def** `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L14) **declaration** `const INT CGarbageInventoryPage::nSTARTLINE = 0;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L15) **declaration** `const INT CGarbageInventoryPage::nOUTOFRANGE = -1;`

## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L9) `#ifdef _DEBUG`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L10) `#define new DEBUG_NEW`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L11) `#endif`

## Function list
- [L17–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L17-L27) `CGarbageInventoryPage::CGarbageInventoryPage() : m_pScrollBar( NULL ) , m_nONE_VIEW_SLOT( nONE_VIEW_SLOT_DEFAULT ) , m_nCurPos ( -1 )` → [`CGarbageInventoryPage`](../../../symbols/82.md#sym-825f679c81573262d2d6e14c2da5d46e8178df6d)
- [L29–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L29-L31) `CGarbageInventoryPage::~CGarbageInventoryPage()` → [`~CGarbageInventoryPage`](../../../symbols/b6.md#sym-b6ec5e0098db4ee7e6a078b958a170045ecb3e6e)
- [L33–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L33-L64) `VOID CGarbageInventoryPage::CreateSubControl()` → [`CreateSubControl`](../../../symbols/47.md#sym-47e09c42ed3fd37f8c3b0688301a5947c34d8786)
- [L66–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L66-L74) `CItemSlotEx* CGarbageInventoryPage::CreateItemSlot( CString strKeyword, UIGUID ControlID )` → [`CreateItemSlot`](../../../symbols/c8.md#sym-c8e2aff49aecedab021a78201818bf3df9df3538)
- [L76–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L76-L82) `CUIControl* CGarbageInventoryPage::CreateControl( const TCHAR* szControl )` → [`CreateControl`](../../../symbols/61.md#sym-6191166fc370a8911e1cfc03b103687243aa4e25)
- [L84–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L84-L118) `VOID CGarbageInventoryPage::Update( INT x, INT y, BYTE LB, BYTE MB, BYTE RB, INT nScroll, FLOAT fElapsedTime, BOOL bFirstControl )` → [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)
- [L120–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L120-L136) `VOID CGarbageInventoryPage::TranslateUIMessage( UIGUID ControlID, DWORD dwMsg )` → [`TranslateUIMessage`](../../../symbols/22.md#sym-2278064f72fe141298bd46e24104ff55f181c2b4)
- [L138–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L138-L149) `VOID CGarbageInventoryPage::ResetAllItemSlotRender( INT nTotal )` → [`ResetAllItemSlotRender`](../../../symbols/f5.md#sym-f5b4cd9de6fde568ab2781bdedda5e6366d97145)
- [L151–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L151-L175) `VOID CGarbageInventoryPage::SetItemSlotRender( INT nStartIndex, INT nTotal )` → [`SetItemSlotRender`](../../../symbols/bc.md#sym-bc175e04984a704909941f01a4f5e68fe2fce903)
- [L177–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L177-L181) `VOID CGarbageInventoryPage::SetItemIndex( INT nPosX, INT nPosY )` → [`SetItemIndex`](../../../symbols/24.md#sym-24dc1c7b9c011adcdcf1658ceb88c1eb2cb2c7c4)
- [L183–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L183-L187) `VOID CGarbageInventoryPage::GetItemIndex( INT* pnPosX, INT* pnPosY )` → [`GetItemIndex`](../../../symbols/28.md#sym-281fc975eab3831d19922fb327a002b316b359e3)
- [L189–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L189-L233) `VOID CGarbageInventoryPage::LoadItemPage( GLInventory &ItemData )` → [`LoadItemPage`](../../../symbols/9d.md#sym-9d4999f463db4c71c50da42fb7e3fd6092421388)
- [L235–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L235-L240) `VOID CGarbageInventoryPage::LoadItem( SINVENITEM& ref_InvenItem )` → [`LoadItem`](../../../symbols/b1.md#sym-b1bb2cdc4c7b3df7e17d2efce1960d0b3eb26df2)
- [L242–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L242-L247) `VOID CGarbageInventoryPage::UnLoadItemPage()` → [`UnLoadItemPage`](../../../symbols/a8.md#sym-a88211fb2453521518945d018176e2ff9a1f8e8f)
- [L249–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L249-L252) `VOID CGarbageInventoryPage::UnLoadItem( INT nPosX, INT nPosY )` → [`UnLoadItem`](../../../symbols/35.md#sym-3555ee3dd278b1c2990d98f02c5ab455b130361c)
- [L254–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L254-L259) `VOID CGarbageInventoryPage::ResetAllFlipItem()` → [`ResetAllFlipItem`](../../../symbols/af.md#sym-af8f617fdbb5d3791eb024e976213a1067fbb549)
- [L261–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L261-L279) `VOID CGarbageInventoryPage::UpdateFlipItem( GLInventory& ref_Inventory )` → [`UpdateFlipItem`](../../../symbols/78.md#sym-788066d302363ae95be412374623c9c5b65c2825)
- [L281–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L281-L290) `VOID CGarbageInventoryPage::UpdateFlipItem( SINVEN_POS& ref_GarbageItem )` → [`UpdateFlipItem`](../../../symbols/78.md#sym-788066d302363ae95be412374623c9c5b65c2825)
- [L292–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L292-L311) `VOID CGarbageInventoryPage::UpdateBLOCK()` → [`UpdateBLOCK`](../../../symbols/c0.md#sym-c0d3c454f1566b6d52abd0e9d560c088f6477052)
- [L313–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L313-L316) `SINVENITEM& CGarbageInventoryPage::GetItem( INT nPosX, INT nPosY )` → [`GetItem`](../../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99)
- [L318–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L318-L323) `VOID CGarbageInventoryPage::SetOneViewSlot( const INT& nMAX_ONE_VIEW )` → [`SetOneViewSlot`](../../../symbols/fa.md#sym-fa0b8887afc41985c609ee0e11b50f9f1d75956e)

### CGarbageInventoryPage::CGarbageInventoryPage — [L17–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L17-L27)

`CGarbageInventoryPage::CGarbageInventoryPage() : m_pScrollBar( NULL ) , m_nONE_VIEW_SLOT( nONE_VIEW_SLOT_DEFAULT ) , m_nCurPos ( -1 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L22) **binary_expression** `i<EM_INVENSIZE_Y`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L22) **for_statement** `for( INT i=0; i<EM_INVENSIZE_Y; ++i )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L22) **init_declarator** `i=0`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L22) **update_expression** `++i`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L23) **assignment_expression** `m_pItemSlotArray[i] = NULL`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L25) **binary_expression** `i<nMAX_ONE_VIEW_SLOT`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L25) **for_statement** `for( INT i=0; i<nMAX_ONE_VIEW_SLOT; ++i )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L25) **init_declarator** `i=0`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L25) **update_expression** `++i`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L26) **assignment_expression** `m_pItemSlotArrayDummy[i] = NULL`

### CGarbageInventoryPage::~CGarbageInventoryPage — [L29–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L29-L31)

`CGarbageInventoryPage::~CGarbageInventoryPage()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CGarbageInventoryPage::CreateSubControl — [L33–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L33-L64)

`VOID CGarbageInventoryPage::CreateSubControl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L35-L47) **init_declarator** `strSlotKeyword[ nMAX_ONE_VIEW_SLOT ] = { "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>" }`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L49) **binary_expression** `i<nMAX_ONE_VIEW_SLOT`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L49) **for_statement** `for( INT i=0; i<nMAX_ONE_VIEW_SLOT; ++i )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L49) **init_declarator** `i=0`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L49) **update_expression** `++i`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L50) **assignment_expression** `m_pItemSlotArrayDummy[i] = CreateControl( strSlotKeyword[i].GetString() )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L50) **call_expression** `CreateControl( strSlotKeyword[i].GetString() )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L50) **call_expression** `strSlotKeyword[i].GetString()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L52) **binary_expression** `i<EM_INVENSIZE_Y`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L52) **for_statement** `for( INT i=0; i<EM_INVENSIZE_Y; ++i )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L52) **init_declarator** `i=0`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L52) **update_expression** `++i`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L53) **assignment_expression** `m_pItemSlotArray[i] = CreateItemSlot( strSlotKeyword[0], ITEM_SLOT0 + i )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L53) **binary_expression** `ITEM_SLOT0 + i`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L53) **call_expression** `CreateItemSlot( strSlotKeyword[0], ITEM_SLOT0 + i )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L56) **assignment_expression** `m_pScrollBar = new CBasicScrollBarEx`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L56) **new_expression** `new CBasicScrollBarEx`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L57) **binary_expression** `UI_FLAG_RIGHT \| UI_FLAG_YSIZE`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L57) **call_expression** `m_pScrollBar->CreateSub( this, "<string>", UI_FLAG_RIGHT \| UI_FLAG_YSIZE )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L58) **call_expression** `m_pScrollBar->CreateBaseScrollBar( "<string>" )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L59) **call_expression** `m_pScrollBar->GetThumbFrame()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L59) **call_expression** `m_pScrollBar->GetThumbFrame()->SetState( EM_INVENSIZE_Y, m_nONE_VIEW_SLOT )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L60) **call_expression** `RegisterControl( m_pScrollBar )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L63) **call_expression** `SetItemSlotRender( nSTARTLINE, m_nONE_VIEW_SLOT )`

### CGarbageInventoryPage::CreateItemSlot — [L66–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L66-L74)

`CItemSlotEx* CGarbageInventoryPage::CreateItemSlot( CString strKeyword, UIGUID ControlID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L68) **init_declarator** `* pItemSlot = new CItemSlotEx`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L68) **new_expression** `new CItemSlotEx`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L69) **call_expression** `pItemSlot->CreateSub ( this, strKeyword.GetString(), UI_FLAG_DEFAULT, ControlID )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L69) **call_expression** `strKeyword.GetString()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L70) **call_expression** `pItemSlot->CreateSubTradeInventory( EM_INVENSIZE_X )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L71) **call_expression** `RegisterControl( pItemSlot )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L73) **return_statement** `return pItemSlot;`

### CGarbageInventoryPage::CreateControl — [L76–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L76-L82)

`CUIControl* CGarbageInventoryPage::CreateControl( const TCHAR* szControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L78) **init_declarator** `* pControl = new CUIControl`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L78) **new_expression** `new CUIControl`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L79) **call_expression** `pControl->CreateSub( this, szControl )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L80) **call_expression** `RegisterControl( pControl )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L81) **return_statement** `return pControl;`

### CGarbageInventoryPage::Update — [L84–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L84-L118)

`VOID CGarbageInventoryPage::Update( INT x, INT y, BYTE LB, BYTE MB, BYTE RB, INT nScroll, FLOAT fElapsedTime, BOOL bFirstControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L86) **call_expression** `SetItemIndex( nOUTOFRANGE, nOUTOFRANGE )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L88) **call_expression** `CUIGroup::Update( x, y, LB, MB, RB, nScroll, fElapsedTime, bFirstControl )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L90) **call_expression** `UpdateBLOCK()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L92) **if_statement** `if( m_pScrollBar )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L94) **call_expression** `m_pScrollBar->GetThumbFrame()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L94) **init_declarator** `* pThumbFrame = m_pScrollBar->GetThumbFrame()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L95) **call_expression** `pThumbFrame->GetTotal()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L95) **init_declarator** `nTotal = pThumbFrame->GetTotal()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L97) **binary_expression** `nTotal < m_nONE_VIEW_SLOT`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L97) **if_statement** `if( nTotal < m_nONE_VIEW_SLOT )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L98) **return_statement** `return;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L100) **call_expression** `pThumbFrame->GetViewPerPage()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L100) **init_declarator** `nViewPerPage = pThumbFrame->GetViewPerPage()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L101) **binary_expression** `nViewPerPage <= nTotal`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L101) **if_statement** `if( nViewPerPage <= nTotal )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L103) **init_declarator** `nCurPos = nSTARTLINE`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L104) **binary_expression** `nTotal - nViewPerPage`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L104) **init_declarator** `nMovableLine = nTotal - nViewPerPage`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L105) **call_expression** `pThumbFrame->GetPercent()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L105) **init_declarator** `fPercent = pThumbFrame->GetPercent()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L107) **assignment_expression** `nCurPos = (INT)floor( fPercent * nMovableLine )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L107) **binary_expression** `fPercent * nMovableLine`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L107) **call_expression** `floor( fPercent * nMovableLine )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L107) **cast_expression** `(INT)floor( fPercent * nMovableLine )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L108) **assignment_expression** `nCurPos = nSTARTLINE`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L108) **binary_expression** `nCurPos < nSTARTLINE`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L108) **if_statement** `if( nCurPos < nSTARTLINE )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L110) **binary_expression** `m_nCurPos == nCurPos`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L110) **if_statement** `if ( m_nCurPos == nCurPos )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L110) **return_statement** `return;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L112) **assignment_expression** `m_nCurPos = nCurPos`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L114) **call_expression** `ResetAllItemSlotRender( nTotal )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L115) **binary_expression** `nCurPos + nViewPerPage`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L115) **call_expression** `SetItemSlotRender( nCurPos, nCurPos + nViewPerPage )`

### CGarbageInventoryPage::TranslateUIMessage — [L120–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L120-L136)

`VOID CGarbageInventoryPage::TranslateUIMessage( UIGUID ControlID, DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L122) **binary_expression** `ControlID < ITEM_SLOT_END`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L122) **binary_expression** `ITEM_SLOT0 <= ControlID`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L122) **binary_expression** `ITEM_SLOT0 <= ControlID && ControlID < ITEM_SLOT_END`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L122) **if_statement** `if( ITEM_SLOT0 <= ControlID && ControlID < ITEM_SLOT_END )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L124) **call_expression** `CHECK_MOUSE_IN( dwMsg )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L124) **if_statement** `if( CHECK_MOUSE_IN( dwMsg ) )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L126) **binary_expression** `ControlID - ITEM_SLOT0`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L126) **init_declarator** `nPosY = ControlID - ITEM_SLOT0`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L127) **init_declarator** `* pSlot = m_pItemSlotArray[ nPosY ]`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L128) **call_expression** `pSlot->GetItemIndex()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L128) **init_declarator** `nPosX = pSlot->GetItemIndex()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L130) **binary_expression** `nPosX < 0`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L130) **binary_expression** `nPosY < 0`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L130) **binary_expression** `nPosY < 0 \|\| nPosX < 0`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L130) **if_statement** `if( nPosY < 0 \|\| nPosX < 0 )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L131) **return_statement** `return;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L133) **call_expression** `SetItemIndex( nPosX, nPosY )`

### CGarbageInventoryPage::ResetAllItemSlotRender — [L138–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L138-L149)

`VOID CGarbageInventoryPage::ResetAllItemSlotRender( INT nTotal )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L140) **binary_expression** `nTotal < 0`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L140) **if_statement** `if( nTotal < 0 )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L141) **return_statement** `return;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L143) **binary_expression** `i<nTotal`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L143) **for_statement** `for( INT i=0; i<nTotal; ++i )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L143) **init_declarator** `i=0`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L143) **update_expression** `++i`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L145) **init_declarator** `* pItemSlot = m_pItemSlotArray[i]`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L146) **if_statement** `if( pItemSlot )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L147) **call_expression** `pItemSlot->SetVisibleSingle( FALSE )`

### CGarbageInventoryPage::SetItemSlotRender — [L151–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L151-L175)

`VOID CGarbageInventoryPage::SetItemSlotRender( INT nStartIndex, INT nTotal )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L153) **binary_expression** `nTotal < 0`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L153) **if_statement** `if( nTotal < 0 )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L154) **return_statement** `return;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L156) **call_expression** `GetGlobalPos()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L156) **init_declarator** `& rcParentPos = GetGlobalPos()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L158) **binary_expression** `i<nTotal`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L158) **for_statement** `for( INT i=nStartIndex; i<nTotal; ++i )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L158) **init_declarator** `i=nStartIndex`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L158) **update_expression** `++i`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L160) **init_declarator** `* pItemSlot = m_pItemSlotArray[i]`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L161) **if_statement** `if( pItemSlot )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L163) **binary_expression** `i - nStartIndex`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L163) **init_declarator** `nAbsoluteIndex = i - nStartIndex`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L165) **init_declarator** `* pDummyControl = m_pItemSlotArrayDummy[ nAbsoluteIndex ]`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L166) **call_expression** `pDummyControl->GetGlobalPos()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L166) **init_declarator** `& rcSlotPos = pDummyControl->GetGlobalPos()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L167) **call_expression** `pDummyControl->GetLocalPos()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L167) **init_declarator** `& rcSlotLocalPos = pDummyControl->GetLocalPos()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L169) **call_expression** `pItemSlot->SetLocalPos( rcSlotLocalPos )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L170) **call_expression** `pItemSlot->SetGlobalPos( rcSlotPos )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L172) **call_expression** `pItemSlot->SetVisibleSingle( TRUE )`

### CGarbageInventoryPage::SetItemIndex — [L177–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L177-L181)

`VOID CGarbageInventoryPage::SetItemIndex( INT nPosX, INT nPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L179) **assignment_expression** `m_nPosX = nPosX`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L180) **assignment_expression** `m_nPosY = nPosY`

### CGarbageInventoryPage::GetItemIndex — [L183–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L183-L187)

`VOID CGarbageInventoryPage::GetItemIndex( INT* pnPosX, INT* pnPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L185) **assignment_expression** `*pnPosX = m_nPosX`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L186) **assignment_expression** `*pnPosY = m_nPosY`

### CGarbageInventoryPage::LoadItemPage — [L189–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L189-L233)

`VOID CGarbageInventoryPage::LoadItemPage( GLInventory &ItemData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L191) **call_expression** `ItemData.GetItemList()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L191) **init_declarator** `* pItemList = ItemData.GetItemList()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L193) **binary_expression** `EM_INVENSIZE_X * EM_INVENSIZE_Y`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L193) **binary_expression** `pItemList->size() > ( EM_INVENSIZE_X * EM_INVENSIZE_Y )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L193) **call_expression** `pItemList->size()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L193) **if_statement** `if( pItemList->size() > ( EM_INVENSIZE_X * EM_INVENSIZE_Y ) )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L195) **binary_expression** `0 && "<string>"`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L195) **call_expression** `GASSERT( 0 && "<string>" )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L196) **return_statement** `return;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L201) **call_expression** `pItemList->begin()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L201) **init_declarator** `iter = pItemList->begin()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L202) **call_expression** `pItemList->end()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L202) **init_declarator** `iter_end = pItemList->end()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L204) **binary_expression** `y<EM_INVENSIZE_Y`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L204) **for_statement** `for( WORD y=0; y<EM_INVENSIZE_Y; ++y )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L204) **init_declarator** `y=0`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L204) **update_expression** `++y`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L206) **binary_expression** `x<EM_INVENSIZE_X`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L206) **for_statement** `for( WORD x=0; x<EM_INVENSIZE_X; ++x )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L206) **init_declarator** `x=0`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L206) **update_expression** `++x`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L208) **call_expression** `GetItem( x, y )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L208) **init_declarator** `& ref_InvenItem = GetItem( x, y )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L209) **binary_expression** `ref_InvenItem.sItemCustom.sNativeID != NATIVEID_NULL()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L209) **call_expression** `NATIVEID_NULL()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L209) **if_statement** `if( ref_InvenItem.sItemCustom.sNativeID != NATIVEID_NULL() )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L212) **call_expression** `pItemList->find( foundkey )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L212) **init_declarator** `found = pItemList->find( foundkey )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L213) **binary_expression** `found == iter_end`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L213) **if_statement** `if( found == iter_end )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L214) **call_expression** `UnLoadItem( x, y )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L222) **call_expression** `pItemList->begin()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L222) **init_declarator** `iter = pItemList->begin()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L223) **call_expression** `pItemList->end()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L223) **init_declarator** `iter_end = pItemList->end()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L225) **binary_expression** `iter != iter_end`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L225) **for_statement** `for( ; iter != iter_end; ++iter )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L225) **update_expression** `++iter`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L227) **init_declarator** `* pInvenItem = (*iter).second`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L228) **call_expression** `GetItem( pInvenItem->wPosX, pInvenItem->wPosY )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L228) **init_declarator** `& ref_InvenItemOld = GetItem( pInvenItem->wPosX, pInvenItem->wPosY )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L229) **binary_expression** `*pInvenItem != ref_InvenItemOld`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L229) **if_statement** `if( *pInvenItem != ref_InvenItemOld )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L230) **call_expression** `LoadItem( *pInvenItem )`

### CGarbageInventoryPage::LoadItem — [L235–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L235-L240)

`VOID CGarbageInventoryPage::LoadItem( SINVENITEM& ref_InvenItem )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L237) **init_declarator** `nPosX = ref_InvenItem.wPosX`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L238) **init_declarator** `nPosY = ref_InvenItem.wPosY`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L239) **call_expression** `m_pItemSlotArray[ nPosY ]->SetItemImage( nPosX, ref_InvenItem )`

### CGarbageInventoryPage::UnLoadItemPage — [L242–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L242-L247)

`VOID CGarbageInventoryPage::UnLoadItemPage()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L244) **binary_expression** `y<EM_INVENSIZE_Y`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L244) **for_statement** `for( INT y=0; y<EM_INVENSIZE_Y; ++y )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L244) **init_declarator** `y=0`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L244) **update_expression** `++y`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L245) **binary_expression** `x<EM_INVENSIZE_X`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L245) **for_statement** `for( INT x=0; x<EM_INVENSIZE_X; ++x )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L245) **init_declarator** `x=0`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L245) **update_expression** `++x`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L246) **call_expression** `UnLoadItem( x, y )`

### CGarbageInventoryPage::UnLoadItem — [L249–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L249-L252)

`VOID CGarbageInventoryPage::UnLoadItem( INT nPosX, INT nPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L251) **call_expression** `m_pItemSlotArray[ nPosY ]->ResetItemImage( nPosX )`

### CGarbageInventoryPage::ResetAllFlipItem — [L254–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L254-L259)

`VOID CGarbageInventoryPage::ResetAllFlipItem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L256) **binary_expression** `y<EM_INVENSIZE_Y`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L256) **for_statement** `for( WORD y=0; y<EM_INVENSIZE_Y; ++y )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L256) **init_declarator** `y=0`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L256) **update_expression** `++y`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L257) **binary_expression** `x<EM_INVENSIZE_X`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L257) **for_statement** `for( WORD x=0; x<EM_INVENSIZE_X; ++x )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L257) **init_declarator** `x=0`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L257) **update_expression** `++x`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L258) **call_expression** `m_pItemSlotArray[y]->SetFlipItem( x, FALSE )`

### CGarbageInventoryPage::UpdateFlipItem — [L261–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L261-L279)

`VOID CGarbageInventoryPage::UpdateFlipItem( GLInventory& ref_Inventory )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L263) **call_expression** `ResetAllFlipItem()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L265) **call_expression** `ref_Inventory.GetItemList()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L265) **call_expression** `ref_Inventory.GetItemList()->begin()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L265) **init_declarator** `iter = ref_Inventory.GetItemList()->begin()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L266) **call_expression** `ref_Inventory.GetItemList()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L266) **call_expression** `ref_Inventory.GetItemList()->end()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L266) **init_declarator** `iter_end = ref_Inventory.GetItemList()->end()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L268) **binary_expression** `iter != iter_end`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L268) **for_statement** `for( ; iter != iter_end; ++iter )`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L268) **update_expression** `++iter`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L270) **init_declarator** `* pInvenItem = (*iter).second`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L271) **if_statement** `if( pInvenItem )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L273) **init_declarator** `nPosX = pInvenItem->wBackX`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L274) **init_declarator** `nPosY = pInvenItem->wBackY`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L275) **call_expression** `m_pItemSlotArray[ nPosY ]->SetFlipItem( nPosX, TRUE )`

### CGarbageInventoryPage::UpdateFlipItem — [L281–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L281-L290)

`VOID CGarbageInventoryPage::UpdateFlipItem( SINVEN_POS& ref_GarbageItem )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L283) **call_expression** `ResetAllFlipItem()`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L285) **binary_expression** `ref_GarbageItem.wPosY < EM_INVENSIZE_Y`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L285) **binary_expression** `ref_GarbageItem.wPosY >= 0`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L285) **binary_expression** `ref_GarbageItem.wPosY >= 0 && ref_GarbageItem.wPosY < EM_INVENSIZE_Y`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L285) **if_statement** `if( ref_GarbageItem.wPosY >= 0 && ref_GarbageItem.wPosY < EM_INVENSIZE_Y )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L287) **binary_expression** `ref_GarbageItem.wPosX < EM_INVENSIZE_X`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L287) **binary_expression** `ref_GarbageItem.wPosX >= 0`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L287) **binary_expression** `ref_GarbageItem.wPosX >= 0 && ref_GarbageItem.wPosX < EM_INVENSIZE_X`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L287) **if_statement** `if( ref_GarbageItem.wPosX >= 0 && ref_GarbageItem.wPosX < EM_INVENSIZE_X )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L288) **call_expression** `m_pItemSlotArray[ ref_GarbageItem.wPosY ]->SetFlipItem( ref_GarbageItem.wPosX, TRUE )`

### CGarbageInventoryPage::UpdateBLOCK — [L292–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L292-L311)

`VOID CGarbageInventoryPage::UpdateBLOCK()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L294) **call_expression** `GLGaeaClient::GetInstance()`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L294) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L294) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->GetOnINVENLINE()`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L294) **init_declarator** `& wAddINVENLINE = GLGaeaClient::GetInstance().GetCharacter()->GetOnINVENLINE()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L295) **binary_expression** `EM_INVEN_DEF_SIZE_Y + wAddINVENLINE`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L295) **init_declarator** `nUSABLE_INVENLINE = EM_INVEN_DEF_SIZE_Y + wAddINVENLINE`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L297) **binary_expression** `EM_INVENSIZE_Y < nUSABLE_INVENLINE`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L297) **if_statement** `if( EM_INVENSIZE_Y < nUSABLE_INVENLINE )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L299) **binary_expression** `0 && "<string>"`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L299) **call_expression** `GASSERT( 0 && "<string>" )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L301) **assignment_expression** `nUSABLE_INVENLINE = EM_INVENSIZE_Y`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L305) **binary_expression** `i<nUSABLE_INVENLINE`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L305) **for_statement** `for( INT i=0; i<nUSABLE_INVENLINE; ++i )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L305) **init_declarator** `i=0`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L305) **update_expression** `++i`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L306) **call_expression** `m_pItemSlotArray[i]->ResetBLOCK()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L309) **binary_expression** `i<EM_INVENSIZE_Y`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L309) **for_statement** `for( INT i=nUSABLE_INVENLINE; i<EM_INVENSIZE_Y; ++i )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L309) **init_declarator** `i=nUSABLE_INVENLINE`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L309) **update_expression** `++i`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L310) **call_expression** `m_pItemSlotArray[i]->SetBLOCK()`

### CGarbageInventoryPage::GetItem — [L313–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L313-L316)

`SINVENITEM& CGarbageInventoryPage::GetItem( INT nPosX, INT nPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L315) **call_expression** `m_pItemSlotArray[ nPosY ]->GetItemImage( nPosX )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L315) **return_statement** `return m_pItemSlotArray[ nPosY ]->GetItemImage( nPosX );`

### CGarbageInventoryPage::SetOneViewSlot — [L318–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L318-L323)

`VOID CGarbageInventoryPage::SetOneViewSlot( const INT& nMAX_ONE_VIEW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L320) **assignment_expression** `m_nONE_VIEW_SLOT = nMAX_ONE_VIEW`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L321) **assignment_expression** `m_nCurPos = -1`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L322) **call_expression** `m_pScrollBar->GetThumbFrame()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L322) **call_expression** `m_pScrollBar->GetThumbFrame()->SetState( EM_INVENSIZE_Y, nMAX_ONE_VIEW )`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L14) **init_declarator** `CGarbageInventoryPage::nSTARTLINE = 0`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L15) **init_declarator** `CGarbageInventoryPage::nOUTOFRANGE = -1`

## Call-name cross-reference candidates
- [`CHECK_MOUSE_IN`](../../../symbols/98.md#sym-982dac5f4ade0db0f5b81298dfcf647eee5e560c): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L124)
- [`CreateBaseScrollBar`](../../../symbols/7f.md#sym-7fbabda95a310d30b446ca5d75785f86777b111a): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L58)
- [`CreateControl`](../../../symbols/61.md#sym-6191166fc370a8911e1cfc03b103687243aa4e25): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L50)
- [`CreateItemSlot`](../../../symbols/c8.md#sym-c8e2aff49aecedab021a78201818bf3df9df3538): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L53)
- [`CreateSub`](../../../symbols/ec.md#sym-ec24376aa744dd757e9f9538b3e46a832e890e2b): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L57), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L69), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L79)
- [`CreateSubTradeInventory`](../../../symbols/81.md#sym-81257e99b09d455ac18c3119f4210d0740560ab3): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L70)
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L195), [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L299)
- [`GetCharacter`](../../../symbols/fe.md#sym-fec671e53bdf72f918627fdbd342087f2dedea73): [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L294)
- [`GetGlobalPos`](../../../symbols/e6.md#sym-e69849f3bb7486854069bac6d85de2066fef2209): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L156), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L166)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L294)
- [`GetItem`](../../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L208), [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L228)
- [`GetItemImage`](../../../symbols/d5.md#sym-d52a8a3af6ecc1abff473071fc4e355a5a70f4cb): [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L315)
- [`GetItemIndex`](../../../symbols/28.md#sym-281fc975eab3831d19922fb327a002b316b359e3): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L128)
- [`GetItemList`](../../../symbols/de.md#sym-ded3c68851cbd6eae29d3ef0e888d7e10830643e): [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L191), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L265), [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L266)
- [`GetLocalPos`](../../../symbols/61.md#sym-61186715fab1ff55f073dfc28e3497341bfea5e3): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L167)
- [`GetOnINVENLINE`](../../../symbols/46.md#sym-46914f6a14df3613daaf138024eaa01a1284a6ce): [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L294)
- [`GetPercent`](../../../symbols/bd.md#sym-bd02e3c3748aa74ff83fa3a6153d0fbec00dd975): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L105)
- [`GetString`](../../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L50), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L69)
- [`GetThumbFrame`](../../../symbols/9d.md#sym-9dbd8943eb0f03aa43ee7c8b8ea2d1e70e4f5295): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L59), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L94), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L322)
- [`GetTotal`](../../../symbols/2c.md#sym-2c4fcddd250bb47707f6af15219bc6779d4a8389): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L95)
- [`GetViewPerPage`](../../../symbols/b9.md#sym-b9c5161fa50a27b5f7335c630255572ed7a9deed): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L100)
- [`LoadItem`](../../../symbols/b1.md#sym-b1bb2cdc4c7b3df7e17d2efce1960d0b3eb26df2): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L230)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L209)
- [`RegisterControl`](../../../symbols/45.md#sym-45b24828088a9cc079ecbea2b49f43733b7fe808): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L60), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L71), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L80)
- [`ResetAllFlipItem`](../../../symbols/af.md#sym-af8f617fdbb5d3791eb024e976213a1067fbb549): [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L263), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L283)
- [`ResetAllItemSlotRender`](../../../symbols/f5.md#sym-f5b4cd9de6fde568ab2781bdedda5e6366d97145): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L114)
- [`ResetBLOCK`](../../../symbols/cd.md#sym-cd51e621b17549cc0add0b0c2a9511a10ad3d9a6): [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L306)
- [`ResetItemImage`](../../../symbols/94.md#sym-943a4971444a7fedeb861a1741c2ef350531f88e): [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L251)
- [`SetBLOCK`](../../../symbols/86.md#sym-86a2b75e8b2927ae445ff6ddd083c623a2033dd2): [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L310)
- [`SetFlipItem`](../../../symbols/c3.md#sym-c3fa6a33bf96ddb7bef0458699e726054badddd2): [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L258), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L275), [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L288)
- [`SetGlobalPos`](../../../symbols/e5.md#sym-e5de93b0d2cdba0758ec400b5c032b3562c1c421): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L170)
- [`SetItemImage`](../../../symbols/75.md#sym-75fdade6550e3412ae66658d79d42eeef2917c00): [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L239)
- [`SetItemIndex`](../../../symbols/24.md#sym-24dc1c7b9c011adcdcf1658ceb88c1eb2cb2c7c4): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L86), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L133)
- [`SetItemSlotRender`](../../../symbols/bc.md#sym-bc175e04984a704909941f01a4f5e68fe2fce903): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L63), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L115)
- [`SetLocalPos`](../../../symbols/37.md#sym-37d2549b9a5b23757e6ba1d9996c98a114940b92): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L169)
- [`SetState`](../../../symbols/2e.md#sym-2ebcab5fdb718e6dafa47a3477b3eaa6f3fe0daa): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L59), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L322)
- [`SetVisibleSingle`](../../../symbols/6a.md#sym-6a89a4a926458422592c69b35cb4b8c61b29a61a): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L147), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L172)
- [`UnLoadItem`](../../../symbols/35.md#sym-3555ee3dd278b1c2990d98f02c5ab455b130361c): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L214), [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L246)
- [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L88)
- [`UpdateBLOCK`](../../../symbols/c0.md#sym-c0d3c454f1566b6d52abd0e9d560c088f6477052): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L90)
- [`begin`](../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L201), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L222), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L265)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L202), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L223), [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L266)
- [`find`](../../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11): [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L212)
- [`floor`](../../../symbols/36.md#sym-3684c9d3c05e7bee19e2728c6a5b2bbccf0cd9c7): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L107)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L193)

## Lexical fallback (review macro or parser coverage)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L20) `, m_nCurPos ( -1 )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L66) `CItemSlotEx* CGarbageInventoryPage::CreateItemSlot( CString strKeyword, UIGUID ControlID )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L76) `CUIControl* CGarbageInventoryPage::CreateControl( const TCHAR* szControl )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp#L183) `VOID CGarbageInventoryPage::GetItemIndex( INT* pnPosX, INT* pnPosY )`
