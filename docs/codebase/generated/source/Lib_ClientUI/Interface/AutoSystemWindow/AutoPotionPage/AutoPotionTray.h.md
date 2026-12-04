# RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h

Source: [RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h)

- Encoding: `utf-8-sig`; lines: 45
- Parsed function definitions: 2; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L7) `../../UIWindowEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UIWindowEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowEx.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L9) `../Lib_Client/G-Logic/GLAutoSystem/GLAutoSystem.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystem.h)

## Types, fields, declarations, enumerators and macros
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L11) **class_specifier** `CBasicLineBox`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L12) **class_specifier** `CAutoPotionSlotEx`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L14) **declaration** `const DWORD UIMSG_MOUSEIN_AUTOPOTIONSLOT = UIMSG_USER1;`
- [L16–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L16-L45) **class_specifier** `CAutoPotionTray`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L19) **field_declaration** `static const int nOUTOFRANGE;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L24) **enumerator** `POTION_SLOT_0 = NO_ID + 1`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L25) **enumerator** `POTION_SLOT_1`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L26) **enumerator** `POTION_SLOT_2`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L30) **declaration** `CAutoPotionTray();`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L31) **field_declaration** `void CreateSubControl(int nIndex);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L32) **field_declaration** `virtual void Update(int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl);`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L33) **field_declaration** `virtual void TranslateUIMessage(UIGUID ControlID, DWORD dwMsg);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L36) **field_declaration** `CBasicLineBox* m_pLBox;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L37) **field_declaration** `int m_nIndex;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L40) **field_declaration** `CAutoPotionSlotEx* m_pAutoPotionEx_[nMAXPOTION_SLOT];`

## Function list
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L43) `void SetSlotIndex(int nIndex)` → [`SetSlotIndex`](../../../../../symbols/8c.md#sym-8c6e7f48e16adab45acc87a0f2637481e3066991)
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L44) `int GetSlotIndex()` → [`GetSlotIndex`](../../../../../symbols/d4.md#sym-d44c6368217d242fc4b5863532e9894bf222a6c5)

### SetSlotIndex — [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L43)

`void SetSlotIndex(int nIndex)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L43) **assignment_expression** `m_nIndex = nIndex`

### GetSlotIndex — [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L44)

`int GetSlotIndex()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L44) **return_statement** `return m_nIndex;`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L14) **init_declarator** `UIMSG_MOUSEIN_AUTOPOTIONSLOT = UIMSG_USER1`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L24) **binary_expression** `NO_ID + 1`

## Lexical fallback (review macro or parser coverage)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L36) `CBasicLineBox* m_pLBox;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionTray.h#L40) `CAutoPotionSlotEx* m_pAutoPotionEx_[nMAXPOTION_SLOT];`
