# RanSource/BugTrap/HexView.cpp

Source: [RanSource/BugTrap/HexView.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp)

- Encoding: `utf-8-sig`; lines: 581
- Parsed function definitions: 12; syntax errors: 1
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L16) `HexView.h` — relative-exact: [RanSource/BugTrap/HexView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L17) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L18) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)

## Types, fields, declarations, enumerators and macros
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L21-L22) **preproc_def** `#define new DEBUG_NEW`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L24-L25) **preproc_def** `#define USE_MEM_DC`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L27-L28) **preproc_def** `#define SPI_GETWHEELSCROLLLINES 0x0068`
- [L31–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L31-L32) **preproc_def** `#define SPI_SETWHEELSCROLLLINES 0x0069`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L35) **declaration** `static const DWORD g_dwDefaultNumWheels = 3;`

## Conditional compilation and directives
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L20) `#ifdef _DEBUG`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L21) `#define new DEBUG_NEW`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L22) `#endif`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L24) `#define USE_MEM_DC`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L26) `#ifndef SPI_GETWHEELSCROLLLINES`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L27) `#define SPI_GETWHEELSCROLLLINES 0x0068`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L28) `#endif`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L30) `#ifndef SPI_SETWHEELSCROLLLINES`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L31) `#define SPI_SETWHEELSCROLLLINES 0x0069`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L32) `#endif`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L62) `#ifdef USE_MEM_DC`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L78) `#else`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L86) `#endif`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L139) `#ifdef _UNICODE`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L141) `#else`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L143) `#endif`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L170) `#ifdef USE_MEM_DC`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L175) `#endif`

## Function list
- [L37–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L37-L44) `void CHexView::InitVars(void)` → [`InitVars`](../../symbols/e8.md#sym-e85898c23538114de12aeb023964b1c62e9a900e)
- [L50–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L50-L176) `void CHexView::DrawHexView(HDC hdc, const RECT* prcPaint)` → [`DrawHexView`](../../symbols/29.md#sym-29875d455c26d09bc31ef4538092b6af11011123)
- [L181–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L181-L232) `void CHexView::ResizeHexView(BOOL bIgnoreScrollPos)` → [`ResizeHexView`](../../symbols/00.md#sym-00ebea369bca7ea37606d36ee5bae5c25139ef97)
- [L237–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L237-L245) `void CHexView::GetTextMetrics(PTEXTMETRIC pTextMetric)` → [`GetTextMetrics`](../../symbols/1b.md#sym-1b63a7610b52bf579f71586534534eaa3ad177c8)
- [L251–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L251-L324) `void CHexView::ScrollHexView(int nScrollBarType, int nScrollCode)` → [`ScrollHexView`](../../symbols/f2.md#sym-f21b12eb226a1b0e424f893f920aafa1b85bcca9)
- [L332–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L332-L442) `LRESULT CALLBACK CHexView::HexViewWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`HexViewWndProc`](../../symbols/fa.md#sym-fa22dc1c73f8e0ce0d51b2345dc3b3d38d0b420b)
- [L447–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L447-L463) `void CHexView::Attach(HWND hwnd)` → [`Attach`](../../symbols/1a.md#sym-1afff0157ce3602cca97d4aee826ff3bb0a1d284)
- [L465–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L465-L483) `void CHexView::Detach(void)` → [`Detach`](../../symbols/3a.md#sym-3a095fef14a405d511c23851e4cbef7c3d327c1e)
- [L488–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L488-L498) `void CHexView::SetFile(HANDLE hFile)` → [`SetFile`](../../symbols/93.md#sym-939bd30a6d18937d6335da62b4068c69cf450445)
- [L500–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L500-L506) `void CHexView::ResetFile(void)` → [`ResetFile`](../../symbols/ea.md#sym-ea9b5d8cb0b7182acb671110ae209372b1605e8c)
- [L508–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L508-L525) `void CHexView::LoadCache(void)` → [`LoadCache`](../../symbols/4c.md#sym-4c99d9ce90befce22f453d69e8fe3b19c7552e22)
- [L530–581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L530-L581) `void CHexView::CacheLine(DWORD dwCachedLineNum)` → [`CacheLine`](../../symbols/1a.md#sym-1a1512a856e62690a84315cddc5e14acc1f63da8)

### CHexView::InitVars — [L37–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L37-L44)

`void CHexView::InitVars(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L39) **assignment_expression** `m_hwnd = NULL`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L40) **assignment_expression** `m_pfnOldHexViewWndProc = NULL`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L41) **assignment_expression** `m_lOldStyle = 0`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L42) **assignment_expression** `m_nWheelLines = g_dwDefaultNumWheels`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L43) **call_expression** `ResetFile()`

### CHexView::DrawHexView — [L50–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L50-L176)

`void CHexView::DrawHexView(HDC hdc, const RECT* prcPaint)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L52) **binary_expression** `g_pResManager != NULL`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L52) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L53) **binary_expression** `prcPaint == NULL`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L53) **if_statement** `if (prcPaint == NULL)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L56) **call_expression** `GetClientRect(m_hwnd, &rcClient)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L57) **assignment_expression** `prcPaint = &rcClient`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L59) **call_expression** `IsRectEmpty(prcPaint)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L59) **if_statement** `if (IsRectEmpty(prcPaint))`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L60) **return_statement** `return;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L63) **binary_expression** `prcPaint->right - prcPaint->left`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L63) **init_declarator** `nClientWidth = prcPaint->right - prcPaint->left`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L64) **binary_expression** `prcPaint->bottom - prcPaint->top`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L64) **init_declarator** `nClientHeight = prcPaint->bottom - prcPaint->top`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L66) **assignment_expression** `hbmpMem = CreateCompatibleBitmap(hdc, nClientWidth, nClientHeight)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L66) **call_expression** `CreateCompatibleBitmap(hdc, nClientWidth, nClientHeight)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L67) **binary_expression** `hbmpMem == NULL`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L67) **if_statement** `if (hbmpMem == NULL)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L68) **return_statement** `return;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L70) **assignment_expression** `hdcMem = CreateCompatibleDC(hdc)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L70) **call_expression** `CreateCompatibleDC(hdc)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L71) **binary_expression** `hdcMem == NULL`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L71) **if_statement** `if (hdcMem == NULL)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L73) **call_expression** `DeleteBitmap(hbmpMem)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L74) **return_statement** `return;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L76) **call_expression** `SetViewportOrgEx(hdcMem, -prcPaint->left, -prcPaint->top, NULL)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L76) **unary_expression** `-prcPaint->left`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L76) **unary_expression** `-prcPaint->top`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L77) **call_expression** `SelectBitmap(hdcMem, hbmpMem)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L77) **init_declarator** `hbmpSafe = SelectBitmap(hdcMem, hbmpMem)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L82) **call_expression** `CreateRectRgnIndirect(prcPaint)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L82) **init_declarator** `hrgn = CreateRectRgnIndirect(prcPaint)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L83) **call_expression** `SelectClipRgn(hdc, hrgn)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L84) **call_expression** `DeleteRgn(hrgn)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L85) **init_declarator** `hdcMem = hdc`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L88) **call_expression** `FillRect(hdcMem, prcPaint, g_pResManager->m_hbrWindowBrush)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L90) **call_expression** `GetSysColor(COLOR_WINDOWTEXT)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L90) **call_expression** `SetTextColor(hdcMem, GetSysColor(COLOR_WINDOWTEXT))`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L90) **init_declarator** `rgbOldTextColor = SetTextColor(hdcMem, GetSysColor(COLOR_WINDOWTEXT))`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L91) **call_expression** `GetSysColor(COLOR_WINDOW)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L91) **call_expression** `SetBkColor(hdcMem, GetSysColor(COLOR_WINDOW))`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L91) **init_declarator** `rgbOldBackground = SetBkColor(hdcMem, GetSysColor(COLOR_WINDOW))`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L92) **call_expression** `SelectFont(hdcMem, g_pResManager->m_hFixedFont)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L92) **conditional_expression** `g_pResManager->m_hFixedFont ? SelectFont(hdcMem, g_pResManager->m_hFixedFont) : NULL`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L92) **init_declarator** `hOldFont = g_pResManager->m_hFixedFont ? SelectFont(hdcMem, g_pResManager->m_hFixedFont) : NULL`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L94) **call_expression** `::GetTextMetrics(hdcMem, &tmetr)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L96) **binary_expression** `m_dwFileSize / LINE_WIDTH`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L96) **init_declarator** `dwNumLines = m_dwFileSize / LINE_WIDTH`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L97) **binary_expression** `m_dwFileSize % LINE_WIDTH`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L97) **if_statement** `if (m_dwFileSize % LINE_WIDTH)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L98) **update_expression** `++dwNumLines`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L99) **call_expression** `GetScrollPos(m_hwnd, SB_VERT)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L99) **init_declarator** `dwTopLineNum = GetScrollPos(m_hwnd, SB_VERT)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L100) **binary_expression** `dwTopLineNum + prcPaint->top / tmetr.tmHeight`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L100) **binary_expression** `prcPaint->top / tmetr.tmHeight`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L100) **init_declarator** `dwTopVisLineNum = dwTopLineNum + prcPaint->top / tmetr.tmHeight`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L102) **binary_expression** `dwTopVisLineNum < dwNumLines`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L102) **if_statement** `if (dwTopVisLineNum < dwNumLines)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L104) **binary_expression** `tmetr.tmAveCharWidth - GetScrollPos(m_hwnd, SB_HORZ)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L104) **call_expression** `GetScrollPos(m_hwnd, SB_HORZ)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L104) **init_declarator** `nHorPos = tmetr.tmAveCharWidth - GetScrollPos(m_hwnd, SB_HORZ)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L105) **binary_expression** `prcPaint->top % tmetr.tmHeight`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L105) **binary_expression** `prcPaint->top - prcPaint->top % tmetr.tmHeight`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L105) **init_declarator** `nTopPos = nVertPos`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L105) **init_declarator** `nVertPos = prcPaint->top - prcPaint->top % tmetr.tmHeight`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L106) **binary_expression** `prcPaint->bottom / tmetr.tmHeight`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L106) **init_declarator** `dwNumVisLines = prcPaint->bottom / tmetr.tmHeight`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L107) **binary_expression** `prcPaint->bottom % tmetr.tmHeight`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L107) **if_statement** `if (prcPaint->bottom % tmetr.tmHeight)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L108) **update_expression** `++dwNumVisLines`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L109) **binary_expression** `dwTopLineNum + dwNumVisLines`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L109) **binary_expression** `dwTopLineNum + dwNumVisLines - 1`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L109) **init_declarator** `dwBottomVisLineNum = dwTopLineNum + dwNumVisLines - 1`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L110) **binary_expression** `dwBottomVisLineNum >= dwNumLines`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L110) **if_statement** `if (dwBottomVisLineNum >= dwNumLines)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L111) **assignment_expression** `dwBottomVisLineNum = dwNumLines - 1`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L111) **binary_expression** `dwNumLines - 1`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L112) **binary_expression** `(dwBottomVisLineNum - dwTopVisLineNum + 1) * tmetr.tmHeight`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L112) **binary_expression** `dwBottomVisLineNum - dwTopVisLineNum`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L112) **binary_expression** `dwBottomVisLineNum - dwTopVisLineNum + 1`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L112) **binary_expression** `nVertPos + (dwBottomVisLineNum - dwTopVisLineNum + 1) * tmetr.tmHeight`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L112) **init_declarator** `nBottomPos = nVertPos + (dwBottomVisLineNum - dwTopVisLineNum + 1) * tmetr.tmHeight`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L114) **binary_expression** `10 * tmetr.tmAveCharWidth`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L114) **init_declarator** `nOffsetWidth = 10 * tmetr.tmAveCharWidth`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L115) **binary_expression** `(3 * LINE_WIDTH + 2) * tmetr.tmAveCharWidth`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L115) **binary_expression** `3 * LINE_WIDTH`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L115) **binary_expression** `3 * LINE_WIDTH + 2`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L115) **init_declarator** `nLineWidth = (3 * LINE_WIDTH + 2) * tmetr.tmAveCharWidth`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L116) **binary_expression** `nOffsetWidth + nLineWidth`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L116) **binary_expression** `nOffsetWidth + nLineWidth - tmetr.tmAveCharWidth * 3 / 2`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L116) **binary_expression** `tmetr.tmAveCharWidth * 3`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L116) **binary_expression** `tmetr.tmAveCharWidth * 3 / 2`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L116) **init_declarator** `nLinePos = nOffsetWidth + nLineWidth - tmetr.tmAveCharWidth * 3 / 2`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L118) **binary_expression** `dwLineNum <= dwBottomVisLineNum`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L118) **for_statement** `for (DWORD dwLineNum = dwTopVisLineNum; dwLineNum <= dwBottomVisLineNum; ++dwLineNum)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L118) **init_declarator** `dwLineNum = dwTopVisLineNum`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L118) **update_expression** `++dwLineNum`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L120) **call_expression** `CacheLine(dwLineNum)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L121) **binary_expression** `2 * LINE_WIDTH`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L121) **binary_expression** `3 * LINE_WIDTH`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L122) **binary_expression** `(dwLineNum - m_dwFirstCachedLine) * LINE_WIDTH`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L122) **binary_expression** `dwLineNum - m_dwFirstCachedLine`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L122) **binary_expression** `m_pbCache + (dwLineNum - m_dwFirstCachedLine) * LINE_WIDTH`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L122) **init_declarator** `pbLine = m_pbCache + (dwLineNum - m_dwFirstCachedLine) * LINE_WIDTH`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L123) **binary_expression** `dwLineNum * LINE_WIDTH`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L123) **binary_expression** `m_dwFileSize - dwOffset`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L123) **init_declarator** `dwNumBytes = m_dwFileSize - dwOffset`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L123) **init_declarator** `dwOffset = dwLineNum * LINE_WIDTH`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L124) **binary_expression** `dwNumBytes > LINE_WIDTH`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L124) **if_statement** `if (dwNumBytes > LINE_WIDTH)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L125) **assignment_expression** `dwNumBytes = LINE_WIDTH`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L126) **init_declarator** `dwCharPos = 0`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L126) **init_declarator** `dwLinePos = 0`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L127) **binary_expression** `dwBytePos < dwNumBytes`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L127) **for_statement** `for (DWORD dwBytePos = 0; dwBytePos < dwNumBytes; ++dwBytePos)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L127) **init_declarator** `dwBytePos = 0`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L127) **update_expression** `++dwBytePos`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L129) **init_declarator** `bValue = pbLine[dwBytePos]`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L130) **binary_expression** `(bValue >> 4) & 0x0F`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L130) **binary_expression** `bValue >> 4`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L130) **init_declarator** `bDigit = (bValue >> 4) & 0x0F`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L131) **assignment_expression** `szHexLine[dwLinePos++] = bDigit < 0x0A ? bDigit + _T("<string>") : bDigit - 0x0A + _T("<string>")`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L131) **binary_expression** `bDigit + _T("<string>")`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L131) **binary_expression** `bDigit - 0x0A`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L131) **binary_expression** `bDigit - 0x0A + _T("<string>")`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L131) **binary_expression** `bDigit < 0x0A`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L131) **call_expression** `_T("<string>")`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L131) **conditional_expression** `bDigit < 0x0A ? bDigit + _T("<string>") : bDigit - 0x0A + _T("<string>")`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L131) **update_expression** `dwLinePos++`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L132) **assignment_expression** `bDigit = bValue & 0x0F`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L132) **binary_expression** `bValue & 0x0F`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L133) **assignment_expression** `szHexLine[dwLinePos++] = bDigit < 0x0A ? bDigit + _T("<string>") : bDigit - 0x0A + _T("<string>")`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L133) **binary_expression** `bDigit + _T("<string>")`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L133) **binary_expression** `bDigit - 0x0A`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L133) **binary_expression** `bDigit - 0x0A + _T("<string>")`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L133) **binary_expression** `bDigit < 0x0A`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L133) **call_expression** `_T("<string>")`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L133) **conditional_expression** `bDigit < 0x0A ? bDigit + _T("<string>") : bDigit - 0x0A + _T("<string>")`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L133) **update_expression** `dwLinePos++`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L134) **assignment_expression** `szHexLine[dwLinePos++] = _T("<string>")`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L134) **call_expression** `_T("<string>")`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L134) **update_expression** `dwLinePos++`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L135) **init_declarator** `wCharType = 0`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L136) **binary_expression** `(PCSTR)&bValue`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L136) **call_expression** `GetStringTypeA(LOCALE_USER_DEFAULT, CT_CTYPE1, (PCSTR)&bValue, 1, &wCharType)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L137) **binary_expression** `C1_ALPHA \| C1_DIGIT`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L137) **binary_expression** `C1_ALPHA \| C1_DIGIT \| C1_PUNCT`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L137) **binary_expression** `bValue == "<string>"`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L137) **binary_expression** `wCharType & (C1_ALPHA \| C1_DIGIT \| C1_PUNCT)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L137) **binary_expression** `wCharType & (C1_ALPHA \| C1_DIGIT \| C1_PUNCT) \|\| bValue == "<string>"`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L137) **if_statement** `if (wCharType & (C1_ALPHA \| C1_DIGIT \| C1_PUNCT) \|\| bValue == "<string>")`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L140) **assignment_expression** `dwCharPos += MultiByteToWideChar(CP_ACP, 0, (PCSTR)&bValue, 1, szTextLine + dwCharPos, 2)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L140) **binary_expression** `(PCSTR)&bValue`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L140) **binary_expression** `szTextLine + dwCharPos`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L140) **call_expression** `MultiByteToWideChar(CP_ACP, 0, (PCSTR)&bValue, 1, szTextLine + dwCharPos, 2)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L142) **assignment_expression** `szTextLine[dwCharPos++] = bValue`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L142) **update_expression** `dwCharPos++`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L146) **assignment_expression** `szTextLine[dwCharPos++] = _T("<string>")`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L146) **call_expression** `_T("<string>")`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L146) **update_expression** `dwCharPos++`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L150) **call_expression** `_T("<string>")`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L150) **call_expression** `_stprintf_s(szOffset, countof(szOffset), _T("<string>"), dwOffset)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L150) **call_expression** `countof(szOffset)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L151) **init_declarator** `nPosition = nHorPos`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L152) **call_expression** `TextOut(hdcMem, nPosition, nVertPos, szOffset, 10)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L153) **assignment_expression** `nPosition += nOffsetWidth`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L154) **call_expression** `TextOut(hdcMem, nPosition, nVertPos, szHexLine, dwLinePos)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L155) **assignment_expression** `nPosition += nLineWidth`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L156) **call_expression** `TextOut(hdcMem, nPosition, nVertPos, szTextLine, dwCharPos)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L157) **assignment_expression** `nVertPos += tmetr.tmHeight`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L160) **binary_expression** `nHorPos + nLinePos`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L160) **init_declarator** `nPosition = nHorPos + nLinePos`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L161) **call_expression** `MoveToEx(hdcMem, nPosition, nTopPos, NULL)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L162) **call_expression** `LineTo(hdcMem, nPosition, nBottomPos)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L165) **call_expression** `SetTextColor(hdcMem, rgbOldTextColor)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L166) **call_expression** `SetBkColor(hdcMem, rgbOldBackground)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L167) **if_statement** `if (hOldFont)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L168) **call_expression** `SelectFont(hdcMem, hOldFont)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L171) **call_expression** `BitBlt(hdc, prcPaint->left, prcPaint->top, nClientWidth, nClientHeight, hdcMem, prcPaint->left, prcPaint->top, SRCCOPY)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L172) **call_expression** `SelectBitmap(hdcMem, hbmpSafe)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L173) **call_expression** `DeleteDC(hdcMem)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L174) **call_expression** `DeleteBitmap(hbmpMem)`

### CHexView::ResizeHexView — [L181–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L181-L232)

`void CHexView::ResizeHexView(BOOL bIgnoreScrollPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L184) **call_expression** `GetTextMetrics(&tmetr)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L188) **call_expression** `GetClientRect(m_hwnd, &rcClient)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L189) **call_expression** `ZeroMemory(&sinfo, sizeof(sinfo))`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L189) **sizeof_expression** `sizeof(sinfo)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L190) **assignment_expression** `sinfo.cbSize = sizeof(sinfo)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L190) **sizeof_expression** `sizeof(sinfo)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L191) **assignment_expression** `sinfo.fMask = SIF_POS \| SIF_RANGE`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L191) **binary_expression** `SIF_POS \| SIF_RANGE`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L192) **call_expression** `GetScrollInfo(m_hwnd, SB_HORZ, &sinfo)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L193) **conditional_expression** `! bIgnoreScrollPos ? sinfo.nPos : 0`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L193) **init_declarator** `nOldHorPos = ! bIgnoreScrollPos ? sinfo.nPos : 0`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L193) **unary_expression** `! bIgnoreScrollPos`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L194) **binary_expression** `(10 + 3 * LINE_WIDTH + 2 + LINE_WIDTH) * tmetr.tmAveCharWidth`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L194) **binary_expression** `10 + 3 * LINE_WIDTH`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L194) **binary_expression** `10 + 3 * LINE_WIDTH + 2`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L194) **binary_expression** `10 + 3 * LINE_WIDTH + 2 + LINE_WIDTH`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L194) **binary_expression** `3 * LINE_WIDTH`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L194) **init_declarator** `nWidth = (10 + 3 * LINE_WIDTH + 2 + LINE_WIDTH) * tmetr.tmAveCharWidth`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L196) **assignment_expression** `sinfo.fMask = SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L196) **binary_expression** `SIF_POS \| SIF_PAGE`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L196) **binary_expression** `SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L197) **assignment_expression** `sinfo.nMin = 0`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L198) **binary_expression** `nWidth - 1`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L198) **binary_expression** `sinfo.nMax < nWidth - 1`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L198) **if_statement** `if (sinfo.nMax < nWidth - 1)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L199) **assignment_expression** `sinfo.nMax = nWidth - 1`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L199) **binary_expression** `nWidth - 1`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L200) **assignment_expression** `sinfo.nPage = rcClient.right`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L201) **call_expression** `ValidateScrollInfo(&sinfo)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L202) **binary_expression** `nOldHorPos - sinfo.nPos`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L202) **init_declarator** `nHorOffset = nOldHorPos - sinfo.nPos`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L203) **call_expression** `SetScrollInfo(m_hwnd, SB_HORZ, &sinfo, TRUE)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L205) **call_expression** `GetClientRect(m_hwnd, &rcClient)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L206) **call_expression** `ZeroMemory(&sinfo, sizeof(sinfo))`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L206) **sizeof_expression** `sizeof(sinfo)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L207) **assignment_expression** `sinfo.cbSize = sizeof(sinfo)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L207) **sizeof_expression** `sizeof(sinfo)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L209) **if_statement** `if (! bIgnoreScrollPos)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L209) **unary_expression** `! bIgnoreScrollPos`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L211) **assignment_expression** `sinfo.fMask = SIF_POS`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L212) **call_expression** `GetScrollInfo(m_hwnd, SB_VERT, &sinfo)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L213) **assignment_expression** `nOldVertPos = sinfo.nPos`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L216) **assignment_expression** `nOldVertPos = sinfo.nPos = 0`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L216) **assignment_expression** `sinfo.nPos = 0`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L217) **binary_expression** `m_dwFileSize / LINE_WIDTH`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L217) **init_declarator** `nNumLines = m_dwFileSize / LINE_WIDTH`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L218) **binary_expression** `m_dwFileSize % LINE_WIDTH`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L218) **if_statement** `if (m_dwFileSize % LINE_WIDTH)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L219) **update_expression** `++nNumLines`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L220) **assignment_expression** `sinfo.fMask = SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L220) **binary_expression** `SIF_POS \| SIF_PAGE`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L220) **binary_expression** `SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L221) **assignment_expression** `sinfo.nMin = 0`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L222) **assignment_expression** `sinfo.nMax = nNumLines > 0 ? nNumLines - 1 : 0`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L222) **binary_expression** `nNumLines - 1`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L222) **binary_expression** `nNumLines > 0`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L222) **conditional_expression** `nNumLines > 0 ? nNumLines - 1 : 0`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L223) **assignment_expression** `sinfo.nPage = rcClient.bottom / tmetr.tmHeight`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L223) **binary_expression** `rcClient.bottom / tmetr.tmHeight`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L224) **call_expression** `ValidateScrollInfo(&sinfo)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L225) **binary_expression** `(nOldVertPos - sinfo.nPos) * tmetr.tmHeight`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L225) **binary_expression** `nOldVertPos - sinfo.nPos`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L225) **init_declarator** `nVertOffset = (nOldVertPos - sinfo.nPos) * tmetr.tmHeight`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L226) **call_expression** `SetScrollInfo(m_hwnd, SB_VERT, &sinfo, TRUE)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L228) **call_expression** `GetClientRect(m_hwnd, &rcClient)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L230) **call_expression** `ScrollWindowEx(m_hwnd, nHorOffset, nVertOffset, &rcClient, &rcClient, NULL, NULL, SW_INVALIDATE)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L231) **call_expression** `UpdateWindow(m_hwnd)`

### CHexView::GetTextMetrics — [L237–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L237-L245)

`void CHexView::GetTextMetrics(PTEXTMETRIC pTextMetric)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L239) **call_expression** `GetDC(m_hwnd)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L239) **init_declarator** `hdc = GetDC(m_hwnd)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L240) **call_expression** `SelectFont(hdc, g_pResManager->m_hFixedFont)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L240) **conditional_expression** `g_pResManager->m_hFixedFont ? SelectFont(hdc, g_pResManager->m_hFixedFont) : NULL`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L240) **init_declarator** `hOldFont = g_pResManager->m_hFixedFont ? SelectFont(hdc, g_pResManager->m_hFixedFont) : NULL`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L241) **call_expression** `::GetTextMetrics(hdc, pTextMetric)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L242) **if_statement** `if (hOldFont)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L243) **call_expression** `SelectFont(hdc, hOldFont)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L244) **call_expression** `ReleaseDC(m_hwnd, hdc)`

### CHexView::ScrollHexView — [L251–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L251-L324)

`void CHexView::ScrollHexView(int nScrollBarType, int nScrollCode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L253) **binary_expression** `nScrollBarType == SB_HORZ`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L253) **binary_expression** `nScrollBarType == SB_HORZ \|\| nScrollBarType == SB_VERT`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L253) **binary_expression** `nScrollBarType == SB_VERT`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L253) **call_expression** `_ASSERTE(nScrollBarType == SB_HORZ \|\| nScrollBarType == SB_VERT)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L256) **call_expression** `ZeroMemory(&sinfo, sizeof(sinfo))`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L256) **sizeof_expression** `sizeof(sinfo)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L257) **assignment_expression** `sinfo.cbSize = sizeof(sinfo)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L257) **sizeof_expression** `sizeof(sinfo)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L258) **assignment_expression** `sinfo.fMask = SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L258) **binary_expression** `SIF_POS \| SIF_PAGE`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L258) **binary_expression** `SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L259) **binary_expression** `nScrollCode == SB_THUMBTRACK`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L259) **if_statement** `if (nScrollCode == SB_THUMBTRACK)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L260) **assignment_expression** `sinfo.fMask \|= SIF_TRACKPOS`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L261) **call_expression** `GetScrollInfo(m_hwnd, nScrollBarType, &sinfo)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L262) **init_declarator** `nOldPos = sinfo.nPos`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L265) **call_expression** `GetTextMetrics(&tmetr)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L266) **binary_expression** `nScrollBarType == SB_HORZ`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L266) **conditional_expression** `nScrollBarType == SB_HORZ ? tmetr.tmAveCharWidth : 1`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L266) **init_declarator** `nLineOffset = nScrollBarType == SB_HORZ ? tmetr.tmAveCharWidth : 1`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L268) **switch_statement** `switch (nScrollCode)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L270) **case_statement** `case SB_LINEUP`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L272) **assignment_expression** `sinfo.nPos -= nLineOffset`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L273) **break_statement** `break;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L274) **case_statement** `case SB_LINEDOWN`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L276) **assignment_expression** `sinfo.nPos += nLineOffset`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L277) **break_statement** `break;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L278) **case_statement** `case SB_PAGEUP`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L280) **assignment_expression** `sinfo.nPos -= sinfo.nPage`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L281) **break_statement** `break;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L282) **case_statement** `case SB_PAGEDOWN`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L284) **assignment_expression** `sinfo.nPos += sinfo.nPage`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L285) **break_statement** `break;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L286) **case_statement** `case SB_THUMBTRACK`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L287) **assignment_expression** `sinfo.nPos = sinfo.nTrackPos`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L288) **break_statement** `break;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L289) **case_statement** `case SB_TOP`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L291) **assignment_expression** `sinfo.nPos = 0`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L292) **break_statement** `break;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L293) **case_statement** `case SB_BOTTOM`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L295) **assignment_expression** `sinfo.nPos = sinfo.nMax`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L296) **break_statement** `break;`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L297) **case_statement** `default`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L298) **return_statement** `return;`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L300) **call_expression** `ValidateScrollInfo(&sinfo)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L301) **assignment_expression** `sinfo.fMask = SIF_POS`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L302) **call_expression** `SetScrollInfo(m_hwnd, nScrollBarType, &sinfo, TRUE)`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L304) **binary_expression** `sinfo.nPos != nOldPos`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L304) **if_statement** `if (sinfo.nPos != nOldPos)`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L307) **binary_expression** `nScrollBarType == SB_HORZ`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L307) **if_statement** `if (nScrollBarType == SB_HORZ)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L309) **assignment_expression** `nHorOffset = nOldPos - sinfo.nPos`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L309) **binary_expression** `nOldPos - sinfo.nPos`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L310) **assignment_expression** `nVertOffset = 0`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L314) **assignment_expression** `nHorOffset = 0`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L315) **assignment_expression** `nVertOffset = (nOldPos - sinfo.nPos) * tmetr.tmHeight`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L315) **binary_expression** `(nOldPos - sinfo.nPos) * tmetr.tmHeight`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L315) **binary_expression** `nOldPos - sinfo.nPos`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L319) **call_expression** `GetClientRect(m_hwnd, &rcClient)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L321) **call_expression** `ScrollWindowEx(m_hwnd, nHorOffset, nVertOffset, &rcClient, &rcClient, NULL, NULL, SW_INVALIDATE)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L322) **call_expression** `UpdateWindow(m_hwnd)`

### CHexView::HexViewWndProc — [L332–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L332-L442)

`LRESULT CALLBACK CHexView::HexViewWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L339) **call_expression** `GetWindowLongPtr(hwnd, GWLP_USERDATA)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L339) **cast_expression** `(CHexView*)GetWindowLongPtr(hwnd, GWLP_USERDATA)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L339) **init_declarator** `* _this = (CHexView*)GetWindowLongPtr(hwnd, GWLP_USERDATA)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L340) **binary_expression** `_this != NULL`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L340) **call_expression** `_ASSERTE(_this != NULL)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L341) **switch_statement** `switch(uMsg)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L343) **case_statement** `case WM_LBUTTONDOWN`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L344) **call_expression** `SetFocus(hwnd)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L345) **return_statement** `return 0;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L346) **case_statement** `case WM_ERASEBKGND`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L347) **return_statement** `return TRUE;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L348) **case_statement** `case WM_PAINT`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L349) **assignment_expression** `hdc = (HDC)wParam`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L349) **cast_expression** `(HDC)wParam`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L350) **if_statement** `if (! hdc)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L350) **unary_expression** `! hdc`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L352) **assignment_expression** `hdc = BeginPaint(hwnd, &ps)`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L352) **call_expression** `BeginPaint(hwnd, &ps)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L353) **if_statement** `if (hdc)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L355) **call_expression** `_this->DrawHexView(hdc, &ps.rcPaint)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L356) **call_expression** `EndPaint(hwnd, &ps)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L360) **call_expression** `_this->DrawHexView(hdc, NULL)`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L361) **return_statement** `return 0;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L362) **case_statement** `case WM_PRINTCLIENT`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L363) **assignment_expression** `hdc = (HDC)wParam`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L363) **cast_expression** `(HDC)wParam`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L364) **call_expression** `_this->DrawHexView(hdc, NULL)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L365) **return_statement** `return 0;`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L366) **case_statement** `case WM_SIZE`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L367) **call_expression** `_this->ResizeHexView(FALSE)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L368) **return_statement** `return 0;`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L369) **case_statement** `case WM_KEYDOWN`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L370) **switch_statement** `switch (wParam)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L372) **case_statement** `case VK_LEFT`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L373) **call_expression** `_this->ScrollHexView(SB_HORZ, SB_LINELEFT)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L374) **break_statement** `break;`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L375) **case_statement** `case VK_UP`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L376) **call_expression** `_this->ScrollHexView(SB_VERT, SB_LINEUP)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L377) **break_statement** `break;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L378) **case_statement** `case VK_RIGHT`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L379) **call_expression** `_this->ScrollHexView(SB_HORZ, SB_LINERIGHT)`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L380) **break_statement** `break;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L381) **case_statement** `case VK_DOWN`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L382) **call_expression** `_this->ScrollHexView(SB_VERT, SB_LINEDOWN)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L383) **break_statement** `break;`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L384) **case_statement** `case VK_HOME`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L385) **binary_expression** `GetKeyState(VK_CONTROL) < 0`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L385) **call_expression** `GetKeyState(VK_CONTROL)`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L385) **if_statement** `if (GetKeyState(VK_CONTROL) < 0)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L386) **call_expression** `_this->ScrollHexView(SB_VERT, SB_TOP)`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L388) **call_expression** `_this->ScrollHexView(SB_HORZ, SB_LEFT)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L389) **break_statement** `break;`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L390) **case_statement** `case VK_END`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L391) **binary_expression** `GetKeyState(VK_CONTROL) < 0`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L391) **call_expression** `GetKeyState(VK_CONTROL)`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L391) **if_statement** `if (GetKeyState(VK_CONTROL) < 0)`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L392) **call_expression** `_this->ScrollHexView(SB_VERT, SB_BOTTOM)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L394) **call_expression** `_this->ScrollHexView(SB_HORZ, SB_RIGHT)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L395) **break_statement** `break;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L396) **case_statement** `case VK_PRIOR`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L397) **call_expression** `_this->ScrollHexView(SB_VERT, SB_PAGEUP)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L398) **break_statement** `break;`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L399) **case_statement** `case VK_NEXT`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L400) **call_expression** `_this->ScrollHexView(SB_VERT, SB_PAGEDOWN)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L401) **break_statement** `break;`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L403) **return_statement** `return 0;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L404) **case_statement** `case WM_HSCROLL`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L405) **call_expression** `LOWORD(wParam)`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L405) **call_expression** `_this->ScrollHexView(SB_HORZ, LOWORD(wParam))`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L406) **return_statement** `return 0;`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L407) **case_statement** `case WM_VSCROLL`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L408) **call_expression** `LOWORD(wParam)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L408) **call_expression** `_this->ScrollHexView(SB_VERT, LOWORD(wParam))`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L409) **return_statement** `return 0;`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L410) **case_statement** `case WM_MOUSEWHEEL`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L411) **assignment_expression** `zDelta = (int)(short)HIWORD(wParam)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L411) **call_expression** `HIWORD(wParam)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L411) **cast_expression** `(int)(short)HIWORD(wParam)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L411) **cast_expression** `(short)HIWORD(wParam)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L412) **binary_expression** `_this->m_nWheelLines == WHEEL_PAGESCROLL`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L412) **if_statement** `if (_this->m_nWheelLines == WHEEL_PAGESCROLL)`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L413) **assignment_expression** `nScrollCode = zDelta > 0 ? SB_PAGEUP : SB_PAGEDOWN`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L413) **binary_expression** `zDelta > 0`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L413) **conditional_expression** `zDelta > 0 ? SB_PAGEUP : SB_PAGEDOWN`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L415) **assignment_expression** `nScrollCode = zDelta > 0 ? SB_LINEUP : SB_LINEDOWN`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L415) **binary_expression** `zDelta > 0`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L415) **conditional_expression** `zDelta > 0 ? SB_LINEUP : SB_LINEDOWN`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L416) **assignment_expression** `zTotal = abs(zDelta) / WHEEL_DELTA`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L416) **binary_expression** `abs(zDelta) / WHEEL_DELTA`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L416) **call_expression** `abs(zDelta)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L417) **binary_expression** `_this->m_nWheelLines != WHEEL_PAGESCROLL`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L417) **if_statement** `if (_this->m_nWheelLines != WHEEL_PAGESCROLL)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L418) **assignment_expression** `zTotal *= _this->m_nWheelLines`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L419) **assignment_expression** `lWindowStyle = GetWindowLong(hwnd, GWL_STYLE)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L419) **call_expression** `GetWindowLong(hwnd, GWL_STYLE)`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L421) **binary_expression** `lWindowStyle & WS_VSCROLL`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L421) **if_statement** `if (lWindowStyle & WS_VSCROLL)`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L422) **assignment_expression** `nScrollBarType = SB_VERT`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L423) **binary_expression** `lWindowStyle & WS_HSCROLL`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L423) **if_statement** `if (lWindowStyle & WS_HSCROLL)`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L424) **assignment_expression** `nScrollBarType = SB_HORZ`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L426) **return_statement** `return 0;`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L427) **binary_expression** `i < zTotal`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L427) **for_statement** `for (int i = 0; i < zTotal; ++i)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L427) **init_declarator** `i = 0`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L427) **update_expression** `++i`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L428) **call_expression** `_this->ScrollHexView(nScrollBarType, nScrollCode)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L429) **return_statement** `return 0;`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L430) **case_statement** `case WM_SETTINGCHANGE`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L431) **binary_expression** `wParam == SPI_SETWHEELSCROLLLINES`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L431) **if_statement** `if (wParam == SPI_SETWHEELSCROLLLINES)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L433) **call_expression** `SystemParametersInfo(SPI_GETWHEELSCROLLLINES, 0, &_this->m_nWheelLines, 0)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L433) **if_statement** `if (! SystemParametersInfo(SPI_GETWHEELSCROLLLINES, 0, &_this->m_nWheelLines, 0))`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L433) **unary_expression** `! SystemParametersInfo(SPI_GETWHEELSCROLLLINES, 0, &_this->m_nWheelLines, 0)`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L434) **assignment_expression** `_this->m_nWheelLines = g_dwDefaultNumWheels`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L436) **return_statement** `return 0;`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L437) **case_statement** `case WM_GETDLGCODE`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L438) **return_statement** `return DLGC_WANTARROWS;`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L439) **case_statement** `default`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L440) **call_expression** `DefWindowProc(hwnd, uMsg, wParam, lParam)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L440) **return_statement** `return DefWindowProc(hwnd, uMsg, wParam, lParam);`

### CHexView::Attach — [L447–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L447-L463)

`void CHexView::Attach(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L449) **binary_expression** `hwnd != NULL`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L449) **call_expression** `_ASSERTE(hwnd != NULL)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L450) **binary_expression** `m_hwnd == NULL`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L450) **call_expression** `_ASSERTE(m_hwnd == NULL)`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L451) **binary_expression** `g_pResManager != NULL`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L451) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L453) **call_expression** `SystemParametersInfo(SPI_GETWHEELSCROLLLINES, 0, &m_nWheelLines, 0)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L453) **if_statement** `if (! SystemParametersInfo(SPI_GETWHEELSCROLLLINES, 0, &m_nWheelLines, 0))`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L453) **unary_expression** `! SystemParametersInfo(SPI_GETWHEELSCROLLLINES, 0, &m_nWheelLines, 0)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L454) **assignment_expression** `m_nWheelLines = g_dwDefaultNumWheels`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L456) **assignment_expression** `m_hwnd = hwnd`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L457) **assignment_expression** `m_pfnOldHexViewWndProc = SubclassWindow(hwnd, HexViewWndProc)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L457) **call_expression** `SubclassWindow(hwnd, HexViewWndProc)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L458) **call_expression** `SetWindowLongPtr(hwnd, GWLP_USERDATA, (LONG_PTR)this)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L458) **cast_expression** `(LONG_PTR)this`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L460) **assignment_expression** `m_lOldStyle = GetWindowLong(hwnd, GWL_STYLE)`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L460) **call_expression** `GetWindowLong(hwnd, GWL_STYLE)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L461) **call_expression** `ResizeHexView(TRUE)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L462) **call_expression** `InvalidateRect(m_hwnd, NULL, FALSE)`

### CHexView::Detach — [L465–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L465-L483)

`void CHexView::Detach(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L467) **if_statement** `if (m_pfnOldHexViewWndProc)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L469) **call_expression** `SubclassWindow(m_hwnd, m_pfnOldHexViewWndProc)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L470) **call_expression** `SetWindowLongPtr(m_hwnd, GWLP_USERDATA, NULL)`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L473) **call_expression** `ZeroMemory(&sinfo, sizeof(sinfo))`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L473) **sizeof_expression** `sizeof(sinfo)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L474) **assignment_expression** `sinfo.cbSize = sizeof(sinfo)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L474) **sizeof_expression** `sizeof(sinfo)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L475) **assignment_expression** `sinfo.fMask = SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L475) **binary_expression** `SIF_POS \| SIF_PAGE`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L475) **binary_expression** `SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L476) **call_expression** `SetScrollInfo(m_hwnd, SB_HORZ, &sinfo, FALSE)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L477) **call_expression** `SetScrollInfo(m_hwnd, SB_VERT, &sinfo, FALSE)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L478) **call_expression** `SetWindowLong(m_hwnd, GWL_STYLE, m_lOldStyle)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L480) **call_expression** `InvalidateRect(m_hwnd, NULL, TRUE)`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L481) **call_expression** `InitVars()`

### CHexView::SetFile — [L488–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L488-L498)

`void CHexView::SetFile(HANDLE hFile)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L490) **binary_expression** `hFile != INVALID_HANDLE_VALUE`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L490) **call_expression** `_ASSERTE(hFile != INVALID_HANDLE_VALUE)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L491) **binary_expression** `m_hFile == INVALID_HANDLE_VALUE`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L491) **call_expression** `_ASSERTE(m_hFile == INVALID_HANDLE_VALUE)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L492) **binary_expression** `m_hwnd != NULL`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L492) **call_expression** `_ASSERTE(m_hwnd != NULL)`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L493) **assignment_expression** `m_hFile = hFile`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L494) **call_expression** `SetFilePointer(hFile, 0, NULL, FILE_BEGIN)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L495) **call_expression** `LoadCache()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L496) **call_expression** `ResizeHexView(TRUE)`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L497) **call_expression** `InvalidateRect(m_hwnd, NULL, FALSE)`

### CHexView::ResetFile — [L500–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L500-L506)

`void CHexView::ResetFile(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L502) **assignment_expression** `m_hFile = INVALID_HANDLE_VALUE`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L503) **assignment_expression** `m_dwFileSize = 0`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L503) **assignment_expression** `m_dwFirstCachedLine = m_dwFileSize = 0`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L504) **delete_expression** `delete[] m_pbCache`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L505) **assignment_expression** `m_pbCache = NULL`

### CHexView::LoadCache — [L508–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L508-L525)

`void CHexView::LoadCache(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L510) **binary_expression** `m_hFile != INVALID_HANDLE_VALUE`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L510) **call_expression** `_ASSERTE(m_hFile != INVALID_HANDLE_VALUE)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L511) **assignment_expression** `m_dwFileSize = GetFileSize(m_hFile, NULL)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L511) **call_expression** `GetFileSize(m_hFile, NULL)`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L512) **assignment_expression** `m_dwFirstCachedLine = 0`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L513) **call_expression** `min(m_dwFileSize, CACHE_SIZE)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L513) **init_declarator** `dwCacheSize = min(m_dwFileSize, CACHE_SIZE)`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L514) **assignment_expression** `m_pbCache = new BYTE[dwCacheSize]`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L514) **new_expression** `new BYTE[dwCacheSize]`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L515) **binary_expression** `m_pbCache == NULL`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L515) **if_statement** `if (m_pbCache == NULL)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L517) **call_expression** `ResetFile()`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L518) **goto_statement** `goto end;`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L520) **init_declarator** `dwNumRead = 0`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L521) **call_expression** `ReadFile(m_hFile, m_pbCache, dwCacheSize, &dwNumRead, NULL)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L524) **call_expression** `ResizeHexView(TRUE)`

### CHexView::CacheLine — [L530–581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L530-L581)

`void CHexView::CacheLine(DWORD dwCachedLineNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L532) **call_expression** `min(m_dwFileSize, CACHE_SIZE)`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L532) **init_declarator** `dwCacheSize = min(m_dwFileSize, CACHE_SIZE)`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L533) **binary_expression** `dwCacheSize / LINE_WIDTH`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L533) **init_declarator** `dwNumCachedLines = dwCacheSize / LINE_WIDTH`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L534) **binary_expression** `dwCacheSize % LINE_WIDTH`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L534) **if_statement** `if (dwCacheSize % LINE_WIDTH)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L535) **update_expression** `++dwNumCachedLines`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L536) **binary_expression** `dwCachedLineNum < m_dwFirstCachedLine + dwNumCachedLines`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L536) **binary_expression** `dwCachedLineNum >= m_dwFirstCachedLine`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L536) **binary_expression** `dwCachedLineNum >= m_dwFirstCachedLine && dwCachedLineNum < m_dwFirstCachedLine + dwNumCachedLines`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L536) **binary_expression** `m_dwFirstCachedLine + dwNumCachedLines`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L536) **if_statement** `if (dwCachedLineNum >= m_dwFirstCachedLine && dwCachedLineNum < m_dwFirstCachedLine + dwNumCachedLines)`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L537) **return_statement** `return;`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L539) **binary_expression** `NUMBER_OF_CACHED_LINES / 2`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L539) **binary_expression** `dwCachedLineNum - NUMBER_OF_CACHED_LINES / 2`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L539) **binary_expression** `dwCachedLineNum > NUMBER_OF_CACHED_LINES / 2`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L539) **conditional_expression** `dwCachedLineNum > NUMBER_OF_CACHED_LINES / 2 ? dwCachedLineNum - NUMBER_OF_CACHED_LINES / 2 : 0`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L539) **init_declarator** `dwFirstCachedLine = dwCachedLineNum > NUMBER_OF_CACHED_LINES / 2 ? dwCachedLineNum - NUMBER_OF_CACHED_LINES / 2 : 0`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L541) **binary_expression** `dwFirstCachedLine < m_dwFirstCachedLine + dwNumCachedLines`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L541) **binary_expression** `m_dwFirstCachedLine + dwNumCachedLines`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L541) **binary_expression** `m_dwFirstCachedLine <= dwFirstCachedLine`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L541) **binary_expression** `m_dwFirstCachedLine <= dwFirstCachedLine && dwFirstCachedLine < m_dwFirstCachedLine + dwNumCachedLines`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L541) **if_statement** `if (m_dwFirstCachedLine <= dwFirstCachedLine && dwFirstCachedLine < m_dwFirstCachedLine + dwNumCachedLines)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L543) **assignment_expression** `dwFirstMappedLine = dwFirstCachedLine`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L544) **assignment_expression** `dwNumMappedLines = dwNumCachedLines - (dwFirstCachedLine - m_dwFirstCachedLine)`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L544) **binary_expression** `dwFirstCachedLine - m_dwFirstCachedLine`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L544) **binary_expression** `dwNumCachedLines - (dwFirstCachedLine - m_dwFirstCachedLine)`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L545) **assignment_expression** `dwFirstLoadedLine = dwFirstMappedLine + dwNumMappedLines`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L545) **binary_expression** `dwFirstMappedLine + dwNumMappedLines`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L546) **assignment_expression** `dwNumLoadedLines = dwNumCachedLines - dwNumMappedLines`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L546) **binary_expression** `dwNumCachedLines - dwNumMappedLines`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L547) **assignment_expression** `dwFromMemOffset = (dwFirstMappedLine - m_dwFirstCachedLine) * LINE_WIDTH`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L547) **binary_expression** `(dwFirstMappedLine - m_dwFirstCachedLine) * LINE_WIDTH`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L547) **binary_expression** `dwFirstMappedLine - m_dwFirstCachedLine`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L548) **assignment_expression** `dwToMemOffset = 0`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L549) **assignment_expression** `dwLoadOffset = dwNumMappedLines * LINE_WIDTH`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L549) **binary_expression** `dwNumMappedLines * LINE_WIDTH`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L551) **binary_expression** `dwFirstCachedLine + dwNumCachedLines`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L551) **binary_expression** `dwFirstCachedLine <= m_dwFirstCachedLine`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L551) **binary_expression** `dwFirstCachedLine <= m_dwFirstCachedLine && m_dwFirstCachedLine < dwFirstCachedLine + dwNumCachedLines`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L551) **binary_expression** `m_dwFirstCachedLine < dwFirstCachedLine + dwNumCachedLines`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L551) **if_statement** `if (dwFirstCachedLine <= m_dwFirstCachedLine && m_dwFirstCachedLine < dwFirstCachedLine + dwNumCachedLines)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L553) **assignment_expression** `dwFirstMappedLine = m_dwFirstCachedLine`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L554) **assignment_expression** `dwNumMappedLines = dwNumCachedLines - (m_dwFirstCachedLine - dwFirstCachedLine)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L554) **binary_expression** `dwNumCachedLines - (m_dwFirstCachedLine - dwFirstCachedLine)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L554) **binary_expression** `m_dwFirstCachedLine - dwFirstCachedLine`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L555) **assignment_expression** `dwFirstLoadedLine = dwFirstCachedLine`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L556) **assignment_expression** `dwNumLoadedLines = dwNumCachedLines - dwNumMappedLines`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L556) **binary_expression** `dwNumCachedLines - dwNumMappedLines`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L557) **assignment_expression** `dwFromMemOffset = (dwFirstMappedLine - m_dwFirstCachedLine) * LINE_WIDTH`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L557) **binary_expression** `(dwFirstMappedLine - m_dwFirstCachedLine) * LINE_WIDTH`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L557) **binary_expression** `dwFirstMappedLine - m_dwFirstCachedLine`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L558) **assignment_expression** `dwToMemOffset = dwNumLoadedLines * LINE_WIDTH`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L558) **binary_expression** `dwNumLoadedLines * LINE_WIDTH`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L559) **assignment_expression** `dwLoadOffset = 0`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L563) **assignment_expression** `dwFirstMappedLine = dwNumMappedLines = dwFromMemOffset = dwToMemOffset = 0`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L563) **assignment_expression** `dwFromMemOffset = dwToMemOffset = 0`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L563) **assignment_expression** `dwNumMappedLines = dwFromMemOffset = dwToMemOffset = 0`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L563) **assignment_expression** `dwToMemOffset = 0`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L564) **assignment_expression** `dwFirstLoadedLine = dwFirstCachedLine`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L565) **assignment_expression** `dwNumLoadedLines = dwNumCachedLines`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L566) **assignment_expression** `dwLoadOffset = 0`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L569) **binary_expression** `m_pbCache != NULL`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L569) **call_expression** `_ASSERTE(m_pbCache != NULL)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L570) **binary_expression** `dwNumMappedLines > 0`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L570) **if_statement** `if (dwNumMappedLines > 0)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L571) **binary_expression** `dwNumMappedLines * LINE_WIDTH`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L571) **binary_expression** `m_pbCache + dwFromMemOffset`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L571) **binary_expression** `m_pbCache + dwToMemOffset`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L571) **call_expression** `MoveMemory(m_pbCache + dwToMemOffset, m_pbCache + dwFromMemOffset, dwNumMappedLines * LINE_WIDTH)`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L573) **binary_expression** `dwNumLoadedLines > 0`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L573) **if_statement** `if (dwNumLoadedLines > 0)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L575) **binary_expression** `dwFirstLoadedLine * LINE_WIDTH`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L575) **call_expression** `SetFilePointer(m_hFile, dwFirstLoadedLine * LINE_WIDTH, NULL, FILE_BEGIN)`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L576) **init_declarator** `dwNumRead = 0`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L577) **binary_expression** `dwNumLoadedLines * LINE_WIDTH`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L577) **binary_expression** `m_pbCache + dwLoadOffset`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L577) **call_expression** `ReadFile(m_hFile, m_pbCache + dwLoadOffset, dwNumLoadedLines * LINE_WIDTH, &dwNumRead, NULL)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L580) **assignment_expression** `m_dwFirstCachedLine = dwFirstCachedLine`

## Global, member initializer and inline expression evidence
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L35) **init_declarator** `g_dwDefaultNumWheels = 3`

## Call-name cross-reference candidates
- [`BeginPaint`](../../symbols/4f.md#sym-4f791d00ad7e9e397f3ea0a9a014f2b780b3eb06): [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L352)
- [`BitBlt`](../../symbols/ef.md#sym-ef04d99519f916726cba31d88e4525ee1ceb8a90): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L171)
- [`CacheLine`](../../symbols/1a.md#sym-1a1512a856e62690a84315cddc5e14acc1f63da8): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L120)
- [`CreateCompatibleBitmap`](../../symbols/f5.md#sym-f5c4dc4340198bce432c2ff6f9ae948e237e8a5f): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L66)
- [`CreateCompatibleDC`](../../symbols/23.md#sym-23b5b23ac173fb6124a8d363ab25b0ca8542ccae): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L70)
- [`CreateRectRgnIndirect`](../../symbols/c7.md#sym-c7727e35cdc534639084f499e9d278328c9751b1): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L82)
- [`DefWindowProc`](../../symbols/cc.md#sym-ccb6ab31064893bd4ee070155bf2d29ddab2c0e5): [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L440)
- [`DeleteBitmap`](../../symbols/d8.md#sym-d80d4186e1ee263006eabb83402c8e8b0dfadcf7): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L73), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L174)
- [`DeleteDC`](../../symbols/28.md#sym-2895fb6921128ce96af4e78751dd856e84a5c9b2): [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L173)
- [`DeleteRgn`](../../symbols/fd.md#sym-fde0d041f51826ddcbf48e4c70682da4ac5ec634): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L84)
- [`DrawHexView`](../../symbols/29.md#sym-29875d455c26d09bc31ef4538092b6af11011123): [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L355), [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L360), [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L364)
- [`EndPaint`](../../symbols/50.md#sym-50ddae5da05e39a228df4e581d7f40d61214edd7): [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L356)
- [`FillRect`](../../symbols/3e.md#sym-3e6845a88325da068c43c84b9f0ee34991c25134): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L88)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L56), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L188), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L205), [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L228), [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L319)
- [`GetDC`](../../symbols/ec.md#sym-ec6b18272d100c2c9393e38b888d139e0d1f66a6): [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L239)
- [`GetFileSize`](../../symbols/ca.md#sym-ca029d0e848a5c50bd8f8b65a8b59e91056276c2): [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L511)
- [`GetKeyState`](../../symbols/af.md#sym-afb4640b4553159c47717d099e0a97901f2a985c): [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L385), [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L391)
- [`GetScrollInfo`](../../symbols/fe.md#sym-fe234e1820c8e5ad21ed9603a5c597cb162a8934): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L192), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L212), [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L261)
- [`GetScrollPos`](../../symbols/e4.md#sym-e4d2327fc8fcb51692b49e990c33d027d9a657b6): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L99), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L104)
- [`GetStringTypeA`](../../symbols/13.md#sym-138d637a3fcc21f88f667a82fd9af217fe939c37): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L136)
- [`GetSysColor`](../../symbols/08.md#sym-086c0232928f6ffe608babae68f89709b3d1ea2c): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L90), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L91)
- [`GetTextMetrics`](../../symbols/1b.md#sym-1b63a7610b52bf579f71586534534eaa3ad177c8): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L94), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L184), [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L241), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L265)
- [`GetWindowLong`](../../symbols/5a.md#sym-5ada07b40b90c794e7ab5638a6859d763762fb66): [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L419), [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L460)
- [`GetWindowLongPtr`](../../symbols/3c.md#sym-3cd662b3e4d65d004c1b3376dfd35c69c298d967): [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L339)
- [`HIWORD`](../../symbols/9c.md#sym-9c58cf92622b194b459de86fc4a3bd735a09ca45): [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L411)
- [`InitVars`](../../symbols/e8.md#sym-e85898c23538114de12aeb023964b1c62e9a900e): [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L481)
- [`InvalidateRect`](../../symbols/00.md#sym-008d7ffdaae610b8a5008f8d13c2529038ea85b9): [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L462), [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L480), [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L497)
- [`IsRectEmpty`](../../symbols/06.md#sym-06bbeea560547783fff77a6fd10caec57b57ddfd): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L59)
- [`LOWORD`](../../symbols/b8.md#sym-b81f7d14b0cbc51adf9b004966244f9c24d44d57): [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L405), [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L408)
- [`LineTo`](../../symbols/37.md#sym-3723de4703fa66a6b554bf15c8f0ff535f55c2ef): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L162)
- [`LoadCache`](../../symbols/4c.md#sym-4c99d9ce90befce22f453d69e8fe3b19c7552e22): [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L495)
- [`MoveMemory`](../../symbols/70.md#sym-7075bd549f333e69f3cd7cdcc4ae53fdae690fc9): [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L571)
- [`MoveToEx`](../../symbols/db.md#sym-db13b25123df58a45ac8df713af78d178791e4fa): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L161)
- [`MultiByteToWideChar`](../../symbols/52.md#sym-521b4d34287cd8038dacba8301501692a37c7278): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L140)
- [`ReadFile`](../../symbols/d7.md#sym-d7fd01a502310e8357802950d90a33ad1c88b094): [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L521), [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L577)
- [`ReleaseDC`](../../symbols/3b.md#sym-3b9755e62695388a7284cbc7a067ae3a3f1b23d0): [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L244)
- [`ResetFile`](../../symbols/ea.md#sym-ea9b5d8cb0b7182acb671110ae209372b1605e8c): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L43), [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L517)
- [`ResizeHexView`](../../symbols/00.md#sym-00ebea369bca7ea37606d36ee5bae5c25139ef97): [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L367), [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L461), [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L496), [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L524)
- [`ScrollHexView`](../../symbols/f2.md#sym-f21b12eb226a1b0e424f893f920aafa1b85bcca9): [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L373), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L376), [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L379), [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L382), [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L386), [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L388), [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L392), [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L394), [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L397), [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L400), [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L405), [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L408), [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L428)
- [`ScrollWindowEx`](../../symbols/0b.md#sym-0b24e5f605342ae87d212c71d65d789127db4319): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L230), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L321)
- [`SelectBitmap`](../../symbols/dc.md#sym-dc2331bad3cfa344a30f99f27e529f7e188949c7): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L77), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L172)
- [`SelectClipRgn`](../../symbols/9f.md#sym-9fe504c7d067d306535109ae78969a53f0a37dc8): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L83)
- [`SelectFont`](../../symbols/16.md#sym-1663e5d3e49e7f0dd329de0de2fd805d9f03027a): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L92), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L168), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L240), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L243)
- [`SetBkColor`](../../symbols/42.md#sym-42b976a949fae98600db82db15f7122f898efa2d): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L91), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L166)
- [`SetFilePointer`](../../symbols/f7.md#sym-f76cd4965dcfa85b406601a5fcdb9329b928f450): [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L494), [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L575)
- [`SetFocus`](../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L344)
- [`SetScrollInfo`](../../symbols/99.md#sym-9977580b81f3977a80338030d37d3705930119e8): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L203), [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L226), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L302), [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L476), [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L477)
- [`SetTextColor`](../../symbols/5c.md#sym-5cfe04ca3c9cfc2f93b6ed6fe29af49d7e630c53): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L90), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L165)
- [`SetViewportOrgEx`](../../symbols/33.md#sym-33b1ff71f233369163e38c2c528be2bab33f42fe): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L76)
- [`SetWindowLong`](../../symbols/39.md#sym-3925a23c6bc3f89b80e9f8808ac3ba32b7da4e6a): [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L478)
- [`SetWindowLongPtr`](../../symbols/5f.md#sym-5f5b0d6f4765cb539d1bdc20440c8945d9e797f3): [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L458), [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L470)
- [`SubclassWindow`](../../symbols/9a.md#sym-9a3e1d1131c510565b0f69c3be4963bde59959ba): [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L457), [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L469)
- [`SystemParametersInfo`](../../symbols/0b.md#sym-0bce05ba9c40f04040df65886b41e912c9435c68): [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L433), [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L453)
- [`TextOut`](../../symbols/37.md#sym-3736eb9fa3f3adb037df26d0578f8dd1c6bb5449): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L152), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L154), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L156)
- [`UpdateWindow`](../../symbols/fc.md#sym-fc3a718c839e0d06108118f55ce3a92f5f9881dd): [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L231), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L322)
- [`ValidateScrollInfo`](../../symbols/aa.md#sym-aad721c7a474a2767a12957b41d03db73724112b): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L201), [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L224), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L300)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L189), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L206), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L256), [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L473)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L52), [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L253), [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L340), [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L449), [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L450), [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L451), [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L490), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L491), [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L492), [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L510), [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L569)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L131), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L133), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L134), [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L146), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L150)
- [`_stprintf_s`](../../symbols/89.md#sym-89d7a2f9ab964719c42c4993439fb60abc4ba1a1): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L150)
- [`abs`](../../symbols/82.md#sym-82451b41fd7878180b6aa2b54e369cbec4e8032c): [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L416)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L150)
- [`min`](../../symbols/b6.md#sym-b6c935d4f3c7b220fa038613a1f9c1b56b255a86): [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L513), [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L532)

## Lexical fallback (review macro or parser coverage)
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L50) `void CHexView::DrawHexView(HDC hdc, const RECT* prcPaint)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L145) `else`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L215) `else`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L312) `else`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L359) `else`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L387) `else`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L393) `else`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L414) `else`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L425) `else`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L561) `else`

## Parser issue locations
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp#L332) ERROR
