# RanSource/BugTrap/HyperLink.cpp

Source: [RanSource/BugTrap/HyperLink.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp)

- Encoding: `utf-8-sig`; lines: 379
- Parsed function definitions: 11; syntax errors: 1
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L16) `HyperLink.h` — relative-exact: [RanSource/BugTrap/HyperLink.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L17) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L18) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)

## Types, fields, declarations, enumerators and macros
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L21-L22) **preproc_def** `#define new DEBUG_NEW`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L24) **declaration** `const COLORREF CHyperLink::m_rgbBlueColor = RGB(0x00, 0x00, 0xDD);`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L25) **declaration** `const COLORREF CHyperLink::m_rgbRedColor = RGB(0xDD, 0x00, 0x00);`

## Conditional compilation and directives
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L20) `#ifdef _DEBUG`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L21) `#define new DEBUG_NEW`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L22) `#endif`

## Function list
- [L27–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L27-L34) `CHyperLink::CHyperLink(void)` → [`CHyperLink`](../../symbols/bc.md#sym-bcb60af2a3948fc7d14f134506121ede20154a8b)
- [L39–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L39-L45) `void CHyperLink::SetLinkURL(PCTSTR pszLinkURL)` → [`SetLinkURL`](../../symbols/b7.md#sym-b79886c673eed2beca027f4f6eca6d9c13b63b15)
- [L51–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L51-L56) `BOOL CHyperLink::HitTest(const POINT& point) const` → [`HitTest`](../../symbols/05.md#sym-05b3b8af3c7b0dc8e5023ef55fd8d6d7e1ea2ea8)
- [L63–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L63-L69) `BOOL CHyperLink::HitTest(int x, int y) const` → [`HitTest`](../../symbols/05.md#sym-05b3b8af3c7b0dc8e5023ef55fd8d6d7e1ea2ea8)
- [L74–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L74-L102) `void CHyperLink::DrawHyperLink(HDC hdc) const` → [`DrawHyperLink`](../../symbols/0a.md#sym-0acf5b49f305d71f7b834af3de227e36894cc81a)
- [L104–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L104-L122) `void CHyperLink::DoAction(void) const` → [`DoAction`](../../symbols/2d.md#sym-2daadc8542f476242a2933177d16491115eeacce)
- [L130–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L130-L323) `LRESULT CALLBACK CHyperLink::HyperLinkWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`HyperLinkWndProc`](../../symbols/47.md#sym-47db6ef81042493d5784de186450e20adc14afc0)
- [L328–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L328-L337) `void CHyperLink::Attach(HWND hwnd)` → [`Attach`](../../symbols/1a.md#sym-1afff0157ce3602cca97d4aee826ff3bb0a1d284)
- [L339–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L339-L349) `void CHyperLink::Detach(void)` → [`Detach`](../../symbols/3a.md#sym-3a095fef14a405d511c23851e4cbef7c3d327c1e)
- [L354–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L354-L367) `void CHyperLink::GetHyperLinkSize(SIZE& size) const` → [`GetHyperLinkSize`](../../symbols/82.md#sym-82353b667468556b07358c8c2470cf1edff2cdf1)
- [L372–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L372-L379) `void CHyperLink::GetHyperLinkRect(RECT& rect) const` → [`GetHyperLinkRect`](../../symbols/90.md#sym-90ab8120a56fd94ad2cf2f4d7f784b36fc9f4edc)

### CHyperLink::CHyperLink — [L27–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L27-L34)

`CHyperLink::CHyperLink(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L29) **assignment_expression** `m_rgbCurrentColor = m_rgbBlueColor`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L30) **assignment_expression** `*m_szLinkURL = _T("<string>")`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L30) **call_expression** `_T("<string>")`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L31) **assignment_expression** `m_hwnd = NULL`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L32) **assignment_expression** `m_pfnOldHyperLinkWndProc = NULL`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L33) **assignment_expression** `m_nPrevDefButtonID = -1`

### CHyperLink::SetLinkURL — [L39–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L39-L45)

`void CHyperLink::SetLinkURL(PCTSTR pszLinkURL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L41) **if_statement** `if (pszLinkURL)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L42) **call_expression** `_tcscpy_s(m_szLinkURL, countof(m_szLinkURL), pszLinkURL)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L42) **call_expression** `countof(m_szLinkURL)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L44) **assignment_expression** `*m_szLinkURL = _T("<string>")`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L44) **call_expression** `_T("<string>")`

### CHyperLink::HitTest — [L51–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L51-L56)

`BOOL CHyperLink::HitTest(const POINT& point) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L54) **call_expression** `GetHyperLinkRect(rect)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L55) **call_expression** `PtInRect(&rect, point)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L55) **return_statement** `return PtInRect(&rect, point);`

### CHyperLink::HitTest — [L63–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L63-L69)

`BOOL CHyperLink::HitTest(int x, int y) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L66) **assignment_expression** `point.x = x`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L67) **assignment_expression** `point.y = y`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L68) **call_expression** `HitTest(point)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L68) **return_statement** `return HitTest(point);`

### CHyperLink::DrawHyperLink — [L74–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L74-L102)

`void CHyperLink::DrawHyperLink(HDC hdc) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L77) **call_expression** `GetWindowText(m_hwnd, szLinkText, countof(szLinkText))`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L77) **call_expression** `countof(szLinkText)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L78) **call_expression** `GetSysColor(COLOR_BTNFACE)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L78) **call_expression** `SetBkColor(hdc, GetSysColor(COLOR_BTNFACE))`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L79) **binary_expression** `g_pResManager != NULL`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L79) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L80) **call_expression** `SelectFont(hdc, g_pResManager->m_hUnderlinedFont)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L80) **conditional_expression** `g_pResManager->m_hUnderlinedFont ? SelectFont(hdc, g_pResManager->m_hUnderlinedFont) : NULL`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L80) **init_declarator** `hOldFont = g_pResManager->m_hUnderlinedFont ? SelectFont(hdc, g_pResManager->m_hUnderlinedFont) : NULL`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L81) **call_expression** `GetParent(m_hwnd)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L81) **init_declarator** `hwndParent = GetParent(m_hwnd)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L82) **call_expression** `FORWARD_WM_CTLCOLORSTATIC(hwndParent, hdc, m_hwnd, SendMessage)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L82) **conditional_expression** `hwndParent ? FORWARD_WM_CTLCOLORSTATIC(hwndParent, hdc, m_hwnd, SendMessage) : NULL`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L82) **init_declarator** `hBrush = hwndParent ? FORWARD_WM_CTLCOLORSTATIC(hwndParent, hdc, m_hwnd, SendMessage) : NULL`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L83) **if_statement** `if (! hBrush)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L83) **unary_expression** `! hBrush`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L84) **assignment_expression** `hBrush = g_pResManager->m_hbrButtonFaceBrush`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L85) **if_statement** `if (hBrush)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L88) **call_expression** `GetClientRect(m_hwnd, &rcClient)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L89) **call_expression** `FillRect(hdc, &rcClient, hBrush)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L91) **call_expression** `SetTextColor(hdc, m_rgbCurrentColor)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L92) **call_expression** `TextOut(hdc, 1, 1, szLinkText, (int)_tcslen(szLinkText))`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L92) **call_expression** `_tcslen(szLinkText)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L92) **cast_expression** `(int)_tcslen(szLinkText)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L93) **call_expression** `GetSysColor(COLOR_BTNTEXT)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L93) **call_expression** `SetTextColor(hdc, GetSysColor(COLOR_BTNTEXT))`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L94) **if_statement** `if (hOldFont)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L95) **call_expression** `SelectFont(hdc, hOldFont)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L96) **binary_expression** `GetFocus() == m_hwnd`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L96) **call_expression** `GetFocus()`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L96) **if_statement** `if (GetFocus() == m_hwnd)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L99) **call_expression** `GetHyperLinkRect(rect)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L100) **call_expression** `DrawFocusRect(hdc, &rect)`

### CHyperLink::DoAction — [L104–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L104-L122)

`void CHyperLink::DoAction(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L106) **if_statement** `if (*m_szLinkURL)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L108) **binary_expression** `g_pResManager != NULL`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L108) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L109) **if_statement** `if (g_pResManager->m_hAppStartingCursor)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L110) **call_expression** `SetCursor(g_pResManager->m_hAppStartingCursor)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L111) **call_expression** `ShellExecute(NULL, _T("<string>"), m_szLinkURL, NULL, NULL, SW_SHOWDEFAULT)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L111) **call_expression** `_T("<string>")`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L115) **call_expression** `GetParent(m_hwnd)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L115) **init_declarator** `hwndParent = GetParent(m_hwnd)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L116) **if_statement** `if (hwndParent)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L118) **call_expression** `GetDlgCtrlID(m_hwnd)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L118) **init_declarator** `nCtrlID = GetDlgCtrlID(m_hwnd)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L119) **call_expression** `FORWARD_WM_COMMAND(hwndParent, nCtrlID, m_hwnd, BN_CLICKED, PostMessage)`

### CHyperLink::HyperLinkWndProc — [L130–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L130-L323)

`LRESULT CALLBACK CHyperLink::HyperLinkWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L142) **call_expression** `GetWindowLongPtr(hwnd, GWLP_USERDATA)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L142) **cast_expression** `(CHyperLink*)GetWindowLongPtr(hwnd, GWLP_USERDATA)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L142) **init_declarator** `* _this = (CHyperLink*)GetWindowLongPtr(hwnd, GWLP_USERDATA)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L143) **binary_expression** `_this != NULL`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L143) **call_expression** `_ASSERTE(_this != NULL)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L144) **switch_statement** `switch(uMsg)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L146) **case_statement** `case WM_NCHITTEST`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L147) **return_statement** `return HTCLIENT;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L148) **case_statement** `case WM_SETCURSOR`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L149) **binary_expression** `g_pResManager != NULL`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L149) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L150) **assignment_expression** `hCursor = g_pResManager->m_hArrowCursor`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L151) **if_statement** `if (g_pResManager->m_hHandCursor)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L153) **assignment_expression** `dwResult = GetMessagePos()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L153) **call_expression** `GetMessagePos()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L154) **assignment_expression** `point.x = GET_X_LPARAM(dwResult)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L154) **call_expression** `GET_X_LPARAM(dwResult)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L155) **assignment_expression** `point.y = GET_Y_LPARAM(dwResult)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L155) **call_expression** `GET_Y_LPARAM(dwResult)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L156) **call_expression** `ScreenToClient(hwnd, &point)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L157) **call_expression** `_this->HitTest(point)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L157) **if_statement** `if (_this->HitTest(point))`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L158) **assignment_expression** `hCursor = g_pResManager->m_hHandCursor`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L160) **if_statement** `if (hCursor)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L162) **call_expression** `SetCursor(hCursor)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L163) **return_statement** `return TRUE;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L165) **return_statement** `return FALSE;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L166) **case_statement** `case WM_LBUTTONDOWN`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L167) **binary_expression** `GetCapture() != hwnd`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L167) **call_expression** `GetCapture()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L167) **if_statement** `if (GetCapture() != hwnd)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L169) **assignment_expression** `x = GET_X_LPARAM(lParam)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L169) **call_expression** `GET_X_LPARAM(lParam)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L170) **assignment_expression** `y = GET_Y_LPARAM(lParam)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L170) **call_expression** `GET_Y_LPARAM(lParam)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L171) **call_expression** `_this->HitTest(x, y)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L171) **if_statement** `if (_this->HitTest(x, y))`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L173) **assignment_expression** `_this->m_rgbCurrentColor = m_rgbRedColor`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L174) **call_expression** `SetCapture(hwnd)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L175) **binary_expression** `GetFocus() == hwnd`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L175) **call_expression** `GetFocus()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L175) **if_statement** `if (GetFocus() == hwnd)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L176) **call_expression** `InvalidateRect(hwnd, NULL, FALSE)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L178) **call_expression** `SetFocus(hwnd)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L181) **return_statement** `return 0;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L182) **case_statement** `case WM_MOUSEMOVE`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L183) **binary_expression** `GetCapture() == hwnd`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L183) **call_expression** `GetCapture()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L183) **if_statement** `if (GetCapture() == hwnd)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L185) **assignment_expression** `x = GET_X_LPARAM(lParam)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L185) **call_expression** `GET_X_LPARAM(lParam)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L186) **assignment_expression** `y = GET_Y_LPARAM(lParam)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L186) **call_expression** `GET_Y_LPARAM(lParam)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L187) **assignment_expression** `rgbNewColor = _this->HitTest(x, y) ? m_rgbRedColor : m_rgbBlueColor`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L187) **call_expression** `_this->HitTest(x, y)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L187) **conditional_expression** `_this->HitTest(x, y) ? m_rgbRedColor : m_rgbBlueColor`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L188) **binary_expression** `_this->m_rgbCurrentColor != rgbNewColor`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L188) **if_statement** `if (_this->m_rgbCurrentColor != rgbNewColor)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L190) **assignment_expression** `_this->m_rgbCurrentColor = rgbNewColor`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L191) **call_expression** `InvalidateRect(hwnd, NULL, FALSE)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L194) **return_statement** `return 0;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L195) **case_statement** `case WM_LBUTTONUP`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L196) **binary_expression** `GetCapture() == hwnd`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L196) **call_expression** `GetCapture()`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L196) **if_statement** `if (GetCapture() == hwnd)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L198) **call_expression** `ReleaseCapture()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L199) **assignment_expression** `x = GET_X_LPARAM(lParam)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L199) **call_expression** `GET_X_LPARAM(lParam)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L200) **assignment_expression** `y = GET_Y_LPARAM(lParam)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L200) **call_expression** `GET_Y_LPARAM(lParam)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L201) **call_expression** `_this->HitTest(x, y)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L201) **if_statement** `if (_this->HitTest(x, y))`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L202) **call_expression** `_this->DoAction()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L204) **return_statement** `return 0;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L205) **case_statement** `case WM_SETFOCUS`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L206) **assignment_expression** `hwndParent = GetParent(hwnd)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L206) **call_expression** `GetParent(hwnd)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L207) **if_statement** `if (hwndParent)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L209) **assignment_expression** `nCtrlID = GetDlgCtrlID(hwnd)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L209) **call_expression** `GetDlgCtrlID(hwnd)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L210) **binary_expression** `_this->m_nPrevDefButtonID < 0`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L210) **if_statement** `if (_this->m_nPrevDefButtonID < 0)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L212) **assignment_expression** `lResult = SendMessage(hwndParent, DM_GETDEFID, 0, 0)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L212) **call_expression** `SendMessage(hwndParent, DM_GETDEFID, 0, 0)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L213) **assignment_expression** `_this->m_nPrevDefButtonID = HIWORD(lResult) == DC_HASDEFID && LOWORD(lResult) != nCtrlID ? LOWORD(lResult) : -1`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L213) **binary_expression** `HIWORD(lResult) == DC_HASDEFID`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L213) **binary_expression** `HIWORD(lResult) == DC_HASDEFID && LOWORD(lResult) != nCtrlID`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L213) **binary_expression** `LOWORD(lResult) != nCtrlID`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L213) **call_expression** `HIWORD(lResult)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L213) **call_expression** `LOWORD(lResult)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L213) **conditional_expression** `HIWORD(lResult) == DC_HASDEFID && LOWORD(lResult) != nCtrlID ? LOWORD(lResult) : -1`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L215) **call_expression** `SendMessage(hwndParent, DM_SETDEFID, nCtrlID, 0)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L216) **binary_expression** `_this->m_nPrevDefButtonID > 0`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L216) **if_statement** `if (_this->m_nPrevDefButtonID > 0)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L222) **assignment_expression** `hwndCtrl = GetDlgItem(hwndParent, _this->m_nPrevDefButtonID)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L222) **call_expression** `GetDlgItem(hwndParent, _this->m_nPrevDefButtonID)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L223) **binary_expression** `SendMessage(hwndCtrl, WM_GETDLGCODE, 0, 0) & DLGC_DEFPUSHBUTTON`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L223) **call_expression** `SendMessage(hwndCtrl, WM_GETDLGCODE, 0, 0)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L223) **if_statement** `if (SendMessage(hwndCtrl, WM_GETDLGCODE, 0, 0) & DLGC_DEFPUSHBUTTON)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L224) **call_expression** `SendMessage(hwndCtrl, BM_SETSTYLE, BS_PUSHBUTTON, TRUE)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L227) **call_expression** `InvalidateRect(hwnd, NULL, FALSE)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L228) **return_statement** `return 0;`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L229) **case_statement** `case WM_KILLFOCUS`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L230) **assignment_expression** `hwndParent = GetParent(hwnd)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L230) **call_expression** `GetParent(hwnd)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L231) **binary_expression** `hwndParent && wParam`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L231) **binary_expression** `hwndParent && wParam && IsChild(hwndParent, (HWND)wParam)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L231) **call_expression** `IsChild(hwndParent, (HWND)wParam)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L231) **cast_expression** `(HWND)wParam`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L231) **if_statement** `if (hwndParent && wParam && IsChild(hwndParent, (HWND)wParam))`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L233) **binary_expression** `DLGC_DEFPUSHBUTTON \| DLGC_UNDEFPUSHBUTTON`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L233) **binary_expression** `SendMessage((HWND)wParam, WM_GETDLGCODE, 0, 0) & (DLGC_DEFPUSHBUTTON \| DLGC_UNDEFPUSHBUTTON)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L233) **call_expression** `SendMessage((HWND)wParam, WM_GETDLGCODE, 0, 0)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L233) **cast_expression** `(HWND)wParam`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L233) **if_statement** `if (! (SendMessage((HWND)wParam, WM_GETDLGCODE, 0, 0) & (DLGC_DEFPUSHBUTTON \| DLGC_UNDEFPUSHBUTTON)))`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L233) **unary_expression** `! (SendMessage((HWND)wParam, WM_GETDLGCODE, 0, 0) & (DLGC_DEFPUSHBUTTON \| DLGC_UNDEFPUSHBUTTON))`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L235) **binary_expression** `_this->m_nPrevDefButtonID > 0`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L235) **if_statement** `if (_this->m_nPrevDefButtonID > 0)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L237) **assignment_expression** `nCtrlID = _this->m_nPrevDefButtonID`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L238) **assignment_expression** `_this->m_nPrevDefButtonID = -1`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L241) **assignment_expression** `nCtrlID = IDOK`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L242) **assignment_expression** `hwndCtrl = GetDlgItem(hwndParent, nCtrlID)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L242) **call_expression** `GetDlgItem(hwndParent, nCtrlID)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L243) **binary_expression** `hwndCtrl && IsWindowEnabled(hwndCtrl)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L243) **call_expression** `IsWindowEnabled(hwndCtrl)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L243) **if_statement** `if (hwndCtrl && IsWindowEnabled(hwndCtrl))`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L244) **call_expression** `SendMessage(hwndParent, DM_SETDEFID, nCtrlID, 0)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L248) **assignment_expression** `_this->m_nPrevDefButtonID = -1`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L249) **assignment_expression** `nCtrlID = GetDlgCtrlID((HWND)wParam)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L249) **call_expression** `GetDlgCtrlID((HWND)wParam)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L249) **cast_expression** `(HWND)wParam`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L250) **call_expression** `SendMessage(hwndParent, DM_SETDEFID, nCtrlID, 0)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L253) **call_expression** `InvalidateRect(hwnd, NULL, FALSE)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L254) **return_statement** `return 0;`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L255) **case_statement** `case WM_CAPTURECHANGED`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L256) **assignment_expression** `_this->m_rgbCurrentColor = m_rgbBlueColor`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L257) **call_expression** `InvalidateRect(hwnd, NULL, FALSE)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L258) **return_statement** `return 0;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L259) **case_statement** `case WM_ERASEBKGND`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L260) **return_statement** `return TRUE;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L261) **case_statement** `case WM_PAINT`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L262) **assignment_expression** `hdc = (HDC)wParam`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L262) **cast_expression** `(HDC)wParam`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L263) **if_statement** `if (! hdc)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L263) **unary_expression** `! hdc`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L265) **assignment_expression** `hdc = BeginPaint(hwnd, &ps)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L265) **call_expression** `BeginPaint(hwnd, &ps)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L266) **if_statement** `if (hdc)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L268) **call_expression** `_this->DrawHyperLink(hdc)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L269) **call_expression** `EndPaint(hwnd, &ps)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L273) **call_expression** `_this->DrawHyperLink(hdc)`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L274) **return_statement** `return 0;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L275) **case_statement** `case WM_PRINTCLIENT`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L276) **assignment_expression** `hdc = (HDC)wParam`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L276) **cast_expression** `(HDC)wParam`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L277) **call_expression** `_this->DrawHyperLink(hdc)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L278) **return_statement** `return 0;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L279) **case_statement** `case WM_KEYDOWN`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L280) **switch_statement** `switch (wParam)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L282) **case_statement** `case VK_RETURN`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L283) **call_expression** `_this->DoAction()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L284) **break_statement** `break;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L285) **case_statement** `case VK_TAB`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L286) **assignment_expression** `hwndParent = GetParent(hwnd)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L286) **call_expression** `GetParent(hwnd)`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L287) **if_statement** `if (hwndParent)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L289) **binary_expression** `GetKeyState(VK_SHIFT) < 0`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L289) **call_expression** `GetKeyState(VK_SHIFT)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L289) **init_declarator** `bPrevCtrl = GetKeyState(VK_SHIFT) < 0`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L290) **call_expression** `FORWARD_WM_NEXTDLGCTL(hwndParent, bPrevCtrl, FALSE, PostMessage)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L292) **break_statement** `break;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L293) **case_statement** `case VK_LEFT`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L294) **case_statement** `case VK_UP`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L295) **assignment_expression** `hwndParent = GetParent(hwnd)`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L295) **call_expression** `GetParent(hwnd)`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L296) **if_statement** `if (hwndParent)`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L297) **call_expression** `FORWARD_WM_NEXTDLGCTL(hwndParent, TRUE, FALSE, PostMessage)`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L298) **break_statement** `break;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L299) **case_statement** `case VK_RIGHT`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L300) **case_statement** `case VK_DOWN`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L301) **assignment_expression** `hwndParent = GetParent(hwnd)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L301) **call_expression** `GetParent(hwnd)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L302) **if_statement** `if (hwndParent)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L303) **call_expression** `FORWARD_WM_NEXTDLGCTL(hwndParent, FALSE, FALSE, PostMessage)`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L304) **break_statement** `break;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L305) **case_statement** `case VK_ESCAPE`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L306) **assignment_expression** `hwndParent = GetParent(hwnd)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L306) **call_expression** `GetParent(hwnd)`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L307) **if_statement** `if (hwndParent)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L309) **call_expression** `GetDlgItem(hwndParent, IDCANCEL)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L309) **init_declarator** `hwndCtl = GetDlgItem(hwndParent, IDCANCEL)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L310) **binary_expression** `! hwndCtl \|\| IsWindowEnabled(hwndCtl)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L310) **call_expression** `IsWindowEnabled(hwndCtl)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L310) **if_statement** `if (! hwndCtl \|\| IsWindowEnabled(hwndCtl))`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L310) **unary_expression** `! hwndCtl`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L311) **call_expression** `FORWARD_WM_COMMAND(hwndParent, IDCANCEL, hwndCtl, BN_CLICKED, PostMessage)`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L313) **break_statement** `break;`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L315) **return_statement** `return 0;`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L316) **case_statement** `case WM_GETDLGCODE`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L317) **binary_expression** `(GetFocus() == hwnd ? DLGC_DEFPUSHBUTTON : DLGC_UNDEFPUSHBUTTON) \| DLGC_WANTALLKEYS`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L317) **binary_expression** `GetFocus() == hwnd`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L317) **call_expression** `GetFocus()`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L317) **conditional_expression** `GetFocus() == hwnd ? DLGC_DEFPUSHBUTTON : DLGC_UNDEFPUSHBUTTON`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L317) **return_statement** `return ((GetFocus() == hwnd ? DLGC_DEFPUSHBUTTON : DLGC_UNDEFPUSHBUTTON) \| DLGC_WANTALLKEYS);`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L318) **case_statement** `case BM_SETSTYLE`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L319) **return_statement** `return 0;`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L320) **case_statement** `default`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L321) **call_expression** `DefWindowProc(hwnd, uMsg, wParam, lParam)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L321) **return_statement** `return DefWindowProc(hwnd, uMsg, wParam, lParam);`

### CHyperLink::Attach — [L328–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L328-L337)

`void CHyperLink::Attach(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L330) **binary_expression** `hwnd != NULL`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L330) **call_expression** `_ASSERTE(hwnd != NULL)`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L331) **binary_expression** `m_hwnd == NULL`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L331) **call_expression** `_ASSERTE(m_hwnd == NULL)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L332) **binary_expression** `g_pResManager != NULL`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L332) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L333) **assignment_expression** `m_hwnd = hwnd`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L334) **call_expression** `SetWindowLongPtr(hwnd, GWLP_USERDATA, (LONG_PTR)this)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L334) **cast_expression** `(LONG_PTR)this`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L335) **assignment_expression** `m_pfnOldHyperLinkWndProc = SubclassWindow(hwnd, HyperLinkWndProc)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L335) **call_expression** `SubclassWindow(hwnd, HyperLinkWndProc)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L336) **call_expression** `InvalidateRect(hwnd, NULL, TRUE)`

### CHyperLink::Detach — [L339–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L339-L349)

`void CHyperLink::Detach(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L341) **if_statement** `if (m_pfnOldHyperLinkWndProc)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L343) **call_expression** `SubclassWindow(m_hwnd, m_pfnOldHyperLinkWndProc)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L344) **call_expression** `SetWindowLongPtr(m_hwnd, GWLP_USERDATA, NULL)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L345) **call_expression** `InvalidateRect(m_hwnd, NULL, TRUE)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L346) **assignment_expression** `m_pfnOldHyperLinkWndProc = NULL`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L347) **assignment_expression** `m_hwnd = NULL`

### CHyperLink::GetHyperLinkSize — [L354–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L354-L367)

`void CHyperLink::GetHyperLinkSize(SIZE& size) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L356) **call_expression** `GetDC(m_hwnd)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L356) **init_declarator** `hdc = GetDC(m_hwnd)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L357) **binary_expression** `g_pResManager != NULL`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L357) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L358) **init_declarator** `hOldFont = NULL`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L359) **if_statement** `if (g_pResManager->m_hUnderlinedFont)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L360) **assignment_expression** `hOldFont = SelectFont(hdc, g_pResManager->m_hUnderlinedFont)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L360) **call_expression** `SelectFont(hdc, g_pResManager->m_hUnderlinedFont)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L362) **call_expression** `GetWindowText(m_hwnd, szLinkText, countof(szLinkText))`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L362) **call_expression** `countof(szLinkText)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L363) **call_expression** `GetTextExtentPoint32(hdc, szLinkText, (int)_tcslen(szLinkText), &size)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L363) **call_expression** `_tcslen(szLinkText)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L363) **cast_expression** `(int)_tcslen(szLinkText)`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L364) **if_statement** `if (hOldFont)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L365) **call_expression** `SelectFont(hdc, hOldFont)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L366) **call_expression** `ReleaseDC(m_hwnd, hdc)`

### CHyperLink::GetHyperLinkRect — [L372–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L372-L379)

`void CHyperLink::GetHyperLinkRect(RECT& rect) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L375) **call_expression** `GetHyperLinkSize(size)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L376) **assignment_expression** `rect.left = rect.top = 0`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L376) **assignment_expression** `rect.top = 0`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L377) **assignment_expression** `rect.right = size.cx + 3`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L377) **binary_expression** `size.cx + 3`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L378) **assignment_expression** `rect.bottom = size.cy + 3`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L378) **binary_expression** `size.cy + 3`

## Global, member initializer and inline expression evidence
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L24) **call_expression** `RGB(0x00, 0x00, 0xDD)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L24) **init_declarator** `CHyperLink::m_rgbBlueColor = RGB(0x00, 0x00, 0xDD)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L25) **call_expression** `RGB(0xDD, 0x00, 0x00)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L25) **init_declarator** `CHyperLink::m_rgbRedColor = RGB(0xDD, 0x00, 0x00)`

## Call-name cross-reference candidates
- [`BeginPaint`](../../symbols/4f.md#sym-4f791d00ad7e9e397f3ea0a9a014f2b780b3eb06): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L265)
- [`DefWindowProc`](../../symbols/cc.md#sym-ccb6ab31064893bd4ee070155bf2d29ddab2c0e5): [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L321)
- [`DoAction`](../../symbols/2d.md#sym-2daadc8542f476242a2933177d16491115eeacce): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L202), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L283)
- [`DrawFocusRect`](../../symbols/42.md#sym-4267b5f1e80304edbafd122863a982e2f3991c69): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L100)
- [`DrawHyperLink`](../../symbols/0a.md#sym-0acf5b49f305d71f7b834af3de227e36894cc81a): [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L268), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L273), [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L277)
- [`EndPaint`](../../symbols/50.md#sym-50ddae5da05e39a228df4e581d7f40d61214edd7): [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L269)
- [`FORWARD_WM_COMMAND`](../../symbols/8d.md#sym-8df517b49b3b03e659276d1a8fb1d162aace669c): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L119), [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L311)
- [`FORWARD_WM_CTLCOLORSTATIC`](../../symbols/6a.md#sym-6a94894363a8f4463660433bf351deb6d66303f1): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L82)
- [`FORWARD_WM_NEXTDLGCTL`](../../symbols/72.md#sym-724f63530dc1145b62551e2c1352f609044321c4): [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L290), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L297), [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L303)
- [`FillRect`](../../symbols/3e.md#sym-3e6845a88325da068c43c84b9f0ee34991c25134): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L89)
- [`GET_X_LPARAM`](../../symbols/8f.md#sym-8f667baca088345a7415709d354362d145d78797): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L154), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L169), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L185), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L199)
- [`GET_Y_LPARAM`](../../symbols/60.md#sym-6053bd0ebac076ec14d933331d1d4f75f31c059d): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L155), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L170), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L186), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L200)
- [`GetCapture`](../../symbols/53.md#sym-53542a59a3b31a32ba97ea822bb2c861da6f3b09): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L167), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L183), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L196)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L88)
- [`GetDC`](../../symbols/ec.md#sym-ec6b18272d100c2c9393e38b888d139e0d1f66a6): [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L356)
- [`GetDlgCtrlID`](../../symbols/90.md#sym-90560121e7ea663c3c1acd7f94ff0031e314d00b): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L118), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L209), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L249)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L222), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L242), [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L309)
- [`GetFocus`](../../symbols/d8.md#sym-d8ec6fb87ad7f43c4a7f602141fc255a1af03cb3): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L96), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L175), [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L317)
- [`GetHyperLinkRect`](../../symbols/90.md#sym-90ab8120a56fd94ad2cf2f4d7f784b36fc9f4edc): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L54), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L99)
- [`GetHyperLinkSize`](../../symbols/82.md#sym-82353b667468556b07358c8c2470cf1edff2cdf1): [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L375)
- [`GetKeyState`](../../symbols/af.md#sym-afb4640b4553159c47717d099e0a97901f2a985c): [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L289)
- [`GetMessagePos`](../../symbols/58.md#sym-58dedf5bcbeb5cdf397a385c57fb1495c78d7d60): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L153)
- [`GetParent`](../../symbols/7f.md#sym-7f3ad117787a4da60ab94bbb28a9a48439a095cf): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L81), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L115), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L206), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L230), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L286), [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L295), [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L301), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L306)
- [`GetSysColor`](../../symbols/08.md#sym-086c0232928f6ffe608babae68f89709b3d1ea2c): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L78), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L93)
- [`GetTextExtentPoint32`](../../symbols/93.md#sym-939ff1a6c73111608c69e5aa6448246f4f42a965): [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L363)
- [`GetWindowLongPtr`](../../symbols/3c.md#sym-3cd662b3e4d65d004c1b3376dfd35c69c298d967): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L142)
- [`GetWindowText`](../../symbols/24.md#sym-24872ad7e1ab9db50d99287bd54f74da9ea3ec1b): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L77), [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L362)
- [`HIWORD`](../../symbols/9c.md#sym-9c58cf92622b194b459de86fc4a3bd735a09ca45): [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L213)
- [`HitTest`](../../symbols/05.md#sym-05b3b8af3c7b0dc8e5023ef55fd8d6d7e1ea2ea8): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L68), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L157), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L171), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L187), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L201)
- [`InvalidateRect`](../../symbols/00.md#sym-008d7ffdaae610b8a5008f8d13c2529038ea85b9): [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L176), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L191), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L227), [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L253), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L257), [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L336), [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L345)
- [`IsChild`](../../symbols/5a.md#sym-5ada103aab0ee23f60a1f9946af966e6bc261786): [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L231)
- [`IsWindowEnabled`](../../symbols/26.md#sym-262ac5b85b100404f6912a8eedaa9d1576b05920): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L243), [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L310)
- [`LOWORD`](../../symbols/b8.md#sym-b81f7d14b0cbc51adf9b004966244f9c24d44d57): [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L213)
- [`PtInRect`](../../symbols/0a.md#sym-0a3d0b05f4d49362f35798fa81f05e6139748f4a): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L55)
- [`RGB`](../../symbols/df.md#sym-df447551b3bb65ff6caf663b288904709cbe550e): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L24), [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L25)
- [`ReleaseCapture`](../../symbols/d0.md#sym-d07f04818289ad3cfb38f9d5a93f3d16c6beb05f): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L198)
- [`ReleaseDC`](../../symbols/3b.md#sym-3b9755e62695388a7284cbc7a067ae3a3f1b23d0): [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L366)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L156)
- [`SelectFont`](../../symbols/16.md#sym-1663e5d3e49e7f0dd329de0de2fd805d9f03027a): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L80), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L95), [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L360), [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L365)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L212), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L215), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L223), [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L224), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L233), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L244), [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L250)
- [`SetBkColor`](../../symbols/42.md#sym-42b976a949fae98600db82db15f7122f898efa2d): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L78)
- [`SetCapture`](../../symbols/8e.md#sym-8e8543b6d80698cbd372b19493a1b8b0cd939154): [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L174)
- [`SetCursor`](../../symbols/f2.md#sym-f25decfd013a6d0b3dba29a72244c591fe21b7f5): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L110), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L162)
- [`SetFocus`](../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L178)
- [`SetTextColor`](../../symbols/5c.md#sym-5cfe04ca3c9cfc2f93b6ed6fe29af49d7e630c53): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L91), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L93)
- [`SetWindowLongPtr`](../../symbols/5f.md#sym-5f5b0d6f4765cb539d1bdc20440c8945d9e797f3): [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L334), [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L344)
- [`ShellExecute`](../../symbols/99.md#sym-993bf83528d777fa78ee1c67967fe176b3952ffd): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L111)
- [`SubclassWindow`](../../symbols/9a.md#sym-9a3e1d1131c510565b0f69c3be4963bde59959ba): [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L335), [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L343)
- [`TextOut`](../../symbols/37.md#sym-3736eb9fa3f3adb037df26d0578f8dd1c6bb5449): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L92)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L79), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L108), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L143), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L149), [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L330), [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L331), [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L332), [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L357)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L30), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L44), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L111)
- [`_tcscpy_s`](../../symbols/3b.md#sym-3b69d618f68f917e3cce2d70eb3415063d90b8ea): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L42)
- [`_tcslen`](../../symbols/34.md#sym-34a2517e6dd24e3885de3a7ea3e52c73651e95ab): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L92), [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L363)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L42), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L77), [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L362)

## Lexical fallback (review macro or parser coverage)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L43) `else`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L113) `else`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L177) `else`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L240) `else`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L246) `else`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L272) `else`

## Parser issue locations
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp#L130) ERROR
