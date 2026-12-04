# RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h

Source: [RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h)

- Encoding: `utf-8-sig`; lines: 29
- Parsed function definitions: 1; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L7) `AutoPotionSlot.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h)

## Types, fields, declarations, enumerators and macros
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L10) **class_specifier** `BasicTextBox`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L11) **class_specifier** `CBasicLineBox`
- [L12–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L12-L29) **class_specifier** `CAutoPotionSlotEx`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L15) **declaration** `CAutoPotionSlotEx();`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L16) **field_declaration** `void CreateSubControl(int ntrayIndex, int nSlotIndex);`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L17) **field_declaration** `virtual void Update(int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl);`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L20) **field_declaration** `int m_nTrayIndex;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L21) **field_declaration** `int m_nSlotIndex;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L22) **field_declaration** `int m_nGSlotIndex;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L24) **field_declaration** `CBasicLineBox* m_pLBox;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L27) **field_declaration** `UIRECT GetAbsPosPotionImage();`

## Function list
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L28) `int GetTrayIndex()` → [`GetTrayIndex`](../../../../../symbols/9d.md#sym-9d0fd09745a20d13cdd75efc00ff4a46eb6aa24a)

### GetTrayIndex — [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L28)

`int GetTrayIndex()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L28) **return_statement** `return m_nTrayIndex;`

## Lexical fallback (review macro or parser coverage)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlotEx.h#L24) `CBasicLineBox* m_pLBox;`
