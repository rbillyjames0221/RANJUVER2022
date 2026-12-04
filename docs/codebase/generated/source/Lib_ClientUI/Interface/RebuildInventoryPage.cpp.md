# RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp

Source: [RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp)

- Encoding: `cp949`; lines: 324
- Parsed function definitions: 21; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L2) `RebuildInventoryPage.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L3) `ItemSlotEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/ItemSlotEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemSlotEx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L5) `BasicScrollBarEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicScrollBarEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollBarEx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L6) `./BasicScrollThumbFrame.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrame.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrame.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L7) `GLGaeaClient.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLGaeaClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.h)

## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L10-L11) **preproc_def** `#define new DEBUG_NEW`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L16) **declaration** `const INT CRebuildInventoryPage::nSTARTLINE = 0;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L17) **declaration** `const INT CRebuildInventoryPage::nOUTOFRANGE = -1;`

## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L9) `#ifdef _DEBUG`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L10) `#define new DEBUG_NEW`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L11) `#endif`

## Function list
- [L19–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L19-L29) `CRebuildInventoryPage::CRebuildInventoryPage() : m_pScrollBar( NULL ) , m_nONE_VIEW_SLOT( nONE_VIEW_SLOT_DEFAULT ) , m_nCurPos ( -1 )` → [`CRebuildInventoryPage`](../../../symbols/8d.md#sym-8d977957d28fc2869f2ca9bc0ecb0ef2ed398df9)
- [L31–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L31-L33) `CRebuildInventoryPage::~CRebuildInventoryPage()` → [`~CRebuildInventoryPage`](../../../symbols/e2.md#sym-e2e92d2e0f30dd82748b745a0168310e55933dda)
- [L35–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L35-L66) `VOID CRebuildInventoryPage::CreateSubControl()` → [`CreateSubControl`](../../../symbols/47.md#sym-47e09c42ed3fd37f8c3b0688301a5947c34d8786)
- [L68–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L68-L76) `CItemSlotEx* CRebuildInventoryPage::CreateItemSlot( CString strKeyword, UIGUID ControlID )` → [`CreateItemSlot`](../../../symbols/c8.md#sym-c8e2aff49aecedab021a78201818bf3df9df3538)
- [L78–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L78-L84) `CUIControl* CRebuildInventoryPage::CreateControl( const TCHAR* szControl )` → [`CreateControl`](../../../symbols/61.md#sym-6191166fc370a8911e1cfc03b103687243aa4e25)
- [L86–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L86-L120) `VOID CRebuildInventoryPage::Update( INT x, INT y, BYTE LB, BYTE MB, BYTE RB, INT nScroll, FLOAT fElapsedTime, BOOL bFirstControl )` → [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)
- [L122–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L122-L138) `VOID CRebuildInventoryPage::TranslateUIMessage( UIGUID ControlID, DWORD dwMsg )` → [`TranslateUIMessage`](../../../symbols/22.md#sym-2278064f72fe141298bd46e24104ff55f181c2b4)
- [L140–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L140-L151) `VOID CRebuildInventoryPage::ResetAllItemSlotRender( INT nTotal )` → [`ResetAllItemSlotRender`](../../../symbols/f5.md#sym-f5b4cd9de6fde568ab2781bdedda5e6366d97145)
- [L153–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L153-L177) `VOID CRebuildInventoryPage::SetItemSlotRender( INT nStartIndex, INT nTotal )` → [`SetItemSlotRender`](../../../symbols/bc.md#sym-bc175e04984a704909941f01a4f5e68fe2fce903)
- [L179–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L179-L183) `VOID CRebuildInventoryPage::SetItemIndex( INT nPosX, INT nPosY )` → [`SetItemIndex`](../../../symbols/24.md#sym-24dc1c7b9c011adcdcf1658ceb88c1eb2cb2c7c4)
- [L185–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L185-L189) `VOID CRebuildInventoryPage::GetItemIndex( INT* pnPosX, INT* pnPosY )` → [`GetItemIndex`](../../../symbols/28.md#sym-281fc975eab3831d19922fb327a002b316b359e3)
- [L191–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L191-L235) `VOID CRebuildInventoryPage::LoadItemPage( GLInventory &ItemData )` → [`LoadItemPage`](../../../symbols/9d.md#sym-9d4999f463db4c71c50da42fb7e3fd6092421388)
- [L237–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L237-L242) `VOID CRebuildInventoryPage::LoadItem( SINVENITEM& ref_InvenItem )` → [`LoadItem`](../../../symbols/b1.md#sym-b1bb2cdc4c7b3df7e17d2efce1960d0b3eb26df2)
- [L244–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L244-L249) `VOID CRebuildInventoryPage::UnLoadItemPage()` → [`UnLoadItemPage`](../../../symbols/a8.md#sym-a88211fb2453521518945d018176e2ff9a1f8e8f)
- [L251–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L251-L254) `VOID CRebuildInventoryPage::UnLoadItem( INT nPosX, INT nPosY )` → [`UnLoadItem`](../../../symbols/35.md#sym-3555ee3dd278b1c2990d98f02c5ab455b130361c)
- [L256–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L256-L261) `VOID CRebuildInventoryPage::ResetAllFlipItem()` → [`ResetAllFlipItem`](../../../symbols/af.md#sym-af8f617fdbb5d3791eb024e976213a1067fbb549)
- [L263–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L263-L280) `VOID CRebuildInventoryPage::UpdateFlipItem( GLInventory& ref_Inventory )` → [`UpdateFlipItem`](../../../symbols/78.md#sym-788066d302363ae95be412374623c9c5b65c2825)
- [L282–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L282-L291) `VOID CRebuildInventoryPage::UpdateFlipItem( SINVEN_POS& ref_RebuildItem )` → [`UpdateFlipItem`](../../../symbols/78.md#sym-788066d302363ae95be412374623c9c5b65c2825)
- [L293–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L293-L312) `VOID CRebuildInventoryPage::UpdateBLOCK()` → [`UpdateBLOCK`](../../../symbols/c0.md#sym-c0d3c454f1566b6d52abd0e9d560c088f6477052)
- [L314–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L314-L317) `SINVENITEM& CRebuildInventoryPage::GetItem( INT nPosX, INT nPosY )` → [`GetItem`](../../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99)
- [L319–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L319-L324) `VOID CRebuildInventoryPage::SetOneViewSlot( const INT& nMAX_ONE_VIEW )` → [`SetOneViewSlot`](../../../symbols/fa.md#sym-fa0b8887afc41985c609ee0e11b50f9f1d75956e)

### CRebuildInventoryPage::CRebuildInventoryPage — [L19–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L19-L29)

`CRebuildInventoryPage::CRebuildInventoryPage() : m_pScrollBar( NULL ) , m_nONE_VIEW_SLOT( nONE_VIEW_SLOT_DEFAULT ) , m_nCurPos ( -1 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L24) **binary_expression** `i<EM_INVENSIZE_Y`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L24) **for_statement** `for( INT i=0; i<EM_INVENSIZE_Y; ++i )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L24) **init_declarator** `i=0`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L24) **update_expression** `++i`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L25) **assignment_expression** `m_pItemSlotArray[i] = NULL`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L27) **binary_expression** `i<nMAX_ONE_VIEW_SLOT`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L27) **for_statement** `for( INT i=0; i<nMAX_ONE_VIEW_SLOT; ++i )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L27) **init_declarator** `i=0`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L27) **update_expression** `++i`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L28) **assignment_expression** `m_pItemSlotArrayDummy[i] = NULL`

### CRebuildInventoryPage::~CRebuildInventoryPage — [L31–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L31-L33)

`CRebuildInventoryPage::~CRebuildInventoryPage()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CRebuildInventoryPage::CreateSubControl — [L35–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L35-L66)

`VOID CRebuildInventoryPage::CreateSubControl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L37-L49) **init_declarator** `strSlotKeyword[ nMAX_ONE_VIEW_SLOT ] = { "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>" }`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L51) **binary_expression** `i<nMAX_ONE_VIEW_SLOT`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L51) **for_statement** `for( INT i=0; i<nMAX_ONE_VIEW_SLOT; ++i )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L51) **init_declarator** `i=0`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L51) **update_expression** `++i`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L52) **assignment_expression** `m_pItemSlotArrayDummy[i] = CreateControl( strSlotKeyword[i].GetString() )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L52) **call_expression** `CreateControl( strSlotKeyword[i].GetString() )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L52) **call_expression** `strSlotKeyword[i].GetString()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L54) **binary_expression** `i<EM_INVENSIZE_Y`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L54) **for_statement** `for( INT i=0; i<EM_INVENSIZE_Y; ++i )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L54) **init_declarator** `i=0`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L54) **update_expression** `++i`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L55) **assignment_expression** `m_pItemSlotArray[i] = CreateItemSlot( strSlotKeyword[0], ITEM_SLOT0 + i )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L55) **binary_expression** `ITEM_SLOT0 + i`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L55) **call_expression** `CreateItemSlot( strSlotKeyword[0], ITEM_SLOT0 + i )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L58) **assignment_expression** `m_pScrollBar = new CBasicScrollBarEx`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L58) **new_expression** `new CBasicScrollBarEx`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L59) **binary_expression** `UI_FLAG_RIGHT \| UI_FLAG_YSIZE`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L59) **call_expression** `m_pScrollBar->CreateSub( this, "<string>", UI_FLAG_RIGHT \| UI_FLAG_YSIZE )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L60) **call_expression** `m_pScrollBar->CreateBaseScrollBar( "<string>" )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L61) **call_expression** `m_pScrollBar->GetThumbFrame()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L61) **call_expression** `m_pScrollBar->GetThumbFrame()->SetState( EM_INVENSIZE_Y, m_nONE_VIEW_SLOT )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L62) **call_expression** `RegisterControl( m_pScrollBar )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L65) **call_expression** `SetItemSlotRender( nSTARTLINE, m_nONE_VIEW_SLOT )`

### CRebuildInventoryPage::CreateItemSlot — [L68–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L68-L76)

`CItemSlotEx* CRebuildInventoryPage::CreateItemSlot( CString strKeyword, UIGUID ControlID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L70) **init_declarator** `* pItemSlot = new CItemSlotEx`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L70) **new_expression** `new CItemSlotEx`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L71) **call_expression** `pItemSlot->CreateSub ( this, strKeyword.GetString(), UI_FLAG_DEFAULT, ControlID )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L71) **call_expression** `strKeyword.GetString()`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L72) **call_expression** `pItemSlot->CreateSubTradeInventory( EM_INVENSIZE_X )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L73) **call_expression** `RegisterControl( pItemSlot )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L75) **return_statement** `return pItemSlot;`

### CRebuildInventoryPage::CreateControl — [L78–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L78-L84)

`CUIControl* CRebuildInventoryPage::CreateControl( const TCHAR* szControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L80) **init_declarator** `* pControl = new CUIControl`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L80) **new_expression** `new CUIControl`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L81) **call_expression** `pControl->CreateSub( this, szControl )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L82) **call_expression** `RegisterControl( pControl )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L83) **return_statement** `return pControl;`

### CRebuildInventoryPage::Update — [L86–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L86-L120)

`VOID CRebuildInventoryPage::Update( INT x, INT y, BYTE LB, BYTE MB, BYTE RB, INT nScroll, FLOAT fElapsedTime, BOOL bFirstControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L88) **call_expression** `SetItemIndex( nOUTOFRANGE, nOUTOFRANGE )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L90) **call_expression** `CUIGroup::Update( x, y, LB, MB, RB, nScroll, fElapsedTime, bFirstControl )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L92) **call_expression** `UpdateBLOCK()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L94) **if_statement** `if( m_pScrollBar )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L96) **call_expression** `m_pScrollBar->GetThumbFrame()`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L96) **init_declarator** `* pThumbFrame = m_pScrollBar->GetThumbFrame()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L97) **call_expression** `pThumbFrame->GetTotal()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L97) **init_declarator** `nTotal = pThumbFrame->GetTotal()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L99) **binary_expression** `nTotal < m_nONE_VIEW_SLOT`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L99) **if_statement** `if( nTotal < m_nONE_VIEW_SLOT )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L100) **return_statement** `return;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L102) **call_expression** `pThumbFrame->GetViewPerPage()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L102) **init_declarator** `nViewPerPage = pThumbFrame->GetViewPerPage()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L103) **binary_expression** `nViewPerPage <= nTotal`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L103) **if_statement** `if( nViewPerPage <= nTotal )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L105) **init_declarator** `nCurPos = nSTARTLINE`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L106) **binary_expression** `nTotal - nViewPerPage`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L106) **init_declarator** `nMovableLine = nTotal - nViewPerPage`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L107) **call_expression** `pThumbFrame->GetPercent()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L107) **init_declarator** `fPercent = pThumbFrame->GetPercent()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L109) **assignment_expression** `nCurPos = (INT)floor( fPercent * nMovableLine )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L109) **binary_expression** `fPercent * nMovableLine`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L109) **call_expression** `floor( fPercent * nMovableLine )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L109) **cast_expression** `(INT)floor( fPercent * nMovableLine )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L110) **assignment_expression** `nCurPos = nSTARTLINE`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L110) **binary_expression** `nCurPos < nSTARTLINE`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L110) **if_statement** `if( nCurPos < nSTARTLINE )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L112) **binary_expression** `m_nCurPos == nCurPos`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L112) **if_statement** `if ( m_nCurPos == nCurPos )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L112) **return_statement** `return;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L114) **assignment_expression** `m_nCurPos = nCurPos`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L116) **call_expression** `ResetAllItemSlotRender( nTotal )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L117) **binary_expression** `nCurPos + nViewPerPage`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L117) **call_expression** `SetItemSlotRender( nCurPos, nCurPos + nViewPerPage )`

### CRebuildInventoryPage::TranslateUIMessage — [L122–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L122-L138)

`VOID CRebuildInventoryPage::TranslateUIMessage( UIGUID ControlID, DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L124) **binary_expression** `ControlID < ITEM_SLOT_END`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L124) **binary_expression** `ITEM_SLOT0 <= ControlID`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L124) **binary_expression** `ITEM_SLOT0 <= ControlID && ControlID < ITEM_SLOT_END`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L124) **if_statement** `if( ITEM_SLOT0 <= ControlID && ControlID < ITEM_SLOT_END )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L126) **call_expression** `CHECK_MOUSE_IN( dwMsg )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L126) **if_statement** `if( CHECK_MOUSE_IN( dwMsg ) )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L128) **binary_expression** `ControlID - ITEM_SLOT0`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L128) **init_declarator** `nPosY = ControlID - ITEM_SLOT0`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L129) **init_declarator** `* pSlot = m_pItemSlotArray[ nPosY ]`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L130) **call_expression** `pSlot->GetItemIndex()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L130) **init_declarator** `nPosX = pSlot->GetItemIndex()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L132) **binary_expression** `nPosX < 0`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L132) **binary_expression** `nPosY < 0`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L132) **binary_expression** `nPosY < 0 \|\| nPosX < 0`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L132) **if_statement** `if( nPosY < 0 \|\| nPosX < 0 )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L133) **return_statement** `return;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L135) **call_expression** `SetItemIndex( nPosX, nPosY )`

### CRebuildInventoryPage::ResetAllItemSlotRender — [L140–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L140-L151)

`VOID CRebuildInventoryPage::ResetAllItemSlotRender( INT nTotal )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L142) **binary_expression** `nTotal < 0`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L142) **if_statement** `if( nTotal < 0 )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L143) **return_statement** `return;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L145) **binary_expression** `i<nTotal`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L145) **for_statement** `for( INT i=0; i<nTotal; ++i )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L145) **init_declarator** `i=0`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L145) **update_expression** `++i`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L147) **init_declarator** `* pItemSlot = m_pItemSlotArray[i]`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L148) **if_statement** `if( pItemSlot )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L149) **call_expression** `pItemSlot->SetVisibleSingle( FALSE )`

### CRebuildInventoryPage::SetItemSlotRender — [L153–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L153-L177)

`VOID CRebuildInventoryPage::SetItemSlotRender( INT nStartIndex, INT nTotal )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L155) **binary_expression** `nTotal < 0`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L155) **if_statement** `if( nTotal < 0 )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L156) **return_statement** `return;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L158) **call_expression** `GetGlobalPos()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L158) **init_declarator** `& rcParentPos = GetGlobalPos()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L160) **binary_expression** `i<nTotal`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L160) **for_statement** `for( INT i=nStartIndex; i<nTotal; ++i )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L160) **init_declarator** `i=nStartIndex`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L160) **update_expression** `++i`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L162) **init_declarator** `* pItemSlot = m_pItemSlotArray[i]`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L163) **if_statement** `if( pItemSlot )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L165) **binary_expression** `i - nStartIndex`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L165) **init_declarator** `nAbsoluteIndex = i - nStartIndex`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L167) **init_declarator** `* pDummyControl = m_pItemSlotArrayDummy[ nAbsoluteIndex ]`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L168) **call_expression** `pDummyControl->GetGlobalPos()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L168) **init_declarator** `& rcSlotPos = pDummyControl->GetGlobalPos()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L169) **call_expression** `pDummyControl->GetLocalPos()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L169) **init_declarator** `& rcSlotLocalPos = pDummyControl->GetLocalPos()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L171) **call_expression** `pItemSlot->SetLocalPos( rcSlotLocalPos )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L172) **call_expression** `pItemSlot->SetGlobalPos( rcSlotPos )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L174) **call_expression** `pItemSlot->SetVisibleSingle( TRUE )`

### CRebuildInventoryPage::SetItemIndex — [L179–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L179-L183)

`VOID CRebuildInventoryPage::SetItemIndex( INT nPosX, INT nPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L181) **assignment_expression** `m_nPosX = nPosX`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L182) **assignment_expression** `m_nPosY = nPosY`

### CRebuildInventoryPage::GetItemIndex — [L185–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L185-L189)

`VOID CRebuildInventoryPage::GetItemIndex( INT* pnPosX, INT* pnPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L187) **assignment_expression** `*pnPosX = m_nPosX`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L188) **assignment_expression** `*pnPosY = m_nPosY`

### CRebuildInventoryPage::LoadItemPage — [L191–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L191-L235)

`VOID CRebuildInventoryPage::LoadItemPage( GLInventory &ItemData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L193) **call_expression** `ItemData.GetItemList()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L193) **init_declarator** `* pItemList = ItemData.GetItemList()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L195) **binary_expression** `EM_INVENSIZE_X * EM_INVENSIZE_Y`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L195) **binary_expression** `pItemList->size() > ( EM_INVENSIZE_X * EM_INVENSIZE_Y )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L195) **call_expression** `pItemList->size()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L195) **if_statement** `if( pItemList->size() > ( EM_INVENSIZE_X * EM_INVENSIZE_Y ) )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L197) **binary_expression** `0 && "<string>"`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L197) **call_expression** `GASSERT( 0 && "<string>" )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L198) **return_statement** `return;`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L203) **call_expression** `pItemList->begin()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L203) **init_declarator** `iter = pItemList->begin()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L204) **call_expression** `pItemList->end()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L204) **init_declarator** `iter_end = pItemList->end()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L206) **binary_expression** `y<EM_INVENSIZE_Y`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L206) **for_statement** `for( WORD y=0; y<EM_INVENSIZE_Y; ++y )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L206) **init_declarator** `y=0`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L206) **update_expression** `++y`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L208) **binary_expression** `x<EM_INVENSIZE_X`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L208) **for_statement** `for( WORD x=0; x<EM_INVENSIZE_X; ++x )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L208) **init_declarator** `x=0`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L208) **update_expression** `++x`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L210) **call_expression** `GetItem( x, y )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L210) **init_declarator** `& ref_InvenItem = GetItem( x, y )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L211) **binary_expression** `ref_InvenItem.sItemCustom.sNativeID != NATIVEID_NULL()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L211) **call_expression** `NATIVEID_NULL()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L211) **if_statement** `if( ref_InvenItem.sItemCustom.sNativeID != NATIVEID_NULL() )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L214) **call_expression** `pItemList->find( foundkey )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L214) **init_declarator** `found = pItemList->find( foundkey )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L215) **binary_expression** `found == iter_end`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L215) **if_statement** `if( found == iter_end )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L216) **call_expression** `UnLoadItem( x, y )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L224) **call_expression** `pItemList->begin()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L224) **init_declarator** `iter = pItemList->begin()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L225) **call_expression** `pItemList->end()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L225) **init_declarator** `iter_end = pItemList->end()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L227) **binary_expression** `iter != iter_end`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L227) **for_statement** `for( ; iter != iter_end; ++iter )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L227) **update_expression** `++iter`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L229) **init_declarator** `* pInvenItem = (*iter).second`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L230) **call_expression** `GetItem( pInvenItem->wPosX, pInvenItem->wPosY )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L230) **init_declarator** `& ref_InvenItemOld = GetItem( pInvenItem->wPosX, pInvenItem->wPosY )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L231) **binary_expression** `*pInvenItem != ref_InvenItemOld`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L231) **if_statement** `if( *pInvenItem != ref_InvenItemOld )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L232) **call_expression** `LoadItem( *pInvenItem )`

### CRebuildInventoryPage::LoadItem — [L237–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L237-L242)

`VOID CRebuildInventoryPage::LoadItem( SINVENITEM& ref_InvenItem )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L239) **init_declarator** `nPosX = ref_InvenItem.wPosX`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L240) **init_declarator** `nPosY = ref_InvenItem.wPosY`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L241) **call_expression** `m_pItemSlotArray[ nPosY ]->SetItemImage( nPosX, ref_InvenItem )`

### CRebuildInventoryPage::UnLoadItemPage — [L244–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L244-L249)

`VOID CRebuildInventoryPage::UnLoadItemPage()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L246) **binary_expression** `y<EM_INVENSIZE_Y`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L246) **for_statement** `for( INT y=0; y<EM_INVENSIZE_Y; ++y )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L246) **init_declarator** `y=0`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L246) **update_expression** `++y`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L247) **binary_expression** `x<EM_INVENSIZE_X`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L247) **for_statement** `for( INT x=0; x<EM_INVENSIZE_X; ++x )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L247) **init_declarator** `x=0`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L247) **update_expression** `++x`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L248) **call_expression** `UnLoadItem( x, y )`

### CRebuildInventoryPage::UnLoadItem — [L251–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L251-L254)

`VOID CRebuildInventoryPage::UnLoadItem( INT nPosX, INT nPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L253) **call_expression** `m_pItemSlotArray[ nPosY ]->ResetItemImage( nPosX )`

### CRebuildInventoryPage::ResetAllFlipItem — [L256–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L256-L261)

`VOID CRebuildInventoryPage::ResetAllFlipItem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L258) **binary_expression** `y<EM_INVENSIZE_Y`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L258) **for_statement** `for( WORD y=0; y<EM_INVENSIZE_Y; ++y )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L258) **init_declarator** `y=0`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L258) **update_expression** `++y`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L259) **binary_expression** `x<EM_INVENSIZE_X`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L259) **for_statement** `for( WORD x=0; x<EM_INVENSIZE_X; ++x )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L259) **init_declarator** `x=0`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L259) **update_expression** `++x`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L260) **call_expression** `m_pItemSlotArray[y]->SetFlipItem( x, FALSE )`

### CRebuildInventoryPage::UpdateFlipItem — [L263–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L263-L280)

`VOID CRebuildInventoryPage::UpdateFlipItem( GLInventory& ref_Inventory )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L265) **call_expression** `ResetAllFlipItem()`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L267) **call_expression** `ref_Inventory.GetItemList()`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L267) **call_expression** `ref_Inventory.GetItemList()->begin()`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L267) **init_declarator** `iter = ref_Inventory.GetItemList()->begin()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L268) **call_expression** `ref_Inventory.GetItemList()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L268) **call_expression** `ref_Inventory.GetItemList()->end()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L268) **init_declarator** `iter_end = ref_Inventory.GetItemList()->end()`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L270) **binary_expression** `iter != iter_end`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L270) **for_statement** `for( ; iter != iter_end; ++iter )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L270) **update_expression** `++iter`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L272) **init_declarator** `* pInvenItem = (*iter).second`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L273) **if_statement** `if( pInvenItem )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L275) **init_declarator** `nPosX = pInvenItem->wBackX`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L276) **init_declarator** `nPosY = pInvenItem->wBackY`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L277) **call_expression** `m_pItemSlotArray[ nPosY ]->SetFlipItem( nPosX, TRUE )`

### CRebuildInventoryPage::UpdateFlipItem — [L282–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L282-L291)

`VOID CRebuildInventoryPage::UpdateFlipItem( SINVEN_POS& ref_RebuildItem )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L284) **call_expression** `ResetAllFlipItem()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L286) **binary_expression** `ref_RebuildItem.wPosY < EM_INVENSIZE_Y`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L286) **binary_expression** `ref_RebuildItem.wPosY >= 0`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L286) **binary_expression** `ref_RebuildItem.wPosY >= 0 && ref_RebuildItem.wPosY < EM_INVENSIZE_Y`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L286) **if_statement** `if( ref_RebuildItem.wPosY >= 0 && ref_RebuildItem.wPosY < EM_INVENSIZE_Y )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L288) **binary_expression** `ref_RebuildItem.wPosX < EM_INVENSIZE_X`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L288) **binary_expression** `ref_RebuildItem.wPosX >= 0`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L288) **binary_expression** `ref_RebuildItem.wPosX >= 0 && ref_RebuildItem.wPosX < EM_INVENSIZE_X`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L288) **if_statement** `if( ref_RebuildItem.wPosX >= 0 && ref_RebuildItem.wPosX < EM_INVENSIZE_X )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L289) **call_expression** `m_pItemSlotArray[ ref_RebuildItem.wPosY ]->SetFlipItem( ref_RebuildItem.wPosX, TRUE )`

### CRebuildInventoryPage::UpdateBLOCK — [L293–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L293-L312)

`VOID CRebuildInventoryPage::UpdateBLOCK()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L295) **call_expression** `GLGaeaClient::GetInstance()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L295) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L295) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->GetOnINVENLINE()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L295) **init_declarator** `& wAddINVENLINE = GLGaeaClient::GetInstance().GetCharacter()->GetOnINVENLINE()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L296) **binary_expression** `EM_INVEN_DEF_SIZE_Y + wAddINVENLINE`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L296) **init_declarator** `nUSABLE_INVENLINE = EM_INVEN_DEF_SIZE_Y + wAddINVENLINE`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L298) **binary_expression** `EM_INVENSIZE_Y < nUSABLE_INVENLINE`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L298) **if_statement** `if( EM_INVENSIZE_Y < nUSABLE_INVENLINE )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L300) **binary_expression** `0 && "<string>"`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L300) **call_expression** `GASSERT( 0 && "<string>" )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L302) **assignment_expression** `nUSABLE_INVENLINE = EM_INVENSIZE_Y`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L306) **binary_expression** `i<nUSABLE_INVENLINE`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L306) **for_statement** `for( INT i=0; i<nUSABLE_INVENLINE; ++i )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L306) **init_declarator** `i=0`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L306) **update_expression** `++i`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L307) **call_expression** `m_pItemSlotArray[i]->ResetBLOCK()`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L310) **binary_expression** `i<EM_INVENSIZE_Y`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L310) **for_statement** `for( INT i=nUSABLE_INVENLINE; i<EM_INVENSIZE_Y; ++i )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L310) **init_declarator** `i=nUSABLE_INVENLINE`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L310) **update_expression** `++i`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L311) **call_expression** `m_pItemSlotArray[i]->SetBLOCK()`

### CRebuildInventoryPage::GetItem — [L314–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L314-L317)

`SINVENITEM& CRebuildInventoryPage::GetItem( INT nPosX, INT nPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L316) **call_expression** `m_pItemSlotArray[ nPosY ]->GetItemImage( nPosX )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L316) **return_statement** `return m_pItemSlotArray[ nPosY ]->GetItemImage( nPosX );`

### CRebuildInventoryPage::SetOneViewSlot — [L319–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L319-L324)

`VOID CRebuildInventoryPage::SetOneViewSlot( const INT& nMAX_ONE_VIEW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L321) **assignment_expression** `m_nONE_VIEW_SLOT = nMAX_ONE_VIEW`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L322) **assignment_expression** `m_nCurPos = -1`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L323) **call_expression** `m_pScrollBar->GetThumbFrame()`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L323) **call_expression** `m_pScrollBar->GetThumbFrame()->SetState( EM_INVENSIZE_Y, nMAX_ONE_VIEW )`

## Global, member initializer and inline expression evidence
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L16) **init_declarator** `CRebuildInventoryPage::nSTARTLINE = 0`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L17) **init_declarator** `CRebuildInventoryPage::nOUTOFRANGE = -1`

## Call-name cross-reference candidates
- [`CHECK_MOUSE_IN`](../../../symbols/98.md#sym-982dac5f4ade0db0f5b81298dfcf647eee5e560c): [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L126)
- [`CreateBaseScrollBar`](../../../symbols/7f.md#sym-7fbabda95a310d30b446ca5d75785f86777b111a): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L60)
- [`CreateControl`](../../../symbols/61.md#sym-6191166fc370a8911e1cfc03b103687243aa4e25): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L52)
- [`CreateItemSlot`](../../../symbols/c8.md#sym-c8e2aff49aecedab021a78201818bf3df9df3538): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L55)
- [`CreateSub`](../../../symbols/ec.md#sym-ec24376aa744dd757e9f9538b3e46a832e890e2b): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L59), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L71), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L81)
- [`CreateSubTradeInventory`](../../../symbols/81.md#sym-81257e99b09d455ac18c3119f4210d0740560ab3): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L72)
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L197), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L300)
- [`GetCharacter`](../../../symbols/fe.md#sym-fec671e53bdf72f918627fdbd342087f2dedea73): [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L295)
- [`GetGlobalPos`](../../../symbols/e6.md#sym-e69849f3bb7486854069bac6d85de2066fef2209): [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L158), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L168)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L295)
- [`GetItem`](../../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L210), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L230)
- [`GetItemImage`](../../../symbols/d5.md#sym-d52a8a3af6ecc1abff473071fc4e355a5a70f4cb): [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L316)
- [`GetItemIndex`](../../../symbols/28.md#sym-281fc975eab3831d19922fb327a002b316b359e3): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L130)
- [`GetItemList`](../../../symbols/de.md#sym-ded3c68851cbd6eae29d3ef0e888d7e10830643e): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L193), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L267), [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L268)
- [`GetLocalPos`](../../../symbols/61.md#sym-61186715fab1ff55f073dfc28e3497341bfea5e3): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L169)
- [`GetOnINVENLINE`](../../../symbols/46.md#sym-46914f6a14df3613daaf138024eaa01a1284a6ce): [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L295)
- [`GetPercent`](../../../symbols/bd.md#sym-bd02e3c3748aa74ff83fa3a6153d0fbec00dd975): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L107)
- [`GetString`](../../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L52), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L71)
- [`GetThumbFrame`](../../../symbols/9d.md#sym-9dbd8943eb0f03aa43ee7c8b8ea2d1e70e4f5295): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L61), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L96), [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L323)
- [`GetTotal`](../../../symbols/2c.md#sym-2c4fcddd250bb47707f6af15219bc6779d4a8389): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L97)
- [`GetViewPerPage`](../../../symbols/b9.md#sym-b9c5161fa50a27b5f7335c630255572ed7a9deed): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L102)
- [`LoadItem`](../../../symbols/b1.md#sym-b1bb2cdc4c7b3df7e17d2efce1960d0b3eb26df2): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L232)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L211)
- [`RegisterControl`](../../../symbols/45.md#sym-45b24828088a9cc079ecbea2b49f43733b7fe808): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L62), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L73), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L82)
- [`ResetAllFlipItem`](../../../symbols/af.md#sym-af8f617fdbb5d3791eb024e976213a1067fbb549): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L265), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L284)
- [`ResetAllItemSlotRender`](../../../symbols/f5.md#sym-f5b4cd9de6fde568ab2781bdedda5e6366d97145): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L116)
- [`ResetBLOCK`](../../../symbols/cd.md#sym-cd51e621b17549cc0add0b0c2a9511a10ad3d9a6): [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L307)
- [`ResetItemImage`](../../../symbols/94.md#sym-943a4971444a7fedeb861a1741c2ef350531f88e): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L253)
- [`SetBLOCK`](../../../symbols/86.md#sym-86a2b75e8b2927ae445ff6ddd083c623a2033dd2): [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L311)
- [`SetFlipItem`](../../../symbols/c3.md#sym-c3fa6a33bf96ddb7bef0458699e726054badddd2): [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L260), [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L277), [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L289)
- [`SetGlobalPos`](../../../symbols/e5.md#sym-e5de93b0d2cdba0758ec400b5c032b3562c1c421): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L172)
- [`SetItemImage`](../../../symbols/75.md#sym-75fdade6550e3412ae66658d79d42eeef2917c00): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L241)
- [`SetItemIndex`](../../../symbols/24.md#sym-24dc1c7b9c011adcdcf1658ceb88c1eb2cb2c7c4): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L88), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L135)
- [`SetItemSlotRender`](../../../symbols/bc.md#sym-bc175e04984a704909941f01a4f5e68fe2fce903): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L65), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L117)
- [`SetLocalPos`](../../../symbols/37.md#sym-37d2549b9a5b23757e6ba1d9996c98a114940b92): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L171)
- [`SetState`](../../../symbols/2e.md#sym-2ebcab5fdb718e6dafa47a3477b3eaa6f3fe0daa): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L61), [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L323)
- [`SetVisibleSingle`](../../../symbols/6a.md#sym-6a89a4a926458422592c69b35cb4b8c61b29a61a): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L149), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L174)
- [`UnLoadItem`](../../../symbols/35.md#sym-3555ee3dd278b1c2990d98f02c5ab455b130361c): [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L216), [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L248)
- [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L90)
- [`UpdateBLOCK`](../../../symbols/c0.md#sym-c0d3c454f1566b6d52abd0e9d560c088f6477052): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L92)
- [`begin`](../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L203), [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L224), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L267)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L204), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L225), [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L268)
- [`find`](../../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L214)
- [`floor`](../../../symbols/36.md#sym-3684c9d3c05e7bee19e2728c6a5b2bbccf0cd9c7): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L109)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L195)

## Lexical fallback (review macro or parser coverage)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L22) `, m_nCurPos ( -1 )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L68) `CItemSlotEx* CRebuildInventoryPage::CreateItemSlot( CString strKeyword, UIGUID ControlID )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L78) `CUIControl* CRebuildInventoryPage::CreateControl( const TCHAR* szControl )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp#L185) `VOID CRebuildInventoryPage::GetItemIndex( INT* pnPosX, INT* pnPosY )`
