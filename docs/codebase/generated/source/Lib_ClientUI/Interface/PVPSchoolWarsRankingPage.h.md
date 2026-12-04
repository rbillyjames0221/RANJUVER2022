# RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h

Source: [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h)

- Encoding: `utf-8-sig`; lines: 58
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L2) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)

## Types, fields, declarations, enumerators and macros
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L5) **class_specifier** `CPVPSchoolWarsRankingPageSlot`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L6) **class_specifier** `CBasicScrollBarEx`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L7) **class_specifier** `CBasicTextBox`
- [L9–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L9-L58) **class_specifier** `CPVPSchoolWarsRankingPage`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L14) **enumerator** `SCHOOLWARS_RANKING_PAGE_SCROLLBAR = NO_ID + 1`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L19) **enumerator** `SCHOOLWARS_RANKING_PAGE_MAX_SLOT = 10`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L23) **declaration** `CPVPSchoolWarsRankingPage ();`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L24) **declaration** `virtual ~CPVPSchoolWarsRankingPage ();`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L27) **field_declaration** `void CreateSubControl ( int nType );`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L28) **field_declaration** `CBasicTextBox* CreateUITextBox( const char* szControl, CD3DFontPar* pFont, int nTextAlign );`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L31) **field_declaration** `CBasicTextBox* m_pTextRank;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L32) **field_declaration** `CBasicTextBox* m_pTextSchool;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L33) **field_declaration** `CBasicTextBox* m_pTextClass;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L34) **field_declaration** `CBasicTextBox* m_pTextName;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L35) **field_declaration** `CBasicTextBox* m_pTextKill;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L36) **field_declaration** `CBasicTextBox* m_pTextDeath;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L37) **field_declaration** `CBasicTextBox* m_pTextResu;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L38) **field_declaration** `CBasicTextBox* m_pTextHeal;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L39) **field_declaration** `CBasicTextBox* m_pTextScore;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L40) **field_declaration** `CBasicTextBox* m_pTextPoint;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L42) **field_declaration** `CPVPSchoolWarsRankingPageSlot* m_pSlotRank[SCHOOLWARS_RANKING_PAGE_MAX_SLOT];`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L43) **field_declaration** `CPVPSchoolWarsRankingPageSlot* m_pSlotRankSelf;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L44) **field_declaration** `CBasicScrollBarEx* m_pScrollBar;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L47) **field_declaration** `int m_nType;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L48) **field_declaration** `int m_nStart;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L49) **field_declaration** `int m_nTotal;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L52) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L55) **field_declaration** `void RefreshRanking();`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L56) **field_declaration** `void RenderView();`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L14) **binary_expression** `NO_ID + 1`

## Lexical fallback (review macro or parser coverage)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L19) `SCHOOLWARS_RANKING_PAGE_MAX_SLOT = 10,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L28) `CBasicTextBox* CreateUITextBox( const char* szControl, CD3DFontPar* pFont, int nTextAlign );`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L31) `CBasicTextBox* m_pTextRank;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L32) `CBasicTextBox* m_pTextSchool;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L33) `CBasicTextBox* m_pTextClass;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L34) `CBasicTextBox* m_pTextName;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L35) `CBasicTextBox* m_pTextKill;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L36) `CBasicTextBox* m_pTextDeath;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L37) `CBasicTextBox* m_pTextResu;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L38) `CBasicTextBox* m_pTextHeal;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L39) `CBasicTextBox* m_pTextScore;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L40) `CBasicTextBox* m_pTextPoint;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L42) `CPVPSchoolWarsRankingPageSlot* m_pSlotRank[SCHOOLWARS_RANKING_PAGE_MAX_SLOT];`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L43) `CPVPSchoolWarsRankingPageSlot* m_pSlotRankSelf;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h#L44) `CBasicScrollBarEx* m_pScrollBar;`
