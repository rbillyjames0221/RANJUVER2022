# RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h

Source: [RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h)

- Encoding: `utf-8-sig`; lines: 39
- Parsed function definitions: 3; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L7) `../../UIWindowEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UIWindowEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowEx.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L9) `../Lib_Engine/G-Logic/GLDefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)

## Types, fields, declarations, enumerators and macros
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L11) **class_specifier** `CSkillImage`
- [L12–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L12-L39) **class_specifier** `CAutoSkillPageToTray`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L15) **field_declaration** `static const DWORD dwDEFAULT_TRANSPARENCY;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L16) **field_declaration** `static const float fDEFAULT_MOUSE_INTERPOLIATION;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L19) **declaration** `CAutoSkillPageToTray();`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L20) **field_declaration** `void CreateSubControl();`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L23) **field_declaration** `virtual void Update(int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl);`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L26) **field_declaration** `void SetSkill(SNATIVEID sNativeID);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L28) **field_declaration** `void ResetSkill();`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L31) **field_declaration** `CSkillImage* m_pSkillImage;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L32) **field_declaration** `SNATIVEID m_sNativeID;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L34) **field_declaration** `BOOL m_bUseSnap;`

## Function list
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L27) `SNATIVEID GetSkill()` → [`GetSkill`](../../../../../symbols/f6.md#sym-f672c345dffe14e37a733990ab97a4f123cb357b)
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L37) `void SetUseSnap(BOOL bUseSnap)` → [`SetUseSnap`](../../../../../symbols/7c.md#sym-7ce587aa47a7e2c9b07140c4146188263f02c324)
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L38) `BOOL IsUseSnap()` → [`IsUseSnap`](../../../../../symbols/fc.md#sym-fc69b202ed3f5c1feaf2959abb5ea4f09760d5f2)

### GetSkill — [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L27)

`SNATIVEID GetSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L27) **return_statement** `return m_sNativeID;`

### SetUseSnap — [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L37)

`void SetUseSnap(BOOL bUseSnap)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L37) **assignment_expression** `m_bUseSnap = bUseSnap`

### IsUseSnap — [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L38)

`BOOL IsUseSnap()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L38) **return_statement** `return m_bUseSnap;`

## Lexical fallback (review macro or parser coverage)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPageToTray.h#L31) `CSkillImage* m_pSkillImage;`
