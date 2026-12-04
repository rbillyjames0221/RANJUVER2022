# RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h

Source: [RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h)

- Encoding: `utf-8-sig`; lines: 29
- Parsed function definitions: 2; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L7) `../../UIWindowEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UIWindowEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowEx.h)

## Types, fields, declarations, enumerators and macros
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L10) **class_specifier** `CAutoSkillSlot`
- [L12–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L12-L29) **class_specifier** `CAutoSkillSlotEx`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L15) **declaration** `CAutoSkillSlotEx();`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L16) **field_declaration** `void CreateSubControl(int nTrayIndex, int nSlotIndex);`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L17) **field_declaration** `virtual void Update(int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl);`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L20) **field_declaration** `int m_nTrayIndex;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L21) **field_declaration** `int m_nSlotIndex;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L23) **field_declaration** `CAutoSkillSlot* m_pAutoSkillSlot;`

## Function list
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L26) `int GetTrayIndex()` → [`GetTrayIndex`](../../../../../symbols/9d.md#sym-9d0fd09745a20d13cdd75efc00ff4a46eb6aa24a)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L28) `CAutoSkillSlot* GetAutoSkillSlot()` → [`GetAutoSkillSlot`](../../../../../symbols/2b.md#sym-2bdedecad38a730a7f93a72872cc20e89daf5e32)

### GetTrayIndex — [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L26)

`int GetTrayIndex()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L26) **return_statement** `return m_nTrayIndex;`

### GetAutoSkillSlot — [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L28)

`CAutoSkillSlot* GetAutoSkillSlot()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L28) **return_statement** `return m_pAutoSkillSlot;`

## Lexical fallback (review macro or parser coverage)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillSlotEx.h#L23) `CAutoSkillSlot* m_pAutoSkillSlot;`
