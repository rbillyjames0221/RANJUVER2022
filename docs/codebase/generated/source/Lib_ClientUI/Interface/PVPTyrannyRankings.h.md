# RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h

Source: [RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h)

- Encoding: `utf-8-sig`; lines: 71
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L11) `UIWindowEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UIWindowEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowEx.h)

## Types, fields, declarations, enumerators and macros
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L14) **class_specifier** `CMultiModeButton`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L15) **class_specifier** `CBasicTextButton`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L16) **class_specifier** `CPVPTyrannyRankingPage`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L17) **class_specifier** `CBasicTextBox`
- [L19–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L19-L71) **class_specifier** `CPVPTyrannyRankings`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L24) **enumerator** `TYRANNY_RANK_BUTTON_ALL = ET_CONTROL_NEXT`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L25) **enumerator** `TYRANNY_RANK_BUTTON_SG`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L26) **enumerator** `TYRANNY_RANK_BUTTON_MP`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L27) **enumerator** `TYRANNY_RANK_BUTTON_PHX`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L29) **enumerator** `TYRANNY_RANK_PAGE_ALL`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L30) **enumerator** `TYRANNY_RANK_PAGE_SG`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L31) **enumerator** `TYRANNY_RANK_PAGE_MP`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L32) **enumerator** `TYRANNY_RANK_PAGE_PHX`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L34) **enumerator** `TYRANNY_RANK_BUTTON_CLOSE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L39) **enumerator** `TYRANNY_RANK_ALL`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L40) **enumerator** `TYRANNY_RANK_SG`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L41) **enumerator** `TYRANNY_RANK_MP`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L42) **enumerator** `TYRANNY_RANK_PHX`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L43) **enumerator** `TYRANNY_RANK_SIZE`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L47) **declaration** `CPVPTyrannyRankings ();`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L48) **declaration** `virtual ~CPVPTyrannyRankings ();`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L51) **field_declaration** `void CreateSubControl ();`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L52) **field_declaration** `CMultiModeButton* CreateTabButton( const char* szButtonBox, const char* szButtonText, UIGUID ControlID );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L55) **field_declaration** `virtual void SetVisibleSingle ( BOOL bVisible );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L56) **field_declaration** `virtual void TranslateUIMessage ( UIGUID cID, DWORD dwMsg );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L57) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L59) **field_declaration** `CMultiModeButton* m_pButtonRank[TYRANNY_RANK_SIZE];`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L60) **field_declaration** `CPVPTyrannyRankingPage* m_pPageRanking[TYRANNY_RANK_SIZE];`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L61) **field_declaration** `CBasicTextButton* m_pButtonClose;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L62) **field_declaration** `CBasicTextBox* m_pInfoExit;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L63) **field_declaration** `float m_fUpdateTime;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L66) **field_declaration** `int m_nPage;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L69) **field_declaration** `void SetVisiblePage( int nPage );`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L70) **field_declaration** `void UpdateRankings();`

## Lexical fallback (review macro or parser coverage)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L24) `TYRANNY_RANK_BUTTON_ALL = ET_CONTROL_NEXT,`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L52) `CMultiModeButton* CreateTabButton( const char* szButtonBox, const char* szButtonText, UIGUID ControlID );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L59) `CMultiModeButton* m_pButtonRank[TYRANNY_RANK_SIZE];`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L60) `CPVPTyrannyRankingPage* m_pPageRanking[TYRANNY_RANK_SIZE];`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L61) `CBasicTextButton* m_pButtonClose;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h#L62) `CBasicTextBox* m_pInfoExit;`
