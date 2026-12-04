# RanSource/BugTrap/Splitter.h

Source: [RanSource/BugTrap/Splitter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h)

- Encoding: `utf-8-sig`; lines: 150
- Parsed function definitions: 5; syntax errors: 1
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L18–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L18-L109) **class_specifier** `CSplitter`
- [L22–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L22-L28) **enum_specifier** `SPLITTER_DIRECTION`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L25) **enumerator** `SD_VERTICAL = 0`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L27) **enumerator** `SD_HORIZONTAL = 1`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L33) **enumerator** `NUM_PANELS = 2`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L37) **declaration** `CSplitter(SPLITTER_DIRECTION eDirection = SD_VERTICAL, bool bProportionalMode = false);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L39) **field_declaration** `void Attach(HWND hwnd);`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L41) **field_declaration** `void Detach(void);`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L43) **field_declaration** `SPLITTER_DIRECTION GetDirection(void) const;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L45) **field_declaration** `void SetDirection(SPLITTER_DIRECTION eDirection);`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L47) **field_declaration** `HWND GetPanel(int iPanel) const;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L49) **field_declaration** `BOOL SetPanel(int iPanel, HWND hwndPanel);`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L51) **field_declaration** `void UpdateLayout(void);`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L53) **field_declaration** `void ResetSplitterPos(void);`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L55) **field_declaration** `void SetSplitterPos(int nSplitterPos);`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L57) **field_declaration** `int GetSplitterPos(void) const;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L59) **field_declaration** `void SetProportionalMode(bool bProportionalMode);`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L61) **field_declaration** `bool GetProportionalMode(void) const;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L65) **declaration** `CSplitter(const CSplitter& rSplitter);`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L67) **field_declaration** `CSplitter& operator=(const CSplitter& rSplitter);`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L69) **field_declaration** `static LRESULT CALLBACK SplitterWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam);`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L71) **field_declaration** `void DrawSplitter(HDC hdc) const;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L73) **field_declaration** `void DrawSplitterBar(HDC hdc) const;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L75) **field_declaration** `BOOL DrawPanel(HDC hdc, int iPanel) const;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L77) **field_declaration** `BOOL HitTest(const POINT& point) const;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L79) **field_declaration** `BOOL HitTest(int x, int y) const;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L81) **field_declaration** `void GetSplitterBarRect(RECT& rect) const;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L83) **field_declaration** `BOOL CalcPanelRect(int iPanel, RECT& rect, bool bShrinkRect) const;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L85) **field_declaration** `void ResizeSplitter(int nSplitterSize);`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L87) **field_declaration** `void ClearSplitterPos(void);`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L89) **field_declaration** `void ClearPanels(void);`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L91) **field_declaration** `int CalcSplitterSize(void) const;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L94) **field_declaration** `HWND m_hwnd;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L96) **field_declaration** `WNDPROC m_pfnOldSplitterWndProc;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L98) **field_declaration** `SPLITTER_DIRECTION m_eDirection;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L100) **field_declaration** `int m_nSplitterPos;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L102) **field_declaration** `int m_nIdealPos;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L104) **field_declaration** `int m_nSplitterSize;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L106) **field_declaration** `bool m_bProportionalMode;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L108) **field_declaration** `HWND m_arrPanels[NUM_PANELS];`

## Function list
- [L114–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L114-L117) `inline CSplitter::SPLITTER_DIRECTION CSplitter::GetDirection(void) const` → [`GetDirection`](../../symbols/4c.md#sym-4c0ec15a33f6dc959c568b44e3c5c8445bc0748f)
- [L123–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L123-L126) `inline HWND CSplitter::GetPanel(int iPanel) const` → [`GetPanel`](../../symbols/2d.md#sym-2db16074781f4198ce77350d58913af756fc4aec)
- [L131–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L131-L134) `inline int CSplitter::GetSplitterPos(void) const` → [`GetSplitterPos`](../../symbols/d9.md#sym-d9ea2b76805b62c2adfe3c0ee93a31ec2193d7fb)
- [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L139-L142) `inline void CSplitter::SetProportionalMode(bool bProportionalMode)` → [`SetProportionalMode`](../../symbols/10.md#sym-10e61369b9735edea1d426f5191b7e0bad607e4a)
- [L147–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L147-L150) `inline bool CSplitter::GetProportionalMode(void) const` → [`GetProportionalMode`](../../symbols/b8.md#sym-b86ea577261115250dc107fb050171b744f2ece5)

### CSplitter::GetDirection — [L114–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L114-L117)

`inline CSplitter::SPLITTER_DIRECTION CSplitter::GetDirection(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L116) **return_statement** `return m_eDirection;`

### CSplitter::GetPanel — [L123–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L123-L126)

`inline HWND CSplitter::GetPanel(int iPanel) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L125) **binary_expression** `iPanel < NUM_PANELS`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L125) **binary_expression** `iPanel >= 0`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L125) **binary_expression** `iPanel >= 0 && iPanel < NUM_PANELS`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L125) **conditional_expression** `iPanel >= 0 && iPanel < NUM_PANELS ? m_arrPanels[iPanel] : NULL`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L125) **return_statement** `return (iPanel >= 0 && iPanel < NUM_PANELS ? m_arrPanels[iPanel] : NULL);`

### CSplitter::GetSplitterPos — [L131–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L131-L134)

`inline int CSplitter::GetSplitterPos(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L133) **return_statement** `return m_nSplitterPos;`

### CSplitter::SetProportionalMode — [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L139-L142)

`inline void CSplitter::SetProportionalMode(bool bProportionalMode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L141) **assignment_expression** `m_bProportionalMode = bProportionalMode`

### CSplitter::GetProportionalMode — [L147–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L147-L150)

`inline bool CSplitter::GetProportionalMode(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L149) **return_statement** `return m_bProportionalMode;`

## Lexical fallback (review macro or parser coverage)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L25) `SD_VERTICAL = 0,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L27) `SD_HORIZONTAL = 1,`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L33) `NUM_PANELS = 2`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L37) `CSplitter(SPLITTER_DIRECTION eDirection = SD_VERTICAL, bool bProportionalMode = false);`

## Parser issue locations
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h#L69) ERROR
