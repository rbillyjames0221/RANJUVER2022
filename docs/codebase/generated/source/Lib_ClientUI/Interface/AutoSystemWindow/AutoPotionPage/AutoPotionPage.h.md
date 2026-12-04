# RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h

Source: [RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h)

- Encoding: `utf-8-sig`; lines: 76
- Parsed function definitions: 1; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L7) `../../UIWindowEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UIWindowEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowEx.h)

## Types, fields, declarations, enumerators and macros
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L10) **class_specifier** `CBasicLineBox`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L11) **class_specifier** `CBasicTextButton`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L12) **class_specifier** `CAutoPotionTray`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L13) **class_specifier** `CBasicProgressBar`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L14) **class_specifier** `CBasicTextBox`
- [L15–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L15-L76) **class_specifier** `CAutoPotionPage`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L18) **field_declaration** `static const int nCONTROLPOTION;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L23) **enumerator** `nMAXLBOX = 9`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L24) **enumerator** `nMAXBUTTON = 2`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L25) **enumerator** `nMAXBG = 1`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L26) **enumerator** `nMAXPAGE = 2`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L27) **enumerator** `nMAXBAR = 3`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L28) **enumerator** `nMAXTEXT_MID = 4`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L29) **enumerator** `nMAXTEXT_LEFT = 12`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L30) **enumerator** `nMAXCONTROL = 3`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L35) **enumerator** `BUTTON_0 = ET_CONTROL_NEXT`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L36) **enumerator** `BUTTON_1`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L38) **enumerator** `PAGE_0`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L39) **enumerator** `PAGE_1`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L41) **enumerator** `CONTROL_0`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L42) **enumerator** `CONTROL_1`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L43) **enumerator** `CONTROL_2`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L47) **declaration** `CAutoPotionPage();`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L48) **field_declaration** `void CreateSubControl();`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L49) **field_declaration** `virtual void TranslateUIMessage(UIGUID ControlID, DWORD dwMsg);`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L50) **field_declaration** `virtual void Update(int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl);`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L53) **field_declaration** `CBasicLineBox* m_pLBox_[nMAXLBOX];`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L54) **field_declaration** `CBasicTextButton* m_pButton_[nMAXBUTTON];`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L55) **field_declaration** `CUIControl* m_pBG_[nMAXBG];`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L56) **field_declaration** `CAutoPotionTray* m_pAutoPotionTray_[nMAXPAGE];`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L57) **field_declaration** `CBasicProgressBar* m_pAutoPotionBar_[nMAXBAR];`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L58) **field_declaration** `CBasicTextBox* m_pTextMid_[nMAXTEXT_MID];`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L59) **field_declaration** `CBasicTextBox* m_pTextLeft_[nMAXTEXT_LEFT];`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L60) **field_declaration** `CUIControl* m_pControl_[nMAXCONTROL];`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L62) **field_declaration** `int m_nCurPage;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L63) **field_declaration** `int m_nHPSet;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L64) **field_declaration** `int m_nMPSet;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L65) **field_declaration** `int m_nSPSet;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L68) **field_declaration** `CBasicTextBox* CreateStaticControl(char* szConatrolKeyword, CD3DFontPar* pFont, int nAlign, const UIGUID& cID = NO_ID);`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L69) **field_declaration** `void SetLBox(int nIndex);`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L72) **field_declaration** `void SetTab(int nIndex);`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L74) **field_declaration** `BOOL CheckPotionTab(int nTab);`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L75) **field_declaration** `int GetPotionSettings(int nIndex);`

## Function list
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L73) `int GetCurPotionTab()` → [`GetCurPotionTab`](../../../../../symbols/e7.md#sym-e73de76090344c949c346cc8316b1df80436ef46)

### GetCurPotionTab — [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L73)

`int GetCurPotionTab()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L73) **return_statement** `return m_nCurPage;`

## Lexical fallback (review macro or parser coverage)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L23) `nMAXLBOX = 9,`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L24) `nMAXBUTTON = 2,`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L25) `nMAXBG = 1,`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L26) `nMAXPAGE = 2,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L27) `nMAXBAR = 3,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L28) `nMAXTEXT_MID = 4,`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L29) `nMAXTEXT_LEFT = 12,`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L30) `nMAXCONTROL = 3`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L35) `BUTTON_0 = ET_CONTROL_NEXT,`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L53) `CBasicLineBox* m_pLBox_[nMAXLBOX];`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L54) `CBasicTextButton* m_pButton_[nMAXBUTTON];`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L55) `CUIControl* m_pBG_[nMAXBG];`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L56) `CAutoPotionTray* m_pAutoPotionTray_[nMAXPAGE];`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L57) `CBasicProgressBar* m_pAutoPotionBar_[nMAXBAR];`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L58) `CBasicTextBox* m_pTextMid_[nMAXTEXT_MID];`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L59) `CBasicTextBox* m_pTextLeft_[nMAXTEXT_LEFT];`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L60) `CUIControl* m_pControl_[nMAXCONTROL];`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionPage.h#L68) `CBasicTextBox* CreateStaticControl(char* szConatrolKeyword, CD3DFontPar* pFont, int nAlign, const UIGUID& cID = NO_ID);`
