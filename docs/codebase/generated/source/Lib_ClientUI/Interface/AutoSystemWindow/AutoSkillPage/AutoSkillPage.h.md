# RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h

Source: [RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h)

- Encoding: `utf-8-sig`; lines: 91
- Parsed function definitions: 1; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L7) `../../UIWindowEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UIWindowEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowEx.h)

## Types, fields, declarations, enumerators and macros
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L10) **class_specifier** `CBasicLineBox`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L11) **class_specifier** `CBasicTextButton`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L12) **class_specifier** `CBasicTextBox`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L13) **class_specifier** `CBasicProgressBar`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L14) **class_specifier** `CUIEditBoxMan`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L16) **class_specifier** `CAutoSkillTray`
- [L18–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L18-L91) **class_specifier** `CAutoSkillPage`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L21) **field_declaration** `static const int nCONTROLRANGE;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L26) **enumerator** `nMAXLBOX = 7`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L27) **enumerator** `nMAXBUTTON = 5`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L28) **enumerator** `nMAXBG = 2`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L29) **enumerator** `nMAXTEXT_MID = 3`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L30) **enumerator** `nMAXTEXT_LEFT = 5`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L31) **enumerator** `nMAXPAGE = 3`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L36) **enumerator** `BUTTON_0 = ET_CONTROL_NEXT`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L37) **enumerator** `BUTTON_1`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L38) **enumerator** `BUTTON_2`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L39) **enumerator** `BUTTON_3`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L40) **enumerator** `BUTTON_4`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L42) **enumerator** `PAGE_0`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L43) **enumerator** `PAGE_1`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L44) **enumerator** `PAGE_2`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L46) **enumerator** `AUTOSKILL_PAGE_EDITMAN`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L47) **enumerator** `AUTOSKILL_PAGE_EDIT_0`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L48) **enumerator** `AUTOSKILL_PAGE_EDIT_1`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L49) **enumerator** `AUTOSKILL_PAGE_RANGEBAR`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L53) **declaration** `CAutoSkillPage();`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L54) **field_declaration** `void CreateSubControl();`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L55) **field_declaration** `virtual void TranslateUIMessage(UIGUID ControlID, DWORD dwMsg);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L56) **field_declaration** `virtual void Update(int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl);`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L59) **field_declaration** `CBasicLineBox* m_pLBox_[nMAXLBOX];`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L60) **field_declaration** `CBasicTextButton* m_pButton_[nMAXBUTTON];`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L61) **field_declaration** `CUIControl* m_pBG_[nMAXBG];`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L62) **field_declaration** `CBasicTextBox* m_pTextMid_[nMAXTEXT_MID];`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L63) **field_declaration** `CBasicTextBox* m_pTextLeft_[nMAXTEXT_LEFT];`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L64) **field_declaration** `CAutoSkillTray* m_pAutoSkillTray_[nMAXPAGE];`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L65) **field_declaration** `CUIEditBoxMan* m_pEditBoxMan;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L67) **field_declaration** `CBasicProgressBar* m_pRangeBar;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L68) **field_declaration** `CUIControl* m_pRangeBarDummy;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L70) **field_declaration** `int m_nCurPage1;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L71) **field_declaration** `int m_nCurPage2;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L73) **field_declaration** `int m_nRange;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L75) **field_declaration** `static int nLIMIT_0;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L78) **field_declaration** `CBasicTextBox* CreateStaticControl(char* szConatrolKeyword, CD3DFontPar* pFont, int nAlign, const UIGUID& cID = NO_ID);`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L81) **field_declaration** `void SetTab1(int nIndex);`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L82) **field_declaration** `void SetTab2(int nIndex);`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L84) **field_declaration** `int GetCurSkillTab();`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L85) **field_declaration** `int GetLevMin();`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L86) **field_declaration** `int GetLevMax();`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L88) **field_declaration** `BOOL CheckSkillTab(int nTab);`

## Function list
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L90) `int GetRange()` → [`GetRange`](../../../../../symbols/73.md#sym-73d11f075c9f2b98768f8305499f1c371629559e)

### GetRange — [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L90)

`int GetRange()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L90) **return_statement** `return m_nRange;`

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L26) `nMAXLBOX = 7,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L27) `nMAXBUTTON = 5,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L28) `nMAXBG = 2,`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L29) `nMAXTEXT_MID = 3,`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L30) `nMAXTEXT_LEFT = 5,`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L31) `nMAXPAGE = 3`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L36) `BUTTON_0 = ET_CONTROL_NEXT,`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L59) `CBasicLineBox* m_pLBox_[nMAXLBOX];`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L60) `CBasicTextButton* m_pButton_[nMAXBUTTON];`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L61) `CUIControl* m_pBG_[nMAXBG];`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L62) `CBasicTextBox* m_pTextMid_[nMAXTEXT_MID];`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L63) `CBasicTextBox* m_pTextLeft_[nMAXTEXT_LEFT];`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L64) `CAutoSkillTray* m_pAutoSkillTray_[nMAXPAGE];`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L65) `CUIEditBoxMan* m_pEditBoxMan;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L67) `CBasicProgressBar* m_pRangeBar;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L68) `CUIControl* m_pRangeBarDummy;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/AutoSkillPage.h#L78) `CBasicTextBox* CreateStaticControl(char* szConatrolKeyword, CD3DFontPar* pFont, int nAlign, const UIGUID& cID = NO_ID);`
