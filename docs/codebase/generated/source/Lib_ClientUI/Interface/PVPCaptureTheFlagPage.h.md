# RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h

Source: [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h)

- Encoding: `utf-8-sig`; lines: 52
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L2) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)

## Types, fields, declarations, enumerators and macros
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L5) **class_specifier** `CBasicTextBox`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L6) **class_specifier** `CBasicLineBox`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L7) **class_specifier** `CD3DFontPar`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L9) **class_specifier** `CPVPCaptureTheFlagPageBattle`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L10) **class_specifier** `CPVPCaptureTheFlagPageHistory`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L12) **declaration** `const DWORD UIMSG_CAPTURE_THE_FLAG_PAGE_BUTTON_CLOSE = UIMSG_USER1;`
- [L14–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L14-L52) **class_specifier** `CPVPCaptureTheFlagPage`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L19) **enumerator** `CAPTURE_THE_FLAG_PAGE_INFO_BATTLE = NO_ID + 1`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L20) **enumerator** `CAPTURE_THE_FLAG_PAGE_INFO_HISTORY`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L25) **declaration** `CPVPCaptureTheFlagPage ();`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L26) **declaration** `virtual ~CPVPCaptureTheFlagPage ();`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L29) **field_declaration** `void CreateSubControl ();`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L30) **field_declaration** `CBasicTextBox* CreateUITextBox( const char* szControl, CD3DFontPar* pFont, int nTextAlign );`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L31) **field_declaration** `CBasicLineBox* CreateUILineBoxQuestList( char* szBaseControl );`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L32) **field_declaration** `CBasicLineBox* CreateUILineBoxWhiteNoBody( char* szBaseControl );`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L33) **field_declaration** `CUIControl* CreateUIControl( const char* szControl );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L36) **field_declaration** `CBasicTextBox* m_pTextMapName;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L37) **field_declaration** `CBasicTextBox* m_pTextInfoTarget;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L38) **field_declaration** `CBasicTextBox* m_pTextInfoDetail;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L39) **field_declaration** `CBasicTextBox* m_pTextInfoReward;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L41) **field_declaration** `CPVPCaptureTheFlagPageBattle* m_pInfoBattle;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L42) **field_declaration** `CPVPCaptureTheFlagPageHistory* m_pInfoHistory;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L45) **field_declaration** `float m_fUpdateTime;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L48) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L49) **field_declaration** `virtual void TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L51) **field_declaration** `void UpdateInfo();`

## Global, member initializer and inline expression evidence
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L12) **init_declarator** `UIMSG_CAPTURE_THE_FLAG_PAGE_BUTTON_CLOSE = UIMSG_USER1`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L19) **binary_expression** `NO_ID + 1`

## Lexical fallback (review macro or parser coverage)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L30) `CBasicTextBox* CreateUITextBox( const char* szControl, CD3DFontPar* pFont, int nTextAlign );`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L31) `CBasicLineBox* CreateUILineBoxQuestList( char* szBaseControl );`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L32) `CBasicLineBox* CreateUILineBoxWhiteNoBody( char* szBaseControl );`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L33) `CUIControl* CreateUIControl( const char* szControl );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L36) `CBasicTextBox* m_pTextMapName;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L37) `CBasicTextBox* m_pTextInfoTarget;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L38) `CBasicTextBox* m_pTextInfoDetail;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L39) `CBasicTextBox* m_pTextInfoReward;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L41) `CPVPCaptureTheFlagPageBattle* m_pInfoBattle;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h#L42) `CPVPCaptureTheFlagPageHistory* m_pInfoHistory;`
