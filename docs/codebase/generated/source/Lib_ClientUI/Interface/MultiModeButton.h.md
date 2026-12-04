# RanSource/Lib_ClientUI/Interface/MultiModeButton.h

Source: [RanSource/Lib_ClientUI/Interface/MultiModeButton.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h)

- Encoding: `utf-8-sig`; lines: 91
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L11) `UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)

## Types, fields, declarations, enumerators and macros
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L14) **class_specifier** `CBasicTextBox`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L15) **class_specifier** `CMultiModeButtonImage`
- [L17–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L17-L91) **class_specifier** `CMultiModeButton`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L20) **field_declaration** `static const float fBUTTON_CLICK;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L23) **declaration** `CMultiModeButton();`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L24) **declaration** `virtual ~CMultiModeButton();`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L27) **field_declaration** `CBasicTextBox* m_pTextBox;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L28) **field_declaration** `CUIControl* m_pImageBase;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L29) **field_declaration** `CUIControl* m_pImageFlip;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L30) **field_declaration** `CUIControl* m_pImageHold;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L31) **field_declaration** `CUIControl* m_pImageOver;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L32) **field_declaration** `CMultiModeButtonImage* m_pImageBaseMulti;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L33) **field_declaration** `CMultiModeButtonImage* m_pImageFlipMulti;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L34) **field_declaration** `CMultiModeButtonImage* m_pImageHoldMulti;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L35) **field_declaration** `CMultiModeButtonImage* m_pImageOverMulti;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L38) **field_declaration** `BOOL m_bActionFlip;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L39) **field_declaration** `BOOL m_bActionHold;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L40) **field_declaration** `BOOL m_bActionOver;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L43) **field_declaration** `BOOL m_bUseActionFlip;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L44) **field_declaration** `BOOL m_bUseActionDown;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L45) **field_declaration** `BOOL m_bUseGlobalAction;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L46) **field_declaration** `BYTE m_KeyCode;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L47) **field_declaration** `BYTE m_KeyCodeEx;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L48) **field_declaration** `DWORD m_dwTextColorFlip;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L49) **field_declaration** `DWORD m_dwTextColorHold;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L50) **field_declaration** `DWORD m_dwTextColorOver;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L53) **field_declaration** `void CreateImageBase( const char* szControl );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L54) **field_declaration** `void CreateImageFlip( const char* szControl );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L55) **field_declaration** `void CreateImageHold( const char* szControl );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L56) **field_declaration** `void CreateImageOver( const char* szControl );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L58) **field_declaration** `void CreateImageBaseMulti ( const char* szControl, const char* szLeft, const char* szCenter, const char* szRight );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L59) **field_declaration** `void CreateImageFlipMulti ( const char* szControl, const char* szLeft, const char* szCenter, const char* szRight );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L60) **field_declaration** `void CreateImageHoldMulti ( const char* szControl, const char* szLeft, const char* szCenter, const char* szRight );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L61) **field_declaration** `void CreateImageOverMulti ( const char* szControl, const char* szLeft, const char* szCenter, const char* szRight );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L63) **field_declaration** `void CreateTextBox( const char* szControl, int nTextSize, int nTextAlign, DWORD dwFlags=0L );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L64) **field_declaration** `void AlignToControl( const char* szControl );`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L65) **field_declaration** `void SetTextColor( DWORD dwFlip, DWORD dwHold, DWORD dwOver );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L66) **field_declaration** `void SetOneLineText ( CString strTemp, DWORD dwColor );`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L81) **field_declaration** `virtual void DoImageFlip( BOOL bSHOW );`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L82) **field_declaration** `virtual void DoImageHold( BOOL bSHOW );`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L83) **field_declaration** `virtual void DoImageOver( BOOL bSHOW );`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L84) **field_declaration** `virtual void DoImageDown( BOOL bSHOW );`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L87) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L90) **field_declaration** `void TranslateMouseMessage ( DWORD dwMsg );`

## Function list
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L68) `void SetUseActionFlip( BOOL bUse )` → [`SetUseActionFlip`](../../../symbols/0e.md#sym-0ec9a11244f5598052dd3c9e10b5c7746a79543f)
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L69) `BOOL IsUseActionFlip()` → [`IsUseActionFlip`](../../../symbols/63.md#sym-63e5f64da1b9611410640ffb239e49b068e64796)
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L71) `void SetUseActionDown( BOOL bUse )` → [`SetUseActionDown`](../../../symbols/0b.md#sym-0b1ce4863f0ed8430c5be96bbc92cf67f89c916b)
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L72) `BOOL IsUseActionDown()` → [`IsUseActionDown`](../../../symbols/0f.md#sym-0f5121721d634b139978855c8c39e0752c38555b)
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L74) `void SetUseGlobalAction( BOOL bUseGlobalAction )` → [`SetUseGlobalAction`](../../../symbols/2f.md#sym-2f50bcdebb45ee071e993c2cd311d9f7c2657961)
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L75) `BOOL IsUseGlobalAction()` → [`IsUseGlobalAction`](../../../symbols/ef.md#sym-ef013e4aefd1916b1dc28d8850cdb830304e016f)
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L77-L78) `void SetShortcutKey ( BYTE nKeyCode, BYTE nKeyCodeEx = NULL )` → [`SetShortcutKey`](../../../symbols/25.md#sym-2507ae4d651d7429cecb489beab0b0dc5baf2b83)

### SetUseActionFlip — [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L68)

`void SetUseActionFlip( BOOL bUse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L68) **assignment_expression** `m_bUseActionFlip = bUse`

### IsUseActionFlip — [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L69)

`BOOL IsUseActionFlip()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L69) **return_statement** `return m_bUseActionFlip;`

### SetUseActionDown — [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L71)

`void SetUseActionDown( BOOL bUse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L71) **assignment_expression** `m_bUseActionDown = bUse`

### IsUseActionDown — [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L72)

`BOOL IsUseActionDown()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L72) **return_statement** `return m_bUseActionDown;`

### SetUseGlobalAction — [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L74)

`void SetUseGlobalAction( BOOL bUseGlobalAction )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L74) **assignment_expression** `m_bUseGlobalAction = bUseGlobalAction`

### IsUseGlobalAction — [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L75)

`BOOL IsUseGlobalAction()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L75) **return_statement** `return m_bUseGlobalAction;`

### SetShortcutKey — [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L77-L78)

`void SetShortcutKey ( BYTE nKeyCode, BYTE nKeyCodeEx = NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L78) **assignment_expression** `m_KeyCode = nKeyCode`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L78) **assignment_expression** `m_KeyCodeEx = nKeyCodeEx`

## Lexical fallback (review macro or parser coverage)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L27) `CBasicTextBox* m_pTextBox;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L28) `CUIControl* m_pImageBase;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L29) `CUIControl* m_pImageFlip;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L30) `CUIControl* m_pImageHold;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L31) `CUIControl* m_pImageOver;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L32) `CMultiModeButtonImage* m_pImageBaseMulti;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L33) `CMultiModeButtonImage* m_pImageFlipMulti;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L34) `CMultiModeButtonImage* m_pImageHoldMulti;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L35) `CMultiModeButtonImage* m_pImageOverMulti;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L53) `void CreateImageBase( const char* szControl );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L54) `void CreateImageFlip( const char* szControl );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L55) `void CreateImageHold( const char* szControl );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L56) `void CreateImageOver( const char* szControl );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L58) `void CreateImageBaseMulti ( const char* szControl, const char* szLeft, const char* szCenter, const char* szRight );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L59) `void CreateImageFlipMulti ( const char* szControl, const char* szLeft, const char* szCenter, const char* szRight );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L60) `void CreateImageHoldMulti ( const char* szControl, const char* szLeft, const char* szCenter, const char* szRight );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L61) `void CreateImageOverMulti ( const char* szControl, const char* szLeft, const char* szCenter, const char* szRight );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L63) `void CreateTextBox( const char* szControl, int nTextSize, int nTextAlign, DWORD dwFlags=0L );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L64) `void AlignToControl( const char* szControl );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h#L77) `void SetShortcutKey ( BYTE nKeyCode, BYTE nKeyCodeEx = NULL )`
