# RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h

Source: [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h)

- Encoding: `utf-8-sig`; lines: 70
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L11) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)

## Types, fields, declarations, enumerators and macros
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L14) **class_specifier** `CPVPCaptureTheFlagRankingPageSlot`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L15) **class_specifier** `CBasicScrollBarEx`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L16) **class_specifier** `CBasicTextBox`
- [L18–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L18-L70) **class_specifier** `CPVPCaptureTheFlagRankingPage`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L23) **enumerator** `CAPTURE_THE_FLAG_RANKING_PAGE_SCROLLBAR = NO_ID + 1`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L28) **enumerator** `CAPTURE_THE_FLAG_RANKING_PAGE_MAX_SLOT = 10`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L32) **declaration** `CPVPCaptureTheFlagRankingPage ();`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L33) **declaration** `virtual ~CPVPCaptureTheFlagRankingPage ();`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L36) **field_declaration** `void CreateSubControl ( int nType );`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L37) **field_declaration** `CBasicTextBox* CreateUITextBox( const char* szControl, CD3DFontPar* pFont, int nTextAlign );`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L40) **field_declaration** `CBasicTextBox* m_pTextRank;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L41) **field_declaration** `CBasicTextBox* m_pTextResult;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L42) **field_declaration** `CBasicTextBox* m_pTextTeam;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L43) **field_declaration** `CBasicTextBox* m_pTextSchool;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L44) **field_declaration** `CBasicTextBox* m_pTextClass;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L45) **field_declaration** `CBasicTextBox* m_pTextName;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L46) **field_declaration** `CBasicTextBox* m_pTextFlag;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L47) **field_declaration** `CBasicTextBox* m_pTextKill;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L48) **field_declaration** `CBasicTextBox* m_pTextDeath;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L49) **field_declaration** `CBasicTextBox* m_pTextResu;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L50) **field_declaration** `CBasicTextBox* m_pTextHeal;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L51) **field_declaration** `CBasicTextBox* m_pTextScore;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L52) **field_declaration** `CBasicTextBox* m_pTextPoint;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L54) **field_declaration** `CPVPCaptureTheFlagRankingPageSlot* m_pSlotRank[CAPTURE_THE_FLAG_RANKING_PAGE_MAX_SLOT];`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L55) **field_declaration** `CPVPCaptureTheFlagRankingPageSlot* m_pSlotRankSelf;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L56) **field_declaration** `CBasicScrollBarEx* m_pScrollBar;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L59) **field_declaration** `int m_nType;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L60) **field_declaration** `int m_nStart;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L61) **field_declaration** `int m_nTotal;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L64) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L67) **field_declaration** `void RefreshRanking();`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L68) **field_declaration** `void RenderView();`

## Global, member initializer and inline expression evidence
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L23) **binary_expression** `NO_ID + 1`

## Lexical fallback (review macro or parser coverage)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L28) `CAPTURE_THE_FLAG_RANKING_PAGE_MAX_SLOT = 10,`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L37) `CBasicTextBox* CreateUITextBox( const char* szControl, CD3DFontPar* pFont, int nTextAlign );`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L40) `CBasicTextBox* m_pTextRank;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L41) `CBasicTextBox* m_pTextResult;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L42) `CBasicTextBox* m_pTextTeam;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L43) `CBasicTextBox* m_pTextSchool;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L44) `CBasicTextBox* m_pTextClass;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L45) `CBasicTextBox* m_pTextName;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L46) `CBasicTextBox* m_pTextFlag;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L47) `CBasicTextBox* m_pTextKill;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L48) `CBasicTextBox* m_pTextDeath;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L49) `CBasicTextBox* m_pTextResu;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L50) `CBasicTextBox* m_pTextHeal;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L51) `CBasicTextBox* m_pTextScore;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L52) `CBasicTextBox* m_pTextPoint;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L54) `CPVPCaptureTheFlagRankingPageSlot* m_pSlotRank[CAPTURE_THE_FLAG_RANKING_PAGE_MAX_SLOT];`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L55) `CPVPCaptureTheFlagRankingPageSlot* m_pSlotRankSelf;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h#L56) `CBasicScrollBarEx* m_pScrollBar;`
