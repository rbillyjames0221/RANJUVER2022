# RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h

Source: [RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h)

- Encoding: `utf-8-sig`; lines: 89
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L11) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L13) `GLInventory.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLInventory.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLInventory.h)

## Types, fields, declarations, enumerators and macros
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L15) **class_specifier** `CItemSlotEx`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L16) **class_specifier** `CBasicScrollBarEx`
- [L18–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L18-L89) **class_specifier** `CItemTransferInvenPage`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L21) **field_declaration** `static const INT nSTARTLINE;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L22) **field_declaration** `static const INT nOUTOFRANGE;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L27) **enumerator** `nONE_VIEW_SLOT_DEFAULT = 4`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L28) **enumerator** `nMAX_ONE_VIEW_SLOT = 10`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L33) **enumerator** `ITEM_SLOT0 = NO_ID + 1`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L34) **enumerator** `ITEM_SLOT1`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L35) **enumerator** `ITEM_SLOT_END = ITEM_SLOT0 + EM_INVENSIZE_Y`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L39) **field_declaration** `CItemSlotEx* m_pItemSlotArray[ EM_INVENSIZE_Y ];`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L40) **field_declaration** `CUIControl* m_pItemSlotArrayDummy[ nMAX_ONE_VIEW_SLOT ];`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L41) **field_declaration** `CBasicScrollBarEx* m_pScrollBar;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L42) **field_declaration** `int m_nPosX;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L43) **field_declaration** `int m_nPosY;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L44) **field_declaration** `int m_nCurPos;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L45) **field_declaration** `int m_nONE_VIEW_SLOT;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L48) **declaration** `CItemTransferInvenPage();`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L49) **declaration** `virtual ~CItemTransferInvenPage();`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L52) **field_declaration** `void CreateSubControl();`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L55) **field_declaration** `CItemSlotEx* CreateItemSlot( CString strKeyword, UIGUID ControlID );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L56) **field_declaration** `CUIControl* CreateControl( const TCHAR* szControl );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L59) **field_declaration** `virtual void Update( INT x, INT y, BYTE LB, BYTE MB, BYTE RB, INT nScroll, FLOAT fElapsedTime, BOOL bFirstControl );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L60) **field_declaration** `virtual void TranslateUIMessage( UIGUID ControlID, DWORD dwMsg );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L63) **field_declaration** `void ResetAllItemSlotRender( INT nTotal );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L64) **field_declaration** `void SetItemSlotRender( INT nStartIndex, INT nTotal );`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L67) **field_declaration** `void SetItemIndex( INT nPosX, INT nPosY );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L68) **field_declaration** `void GetItemIndex( INT* pnPosX, INT* pnPosY );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L71) **field_declaration** `void LoadItemPage( GLInventory &ItemData );`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L72) **field_declaration** `void LoadItem( SINVENITEM& ref_InvenItem );`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L75) **field_declaration** `void UnLoadItemPage();`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L76) **field_declaration** `void UnLoadItem( INT nPosX, INT nPosY );`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L79) **field_declaration** `void ResetAllFlipItem();`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L80) **field_declaration** `void UpdateFlipItem( GLInventory& ref_Inventory );`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L81) **field_declaration** `void UpdateFlipItem( SINVEN_POS& ref_RebuildItem );`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L84) **field_declaration** `void UpdateBLOCK();`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L85) **field_declaration** `SINVENITEM& GetItem( INT nPosX, INT nPosY );`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L88) **field_declaration** `void SetOneViewSlot( const INT& nMAX_ONE_VIEW );`

## Global, member initializer and inline expression evidence
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L33) **binary_expression** `NO_ID + 1`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L35) **binary_expression** `ITEM_SLOT0 + EM_INVENSIZE_Y`

## Lexical fallback (review macro or parser coverage)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L27) `nONE_VIEW_SLOT_DEFAULT = 4,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L28) `nMAX_ONE_VIEW_SLOT = 10`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L39) `CItemSlotEx* m_pItemSlotArray[ EM_INVENSIZE_Y ];`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L40) `CUIControl* m_pItemSlotArrayDummy[ nMAX_ONE_VIEW_SLOT ];`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L41) `CBasicScrollBarEx* m_pScrollBar;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L55) `CItemSlotEx* CreateItemSlot( CString strKeyword, UIGUID ControlID );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L56) `CUIControl* CreateControl( const TCHAR* szControl );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h#L68) `void GetItemIndex( INT* pnPosX, INT* pnPosY );`
