# RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h

Source: [RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h)

- Encoding: `cp949`; lines: 91
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L12) `./UIModal.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UIModal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIModal.h)

## Types, fields, declarations, enumerators and macros
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L15) **class_specifier** `CBasicTextBox`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L16) **class_specifier** `CBasicTextButton`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L17) **class_specifier** `CBasicButton`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L19) **class_specifier** `CUIEditBoxMan`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L20) **class_specifier** `CBasicLineBox`
- [L21–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L21-L91) **class_specifier** `CPrivateMarketSellWindow`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L24) **field_declaration** `static const char BLANK_SYMBOL;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L29) **enumerator** `PRIVATE_MARKET_SELL_WINDOW_MONEY_EDIT = ET_CONTROL_NEXT`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L30) **enumerator** `PRIVATE_MARKET_SELL_WINDOW_ITEMCOUNT_EDIT`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L31) **enumerator** `PRIVATE_MARKET_SELL_WINDOW_OK`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L32) **enumerator** `PRIVATE_MARKET_SELL_WINDOW_CANCEL`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L36) **declaration** `CPrivateMarketSellWindow ();`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L37) **declaration** `virtual ~CPrivateMarketSellWindow ();`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L40) **field_declaration** `void CreateBaseModal ( char* szWindowKeyword );`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L41) **field_declaration** `void CreateSubControl ();`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L44) **field_declaration** `const DWORD GetItemCount ();`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L45) **field_declaration** `const LONGLONG GetItemCost ();`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L48) **field_declaration** `CUIControl* CreateControl ( char* szControl );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L49) **field_declaration** `CBasicTextButton* CreateTextButton ( char* szButton, UIGUID ControlID , char* szText );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L56) **field_declaration** `void ResetAll ();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L59) **field_declaration** `void SetType ( const bool bCOUNTABLE );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L62) **field_declaration** `void GetItemIndex ( WORD& wPosX, WORD& wPosY );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L63) **field_declaration** `void SetItemIndex ( const WORD wPosX, const WORD wPosY );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L66) **field_declaration** `virtual void SetVisibleSingle ( BOOL bVisible );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L69) **field_declaration** `CBasicTextBox* CreateStaticControl ( char* szControlKeyword, CD3DFontPar* pFont );`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L70) **field_declaration** `CBasicButton* CreateFlipButton ( char* szButton, char* szButtonFlip, UIGUID ControlID );`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L73) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L74) **field_declaration** `virtual void TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L77) **field_declaration** `void ResizeControl ( char* szWindowKeyword );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L80) **field_declaration** `CBasicLineBox* m_pItemCountLineBox;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L81) **field_declaration** `CBasicTextBox* m_pItemCountStatic;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L83) **field_declaration** `CBasicTextBox* m_pTextBox;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L84) **field_declaration** `CUIEditBoxMan* m_pEditBoxMan;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L87) **field_declaration** `bool m_bCOUNTABLE;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L89) **field_declaration** `WORD m_wPosX;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L90) **field_declaration** `WORD m_wPosY;`

## Lexical fallback (review macro or parser coverage)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L29) `PRIVATE_MARKET_SELL_WINDOW_MONEY_EDIT = ET_CONTROL_NEXT,`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L40) `void CreateBaseModal ( char* szWindowKeyword );`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L48) `CUIControl* CreateControl ( char* szControl );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L49) `CBasicTextButton* CreateTextButton ( char* szButton, UIGUID ControlID , char* szText );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L69) `CBasicTextBox* CreateStaticControl ( char* szControlKeyword, CD3DFontPar* pFont );`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L70) `CBasicButton* CreateFlipButton ( char* szButton, char* szButtonFlip, UIGUID ControlID );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L77) `void ResizeControl ( char* szWindowKeyword );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L80) `CBasicLineBox* m_pItemCountLineBox;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L81) `CBasicTextBox* m_pItemCountStatic;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L83) `CBasicTextBox* m_pTextBox;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h#L84) `CUIEditBoxMan* m_pEditBoxMan;`
