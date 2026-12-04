# RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h

Source: [RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h)

- Encoding: `utf-8-sig`; lines: 49
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L4) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L6) `../Lib_Engine/G-logic/GLdefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L7) `GLCrowDataNPCShop.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h)

## Types, fields, declarations, enumerators and macros
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L10) **class_specifier** `CBasicLineBox`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L11) **class_specifier** `CBasicTextBox`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L12) **class_specifier** `CItemImage`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L14) **declaration** `const DWORD UIMSG_NPC_SHOP_SLOT_ITEM_IMAGE = UIMSG_USER1;`
- [L16–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L16-L49) **class_specifier** `CNPCShopItemSlot`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L20) **enumerator** `NPC_SHOP_SLOT_ITEM_IMAGE = NO_ID + 1`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L25) **declaration** `CNPCShopItemSlot ();`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L26) **declaration** `virtual ~CNPCShopItemSlot ();`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L29) **field_declaration** `void CreateSubControl ();`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L32) **field_declaration** `virtual void TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg );`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L35) **field_declaration** `CUIControl* m_pSelectImage;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L36) **field_declaration** `CBasicTextBox* m_pTextName;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L37) **field_declaration** `CBasicTextBox* m_pTextPrice;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L38) **field_declaration** `CItemImage* m_pItemImage;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L41) **field_declaration** `SNPC_SHOP_ITEM m_sNPCShopItem;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L44) **field_declaration** `void ItemSet( SNPC_SHOP_ITEM sShopItem );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L45) **field_declaration** `void ItemReset();`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L46) **field_declaration** `void ItemSelect( BOOL bSelect );`

## Function list
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L47) `SNPC_SHOP_ITEM ItemGet()` → [`ItemGet`](../../../symbols/1f.md#sym-1fc1887df52fd1b807ab90d2ea618c4e2f0bf701)

### ItemGet — [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L47)

`SNPC_SHOP_ITEM ItemGet()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L47) **return_statement** `return m_sNPCShopItem;`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L14) **init_declarator** `UIMSG_NPC_SHOP_SLOT_ITEM_IMAGE = UIMSG_USER1`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L20) **binary_expression** `NO_ID + 1`

## Lexical fallback (review macro or parser coverage)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L35) `CUIControl* m_pSelectImage;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L36) `CBasicTextBox* m_pTextName;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L37) `CBasicTextBox* m_pTextPrice;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h#L38) `CItemImage* m_pItemImage;`
