# RanSource/BugTrap/TextView.cpp — part 1

[Back to file index](TextView.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L16) `TextView.h` — relative-exact: [RanSource/BugTrap/TextView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L17) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L18) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)


## Types, fields, declarations, enumerators and macros
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L21-L22) **preproc_def** `#define new DEBUG_NEW`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L24-L25) **preproc_def** `#define USE_MEM_DC`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L27-L28) **preproc_def** `#define SPI_GETWHEELSCROLLLINES 0x0068`
- [L31–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L31-L32) **preproc_def** `#define SPI_SETWHEELSCROLLLINES 0x0069`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L35) **declaration** `static const TCHAR g_szEllipsis[] = _T("<string>");`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L37) **declaration** `static const DWORD g_dwEllipsisLength = countof(g_szEllipsis) - 1;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L39) **declaration** `static const DWORD g_dwDefaultNumWheels = 3;`


## Conditional compilation and directives
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L20) `#ifdef _DEBUG`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L21) `#define new DEBUG_NEW`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L22) `#endif`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L24) `#define USE_MEM_DC`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L26) `#ifndef SPI_GETWHEELSCROLLLINES`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L27) `#define SPI_GETWHEELSCROLLLINES 0x0068`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L28) `#endif`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L30) `#ifndef SPI_SETWHEELSCROLLLINES`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L31) `#define SPI_SETWHEELSCROLLLINES 0x0069`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L32) `#endif`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L66) `#ifdef USE_MEM_DC`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L82) `#else`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L90) `#endif`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L132) `#ifdef USE_MEM_DC`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L137) `#endif`


## Function list
- [L41–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L41-L48) `void CTextView::InitVars(void)` → [`InitVars`](../../symbols/e8.md#sym-e85898c23538114de12aeb023964b1c62e9a900e)
- [L54–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L54-L141) `void CTextView::DrawTextView(HDC hdc, const RECT* prcPaint)` → [`DrawTextView`](../../symbols/61.md#sym-61b9530c634b401d05702ba886332f599c02ad2e)
- [L146–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L146-L194) `void CTextView::ResizeTextView(BOOL bIgnoreScrollPos)` → [`ResizeTextView`](../../symbols/17.md#sym-1737e84695f80ff629d16a3a81ba263db4753473)
- [L199–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L199-L207) `void CTextView::GetTextMetrics(PTEXTMETRIC pTextMetric)` → [`GetTextMetrics`](../../symbols/1b.md#sym-1b63a7610b52bf579f71586534534eaa3ad177c8)
- [L213–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L213-L286) `void CTextView::ScrollTextView(int nScrollBarType, int nScrollCode)` → [`ScrollTextView`](../../symbols/6e.md#sym-6e02a4a7fbfe31a7d01d4f1189a126490a8e8f4e)
- [L294–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L294-L404) `LRESULT CALLBACK CTextView::TextViewWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`TextViewWndProc`](../../symbols/99.md#sym-99eced02915a01f1b9c9aed56195872a1d0a3521)
- [L409–425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L409-L425) `void CTextView::Attach(HWND hwnd)` → [`Attach`](../../symbols/1a.md#sym-1afff0157ce3602cca97d4aee826ff3bb0a1d284)
- [L427–445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L427-L445) `void CTextView::Detach(void)` → [`Detach`](../../symbols/3a.md#sym-3a095fef14a405d511c23851e4cbef7c3d327c1e)
- [L452–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L452-L465) `void CTextView::SetFile(HANDLE hFile, TEXT_ENCODING eEncoding, DWORD dwSignatureSize)` → [`SetFile`](../../symbols/93.md#sym-939bd30a6d18937d6335da62b4068c69cf450445)
- [L467–479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L467-L479) `void CTextView::ResetFile(void)` → [`ResetFile`](../../symbols/ea.md#sym-ea9b5d8cb0b7182acb671110ae209372b1605e8c)
- [L481–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L481-L603) `void CTextView::CountLines(void)` → [`CountLines`](../../symbols/c6.md#sym-c690c4d03ef6d8055d1c15b7f7dd12fe4610c840)
- [L605–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L605-L684) `void CTextView::LoadCache(void)` → [`LoadCache`](../../symbols/4c.md#sym-4c99d9ce90befce22f453d69e8fe3b19c7552e22)
- [L689–867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L689-L867) `BOOL CTextView::CacheLine(DWORD dwCachedLineNum, HDC hdc, const TEXTMETRIC& tmetr)` → [`CacheLine`](../../symbols/1a.md#sym-1a1512a856e62690a84315cddc5e14acc1f63da8)


### CTextView::InitVars — [L41–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L41-L48)

`void CTextView::InitVars(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L43) **assignment_expression** `m_hwnd = NULL`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L44) **assignment_expression** `m_pfnOldTextViewWndProc = NULL`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L45) **assignment_expression** `m_lOldStyle = 0`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L46) **assignment_expression** `m_nWheelLines = g_dwDefaultNumWheels`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L47) **call_expression** `ResetFile()`


### CTextView::DrawTextView — [L54–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L54-L141)

`void CTextView::DrawTextView(HDC hdc, const RECT* prcPaint)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L56) **binary_expression** `g_pResManager != NULL`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L56) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L57) **binary_expression** `prcPaint == NULL`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L57) **if_statement** `if (prcPaint == NULL)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L60) **call_expression** `GetClientRect(m_hwnd, &rcClient)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L61) **assignment_expression** `prcPaint = &rcClient`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L63) **call_expression** `IsRectEmpty(prcPaint)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L63) **if_statement** `if (IsRectEmpty(prcPaint))`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L64) **return_statement** `return;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L67) **binary_expression** `prcPaint->right - prcPaint->left`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L67) **init_declarator** `nClientWidth = prcPaint->right - prcPaint->left`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L68) **binary_expression** `prcPaint->bottom - prcPaint->top`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L68) **init_declarator** `nClientHeight = prcPaint->bottom - prcPaint->top`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L70) **assignment_expression** `hbmpMem = CreateCompatibleBitmap(hdc, nClientWidth, nClientHeight)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L70) **call_expression** `CreateCompatibleBitmap(hdc, nClientWidth, nClientHeight)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L71) **binary_expression** `hbmpMem == NULL`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L71) **if_statement** `if (hbmpMem == NULL)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L72) **return_statement** `return;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L74) **assignment_expression** `hdcMem = CreateCompatibleDC(hdc)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L74) **call_expression** `CreateCompatibleDC(hdc)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L75) **binary_expression** `hdcMem == NULL`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L75) **if_statement** `if (hdcMem == NULL)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L77) **call_expression** `DeleteBitmap(hbmpMem)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L78) **return_statement** `return;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L80) **call_expression** `SetViewportOrgEx(hdcMem, -prcPaint->left, -prcPaint->top, NULL)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L80) **unary_expression** `-prcPaint->left`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L80) **unary_expression** `-prcPaint->top`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L81) **call_expression** `SelectBitmap(hdcMem, hbmpMem)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L81) **init_declarator** `hbmpSafe = SelectBitmap(hdcMem, hbmpMem)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L86) **call_expression** `CreateRectRgnIndirect(prcPaint)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L86) **init_declarator** `hrgn = CreateRectRgnIndirect(prcPaint)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L87) **call_expression** `SelectClipRgn(hdc, hrgn)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L88) **call_expression** `DeleteRgn(hrgn)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L89) **init_declarator** `hdcMem = hdc`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L92) **call_expression** `FillRect(hdcMem, prcPaint, g_pResManager->m_hbrWindowBrush)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L94) **call_expression** `GetSysColor(COLOR_WINDOWTEXT)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L94) **call_expression** `SetTextColor(hdcMem, GetSysColor(COLOR_WINDOWTEXT))`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L94) **init_declarator** `rgbOldTextColor = SetTextColor(hdcMem, GetSysColor(COLOR_WINDOWTEXT))`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L95) **call_expression** `GetSysColor(COLOR_WINDOW)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L95) **call_expression** `SetBkColor(hdcMem, GetSysColor(COLOR_WINDOW))`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L95) **init_declarator** `rgbOldBackground = SetBkColor(hdcMem, GetSysColor(COLOR_WINDOW))`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L96) **call_expression** `SelectFont(hdcMem, g_pResManager->m_hFixedFont)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L96) **conditional_expression** `g_pResManager->m_hFixedFont ? SelectFont(hdcMem, g_pResManager->m_hFixedFont) : NULL`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L96) **init_declarator** `hOldFont = g_pResManager->m_hFixedFont ? SelectFont(hdcMem, g_pResManager->m_hFixedFont) : NULL`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L98) **call_expression** `::GetTextMetrics(hdcMem, &tmetr)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L100) **call_expression** `m_arrLines.GetCount()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L100) **cast_expression** `(DWORD)m_arrLines.GetCount()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L100) **init_declarator** `dwNumLines = (DWORD)m_arrLines.GetCount()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L101) **call_expression** `GetScrollPos(m_hwnd, SB_VERT)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L101) **init_declarator** `dwTopLineNum = GetScrollPos(m_hwnd, SB_VERT)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L102) **binary_expression** `dwTopLineNum + prcPaint->top / tmetr.tmHeight`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L102) **binary_expression** `prcPaint->top / tmetr.tmHeight`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L102) **init_declarator** `dwTopVisLineNum = dwTopLineNum + prcPaint->top / tmetr.tmHeight`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L103) **init_declarator** `bSizeChanged = FALSE`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L105) **binary_expression** `dwTopVisLineNum < dwNumLines`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L105) **if_statement** `if (dwTopVisLineNum < dwNumLines)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L107) **binary_expression** `tmetr.tmAveCharWidth - GetScrollPos(m_hwnd, SB_HORZ)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L107) **call_expression** `GetScrollPos(m_hwnd, SB_HORZ)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L107) **init_declarator** `nHorPos = tmetr.tmAveCharWidth - GetScrollPos(m_hwnd, SB_HORZ)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L108) **binary_expression** `prcPaint->top % tmetr.tmHeight`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L108) **binary_expression** `prcPaint->top - prcPaint->top % tmetr.tmHeight`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L108) **init_declarator** `nVertPos = prcPaint->top - prcPaint->top % tmetr.tmHeight`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L109) **binary_expression** `prcPaint->bottom / tmetr.tmHeight`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L109) **init_declarator** `dwNumVisLines = prcPaint->bottom / tmetr.tmHeight`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L110) **binary_expression** `prcPaint->bottom % tmetr.tmHeight`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L110) **if_statement** `if (prcPaint->bottom % tmetr.tmHeight)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L111) **update_expression** `++dwNumVisLines`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L112) **binary_expression** `dwTopLineNum + dwNumVisLines`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L112) **binary_expression** `dwTopLineNum + dwNumVisLines - 1`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L112) **init_declarator** `dwBottomVisLineNum = dwTopLineNum + dwNumVisLines - 1`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L113) **binary_expression** `dwBottomVisLineNum >= dwNumLines`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L113) **if_statement** `if (dwBottomVisLineNum >= dwNumLines)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L114) **assignment_expression** `dwBottomVisLineNum = dwNumLines - 1`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L114) **binary_expression** `dwNumLines - 1`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L116) **binary_expression** `dwLineNum <= dwBottomVisLineNum`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L116) **for_statement** `for (DWORD dwLineNum = dwTopVisLineNum; dwLineNum <= dwBottomVisLineNum; ++dwLineNum)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L116) **init_declarator** `dwLineNum = dwTopVisLineNum`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L116) **update_expression** `++dwLineNum`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L118) **assignment_expression** `bSizeChanged \|= CacheLine(dwLineNum, hdc, tmetr)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L118) **call_expression** `CacheLine(dwLineNum, hdc, tmetr)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L119) **cast_expression** `(size_t)dwLineNum`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L119) **init_declarator** `& rLineInfo = m_arrLines[(size_t)dwLineNum]`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L120) **binary_expression** `m_pTextCache + rLineInfo.m_dwTextStart`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L120) **call_expression** `LOWORD(TabbedTextOut(hdcMem, nHorPos, nVertPos, m_pTextCache + rLineInfo.m_dwTextStart, rLineInfo.m_dwLength, 0, NULL, -nHorPos))`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L120) **call_expression** `TabbedTextOut(hdcMem, nHorPos, nVertPos, m_pTextCache + rLineInfo.m_dwTextStart, rLineInfo.m_dwLength, 0, NULL, -nHorPos)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L120) **init_declarator** `nTextWidth = LOWORD(TabbedTextOut(hdcMem, nHorPos, nVertPos, m_pTextCache + rLineInfo.m_dwTextStart, rLineInfo.m_dwLength, 0, NULL, -nHorPos))`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L120) **unary_expression** `-nHorPos`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L121) **if_statement** `if (rLineInfo.m_bTruncated)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L122) **binary_expression** `nHorPos + nTextWidth`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L122) **call_expression** `TextOut(hdcMem, nHorPos + nTextWidth, nVertPos, g_szEllipsis, g_dwEllipsisLength)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L123) **assignment_expression** `nVertPos += tmetr.tmHeight`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L127) **call_expression** `SetTextColor(hdcMem, rgbOldTextColor)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L128) **call_expression** `SetBkColor(hdcMem, rgbOldBackground)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L129) **if_statement** `if (hOldFont)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L130) **call_expression** `SelectFont(hdcMem, hOldFont)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L133) **call_expression** `BitBlt(hdc, prcPaint->left, prcPaint->top, nClientWidth, nClientHeight, hdcMem, prcPaint->left, prcPaint->top, SRCCOPY)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L134) **call_expression** `SelectBitmap(hdcMem, hbmpSafe)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L135) **call_expression** `DeleteDC(hdcMem)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L136) **call_expression** `DeleteBitmap(hbmpMem)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L139) **if_statement** `if (bSizeChanged)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L140) **binary_expression** `RDW_FRAME \| RDW_INVALIDATE`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L140) **call_expression** `RedrawWindow(m_hwnd, NULL, NULL, RDW_FRAME \| RDW_INVALIDATE)`


### CTextView::ResizeTextView — [L146–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L146-L194)

`void CTextView::ResizeTextView(BOOL bIgnoreScrollPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L149) **call_expression** `GetTextMetrics(&tmetr)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L153) **call_expression** `GetClientRect(m_hwnd, &rcClient)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L154) **call_expression** `ZeroMemory(&sinfo, sizeof(sinfo))`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L154) **sizeof_expression** `sizeof(sinfo)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L155) **assignment_expression** `sinfo.cbSize = sizeof(sinfo)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L155) **sizeof_expression** `sizeof(sinfo)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L156) **assignment_expression** `sinfo.fMask = SIF_POS \| SIF_RANGE`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L156) **binary_expression** `SIF_POS \| SIF_RANGE`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L157) **call_expression** `GetScrollInfo(m_hwnd, SB_HORZ, &sinfo)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L158) **conditional_expression** `! bIgnoreScrollPos ? sinfo.nPos : 0`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L158) **init_declarator** `nOldHorPos = ! bIgnoreScrollPos ? sinfo.nPos : 0`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L158) **unary_expression** `! bIgnoreScrollPos`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L160) **assignment_expression** `sinfo.fMask = SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L160) **binary_expression** `SIF_POS \| SIF_PAGE`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L160) **binary_expression** `SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L161) **assignment_expression** `sinfo.nMin = 0`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L162) **binary_expression** `m_nMaxLineWidth - 1`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L162) **binary_expression** `sinfo.nMax < m_nMaxLineWidth - 1`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L162) **if_statement** `if (sinfo.nMax < m_nMaxLineWidth - 1)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L163) **assignment_expression** `sinfo.nMax = m_nMaxLineWidth - 1`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L163) **binary_expression** `m_nMaxLineWidth - 1`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L164) **assignment_expression** `sinfo.nPage = rcClient.right`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L165) **call_expression** `ValidateScrollInfo(&sinfo)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L166) **binary_expression** `nOldHorPos - sinfo.nPos`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L166) **init_declarator** `nHorOffset = nOldHorPos - sinfo.nPos`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L167) **call_expression** `SetScrollInfo(m_hwnd, SB_HORZ, &sinfo, TRUE)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L169) **call_expression** `GetClientRect(m_hwnd, &rcClient)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L170) **call_expression** `ZeroMemory(&sinfo, sizeof(sinfo))`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L170) **sizeof_expression** `sizeof(sinfo)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L171) **assignment_expression** `sinfo.cbSize = sizeof(sinfo)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L171) **sizeof_expression** `sizeof(sinfo)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L173) **if_statement** `if (! bIgnoreScrollPos)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L173) **unary_expression** `! bIgnoreScrollPos`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L175) **assignment_expression** `sinfo.fMask = SIF_POS`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L176) **call_expression** `GetScrollInfo(m_hwnd, SB_VERT, &sinfo)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L177) **assignment_expression** `nOldVertPos = sinfo.nPos`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L180) **assignment_expression** `nOldVertPos = sinfo.nPos = 0`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L180) **assignment_expression** `sinfo.nPos = 0`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L181) **call_expression** `m_arrLines.GetCount()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L181) **cast_expression** `(int)m_arrLines.GetCount()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L181) **init_declarator** `nNumLines = (int)m_arrLines.GetCount()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L182) **assignment_expression** `sinfo.fMask = SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L182) **binary_expression** `SIF_POS \| SIF_PAGE`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L182) **binary_expression** `SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L183) **assignment_expression** `sinfo.nMin = 0`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L184) **assignment_expression** `sinfo.nMax = nNumLines > 0 ? nNumLines - 1 : 0`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L184) **binary_expression** `nNumLines - 1`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L184) **binary_expression** `nNumLines > 0`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L184) **conditional_expression** `nNumLines > 0 ? nNumLines - 1 : 0`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L185) **assignment_expression** `sinfo.nPage = rcClient.bottom / tmetr.tmHeight`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L185) **binary_expression** `rcClient.bottom / tmetr.tmHeight`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L186) **call_expression** `ValidateScrollInfo(&sinfo)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L187) **binary_expression** `(nOldVertPos - sinfo.nPos) * tmetr.tmHeight`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L187) **binary_expression** `nOldVertPos - sinfo.nPos`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L187) **init_declarator** `nVertOffset = (nOldVertPos - sinfo.nPos) * tmetr.tmHeight`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L188) **call_expression** `SetScrollInfo(m_hwnd, SB_VERT, &sinfo, TRUE)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L190) **call_expression** `GetClientRect(m_hwnd, &rcClient)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L192) **call_expression** `ScrollWindowEx(m_hwnd, nHorOffset, nVertOffset, &rcClient, &rcClient, NULL, NULL, SW_INVALIDATE)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L193) **call_expression** `UpdateWindow(m_hwnd)`


### CTextView::GetTextMetrics — [L199–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L199-L207)

`void CTextView::GetTextMetrics(PTEXTMETRIC pTextMetric)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L201) **call_expression** `GetDC(m_hwnd)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L201) **init_declarator** `hdc = GetDC(m_hwnd)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L202) **call_expression** `SelectFont(hdc, g_pResManager->m_hFixedFont)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L202) **conditional_expression** `g_pResManager->m_hFixedFont ? SelectFont(hdc, g_pResManager->m_hFixedFont) : NULL`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L202) **init_declarator** `hOldFont = g_pResManager->m_hFixedFont ? SelectFont(hdc, g_pResManager->m_hFixedFont) : NULL`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L203) **call_expression** `::GetTextMetrics(hdc, pTextMetric)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L204) **if_statement** `if (hOldFont)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L205) **call_expression** `SelectFont(hdc, hOldFont)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L206) **call_expression** `ReleaseDC(m_hwnd, hdc)`


### CTextView::ScrollTextView — [L213–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L213-L286)

`void CTextView::ScrollTextView(int nScrollBarType, int nScrollCode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L215) **binary_expression** `nScrollBarType == SB_HORZ`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L215) **binary_expression** `nScrollBarType == SB_HORZ \|\| nScrollBarType == SB_VERT`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L215) **binary_expression** `nScrollBarType == SB_VERT`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L215) **call_expression** `_ASSERTE(nScrollBarType == SB_HORZ \|\| nScrollBarType == SB_VERT)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L218) **call_expression** `ZeroMemory(&sinfo, sizeof(sinfo))`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L218) **sizeof_expression** `sizeof(sinfo)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L219) **assignment_expression** `sinfo.cbSize = sizeof(sinfo)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L219) **sizeof_expression** `sizeof(sinfo)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L220) **assignment_expression** `sinfo.fMask = SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L220) **binary_expression** `SIF_POS \| SIF_PAGE`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L220) **binary_expression** `SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L221) **binary_expression** `nScrollCode == SB_THUMBTRACK`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L221) **if_statement** `if (nScrollCode == SB_THUMBTRACK)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L222) **assignment_expression** `sinfo.fMask \|= SIF_TRACKPOS`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L223) **call_expression** `GetScrollInfo(m_hwnd, nScrollBarType, &sinfo)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L224) **init_declarator** `nOldPos = sinfo.nPos`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L227) **call_expression** `GetTextMetrics(&tmetr)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L228) **binary_expression** `nScrollBarType == SB_HORZ`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L228) **conditional_expression** `nScrollBarType == SB_HORZ ? tmetr.tmAveCharWidth : 1`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L228) **init_declarator** `nLineOffset = nScrollBarType == SB_HORZ ? tmetr.tmAveCharWidth : 1`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L230) **switch_statement** `switch (nScrollCode)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L232) **case_statement** `case SB_LINEUP`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L234) **assignment_expression** `sinfo.nPos -= nLineOffset`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L235) **break_statement** `break;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L236) **case_statement** `case SB_LINEDOWN`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L238) **assignment_expression** `sinfo.nPos += nLineOffset`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L239) **break_statement** `break;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L240) **case_statement** `case SB_PAGEUP`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L242) **assignment_expression** `sinfo.nPos -= sinfo.nPage`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L243) **break_statement** `break;`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L244) **case_statement** `case SB_PAGEDOWN`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L246) **assignment_expression** `sinfo.nPos += sinfo.nPage`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L247) **break_statement** `break;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L248) **case_statement** `case SB_THUMBTRACK`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L249) **assignment_expression** `sinfo.nPos = sinfo.nTrackPos`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L250) **break_statement** `break;`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L251) **case_statement** `case SB_TOP`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L253) **assignment_expression** `sinfo.nPos = 0`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L254) **break_statement** `break;`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L255) **case_statement** `case SB_BOTTOM`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L257) **assignment_expression** `sinfo.nPos = sinfo.nMax`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L258) **break_statement** `break;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L259) **case_statement** `default`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L260) **return_statement** `return;`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L262) **call_expression** `ValidateScrollInfo(&sinfo)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L263) **assignment_expression** `sinfo.fMask = SIF_POS`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L264) **call_expression** `SetScrollInfo(m_hwnd, nScrollBarType, &sinfo, TRUE)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L266) **binary_expression** `sinfo.nPos != nOldPos`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L266) **if_statement** `if (sinfo.nPos != nOldPos)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L269) **binary_expression** `nScrollBarType == SB_HORZ`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L269) **if_statement** `if (nScrollBarType == SB_HORZ)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L271) **assignment_expression** `nHorOffset = nOldPos - sinfo.nPos`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L271) **binary_expression** `nOldPos - sinfo.nPos`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L272) **assignment_expression** `nVertOffset = 0`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L276) **assignment_expression** `nHorOffset = 0`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L277) **assignment_expression** `nVertOffset = (nOldPos - sinfo.nPos) * tmetr.tmHeight`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L277) **binary_expression** `(nOldPos - sinfo.nPos) * tmetr.tmHeight`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L277) **binary_expression** `nOldPos - sinfo.nPos`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L281) **call_expression** `GetClientRect(m_hwnd, &rcClient)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L283) **call_expression** `ScrollWindowEx(m_hwnd, nHorOffset, nVertOffset, &rcClient, &rcClient, NULL, NULL, SW_INVALIDATE)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L284) **call_expression** `UpdateWindow(m_hwnd)`


### CTextView::TextViewWndProc — [L294–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L294-L404)

`LRESULT CALLBACK CTextView::TextViewWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L301) **call_expression** `GetWindowLongPtr(hwnd, GWLP_USERDATA)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L301) **cast_expression** `(CTextView*)GetWindowLongPtr(hwnd, GWLP_USERDATA)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L301) **init_declarator** `* _this = (CTextView*)GetWindowLongPtr(hwnd, GWLP_USERDATA)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L302) **binary_expression** `_this != NULL`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L302) **call_expression** `_ASSERTE(_this != NULL)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L303) **switch_statement** `switch(uMsg)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L305) **case_statement** `case WM_LBUTTONDOWN`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L306) **call_expression** `SetFocus(hwnd)`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L307) **return_statement** `return 0;`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L308) **case_statement** `case WM_ERASEBKGND`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L309) **return_statement** `return TRUE;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L310) **case_statement** `case WM_PAINT`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L311) **assignment_expression** `hdc = (HDC)wParam`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L311) **cast_expression** `(HDC)wParam`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L312) **if_statement** `if (! hdc)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L312) **unary_expression** `! hdc`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L314) **assignment_expression** `hdc = BeginPaint(hwnd, &ps)`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L314) **call_expression** `BeginPaint(hwnd, &ps)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L315) **if_statement** `if (hdc)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L317) **call_expression** `_this->DrawTextView(hdc, &ps.rcPaint)`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L318) **call_expression** `EndPaint(hwnd, &ps)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L322) **call_expression** `_this->DrawTextView(hdc, NULL)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L323) **return_statement** `return 0;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L324) **case_statement** `case WM_PRINTCLIENT`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L325) **assignment_expression** `hdc = (HDC)wParam`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L325) **cast_expression** `(HDC)wParam`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L326) **call_expression** `_this->DrawTextView(hdc, NULL)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L327) **return_statement** `return 0;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L328) **case_statement** `case WM_SIZE`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L329) **call_expression** `_this->ResizeTextView(FALSE)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L330) **return_statement** `return 0;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L331) **case_statement** `case WM_KEYDOWN`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L332) **switch_statement** `switch (wParam)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L334) **case_statement** `case VK_LEFT`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L335) **call_expression** `_this->ScrollTextView(SB_HORZ, SB_LINELEFT)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L336) **break_statement** `break;`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L337) **case_statement** `case VK_UP`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L338) **call_expression** `_this->ScrollTextView(SB_VERT, SB_LINEUP)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L339) **break_statement** `break;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L340) **case_statement** `case VK_RIGHT`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L341) **call_expression** `_this->ScrollTextView(SB_HORZ, SB_LINERIGHT)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L342) **break_statement** `break;`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L343) **case_statement** `case VK_DOWN`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L344) **call_expression** `_this->ScrollTextView(SB_VERT, SB_LINEDOWN)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L345) **break_statement** `break;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L346) **case_statement** `case VK_HOME`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L347) **binary_expression** `GetKeyState(VK_CONTROL) < 0`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L347) **call_expression** `GetKeyState(VK_CONTROL)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L347) **if_statement** `if (GetKeyState(VK_CONTROL) < 0)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L348) **call_expression** `_this->ScrollTextView(SB_VERT, SB_TOP)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L350) **call_expression** `_this->ScrollTextView(SB_HORZ, SB_LEFT)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L351) **break_statement** `break;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L352) **case_statement** `case VK_END`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L353) **binary_expression** `GetKeyState(VK_CONTROL) < 0`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L353) **call_expression** `GetKeyState(VK_CONTROL)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L353) **if_statement** `if (GetKeyState(VK_CONTROL) < 0)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L354) **call_expression** `_this->ScrollTextView(SB_VERT, SB_BOTTOM)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L356) **call_expression** `_this->ScrollTextView(SB_HORZ, SB_RIGHT)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L357) **break_statement** `break;`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L358) **case_statement** `case VK_PRIOR`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L359) **call_expression** `_this->ScrollTextView(SB_VERT, SB_PAGEUP)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L360) **break_statement** `break;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L361) **case_statement** `case VK_NEXT`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L362) **call_expression** `_this->ScrollTextView(SB_VERT, SB_PAGEDOWN)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L363) **break_statement** `break;`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L365) **return_statement** `return 0;`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L366) **case_statement** `case WM_HSCROLL`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L367) **call_expression** `LOWORD(wParam)`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L367) **call_expression** `_this->ScrollTextView(SB_HORZ, LOWORD(wParam))`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L368) **return_statement** `return 0;`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L369) **case_statement** `case WM_VSCROLL`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L370) **call_expression** `LOWORD(wParam)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L370) **call_expression** `_this->ScrollTextView(SB_VERT, LOWORD(wParam))`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L371) **return_statement** `return 0;`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L372) **case_statement** `case WM_MOUSEWHEEL`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L373) **assignment_expression** `zDelta = (int)(short)HIWORD(wParam)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L373) **call_expression** `HIWORD(wParam)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L373) **cast_expression** `(int)(short)HIWORD(wParam)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L373) **cast_expression** `(short)HIWORD(wParam)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L374) **binary_expression** `_this->m_nWheelLines == WHEEL_PAGESCROLL`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L374) **if_statement** `if (_this->m_nWheelLines == WHEEL_PAGESCROLL)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L375) **assignment_expression** `nScrollCode = zDelta > 0 ? SB_PAGEUP : SB_PAGEDOWN`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L375) **binary_expression** `zDelta > 0`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L375) **conditional_expression** `zDelta > 0 ? SB_PAGEUP : SB_PAGEDOWN`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L377) **assignment_expression** `nScrollCode = zDelta > 0 ? SB_LINEUP : SB_LINEDOWN`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L377) **binary_expression** `zDelta > 0`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L377) **conditional_expression** `zDelta > 0 ? SB_LINEUP : SB_LINEDOWN`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L378) **assignment_expression** `zTotal = abs(zDelta) / WHEEL_DELTA`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L378) **binary_expression** `abs(zDelta) / WHEEL_DELTA`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L378) **call_expression** `abs(zDelta)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L379) **binary_expression** `_this->m_nWheelLines != WHEEL_PAGESCROLL`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L379) **if_statement** `if (_this->m_nWheelLines != WHEEL_PAGESCROLL)`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L380) **assignment_expression** `zTotal *= _this->m_nWheelLines`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L381) **assignment_expression** `lWindowStyle = GetWindowLong(hwnd, GWL_STYLE)`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L381) **call_expression** `GetWindowLong(hwnd, GWL_STYLE)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L383) **binary_expression** `lWindowStyle & WS_VSCROLL`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L383) **if_statement** `if (lWindowStyle & WS_VSCROLL)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L384) **assignment_expression** `nScrollBarType = SB_VERT`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L385) **binary_expression** `lWindowStyle & WS_HSCROLL`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L385) **if_statement** `if (lWindowStyle & WS_HSCROLL)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L386) **assignment_expression** `nScrollBarType = SB_HORZ`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L388) **return_statement** `return 0;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L389) **binary_expression** `i < zTotal`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L389) **for_statement** `for (int i = 0; i < zTotal; ++i)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L389) **init_declarator** `i = 0`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L389) **update_expression** `++i`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L390) **call_expression** `_this->ScrollTextView(nScrollBarType, nScrollCode)`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L391) **return_statement** `return 0;`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L392) **case_statement** `case WM_SETTINGCHANGE`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L393) **binary_expression** `wParam == SPI_SETWHEELSCROLLLINES`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L393) **if_statement** `if (wParam == SPI_SETWHEELSCROLLLINES)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L395) **call_expression** `SystemParametersInfo(SPI_GETWHEELSCROLLLINES, 0, &_this->m_nWheelLines, 0)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L395) **if_statement** `if (! SystemParametersInfo(SPI_GETWHEELSCROLLLINES, 0, &_this->m_nWheelLines, 0))`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L395) **unary_expression** `! SystemParametersInfo(SPI_GETWHEELSCROLLLINES, 0, &_this->m_nWheelLines, 0)`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L396) **assignment_expression** `_this->m_nWheelLines = g_dwDefaultNumWheels`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L398) **return_statement** `return 0;`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L399) **case_statement** `case WM_GETDLGCODE`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L400) **return_statement** `return DLGC_WANTARROWS;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L401) **case_statement** `default`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L402) **call_expression** `DefWindowProc(hwnd, uMsg, wParam, lParam)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L402) **return_statement** `return DefWindowProc(hwnd, uMsg, wParam, lParam);`


### CTextView::Attach — [L409–425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L409-L425)

`void CTextView::Attach(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L411) **binary_expression** `hwnd != NULL`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L411) **call_expression** `_ASSERTE(hwnd != NULL)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L412) **binary_expression** `m_hwnd == NULL`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L412) **call_expression** `_ASSERTE(m_hwnd == NULL)`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L413) **binary_expression** `g_pResManager != NULL`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L413) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L415) **call_expression** `SystemParametersInfo(SPI_GETWHEELSCROLLLINES, 0, &m_nWheelLines, 0)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L415) **if_statement** `if (! SystemParametersInfo(SPI_GETWHEELSCROLLLINES, 0, &m_nWheelLines, 0))`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L415) **unary_expression** `! SystemParametersInfo(SPI_GETWHEELSCROLLLINES, 0, &m_nWheelLines, 0)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L416) **assignment_expression** `m_nWheelLines = g_dwDefaultNumWheels`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L418) **assignment_expression** `m_hwnd = hwnd`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L419) **assignment_expression** `m_pfnOldTextViewWndProc = SubclassWindow(hwnd, TextViewWndProc)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L419) **call_expression** `SubclassWindow(hwnd, TextViewWndProc)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L420) **call_expression** `SetWindowLongPtr(hwnd, GWLP_USERDATA, (LONG_PTR)this)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L420) **cast_expression** `(LONG_PTR)this`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L422) **assignment_expression** `m_lOldStyle = GetWindowLong(hwnd, GWL_STYLE)`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L422) **call_expression** `GetWindowLong(hwnd, GWL_STYLE)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L423) **call_expression** `ResizeTextView(TRUE)`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L424) **call_expression** `InvalidateRect(m_hwnd, NULL, FALSE)`


### CTextView::Detach — [L427–445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L427-L445)

`void CTextView::Detach(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L429) **if_statement** `if (m_pfnOldTextViewWndProc)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L431) **call_expression** `SubclassWindow(m_hwnd, m_pfnOldTextViewWndProc)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L432) **call_expression** `SetWindowLongPtr(m_hwnd, GWLP_USERDATA, NULL)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L435) **call_expression** `ZeroMemory(&sinfo, sizeof(sinfo))`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L435) **sizeof_expression** `sizeof(sinfo)`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L436) **assignment_expression** `sinfo.cbSize = sizeof(sinfo)`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L436) **sizeof_expression** `sizeof(sinfo)`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L437) **assignment_expression** `sinfo.fMask = SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L437) **binary_expression** `SIF_POS \| SIF_PAGE`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L437) **binary_expression** `SIF_POS \| SIF_PAGE \| SIF_RANGE`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L438) **call_expression** `SetScrollInfo(m_hwnd, SB_HORZ, &sinfo, FALSE)`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L439) **call_expression** `SetScrollInfo(m_hwnd, SB_VERT, &sinfo, FALSE)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L440) **call_expression** `SetWindowLong(m_hwnd, GWL_STYLE, m_lOldStyle)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L442) **call_expression** `InvalidateRect(m_hwnd, NULL, TRUE)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L443) **call_expression** `InitVars()`


### CTextView::SetFile — [L452–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L452-L465)

`void CTextView::SetFile(HANDLE hFile, TEXT_ENCODING eEncoding, DWORD dwSignatureSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L454) **binary_expression** `hFile != INVALID_HANDLE_VALUE`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L454) **call_expression** `_ASSERTE(hFile != INVALID_HANDLE_VALUE)`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L455) **binary_expression** `m_hFile == INVALID_HANDLE_VALUE`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L455) **call_expression** `_ASSERTE(m_hFile == INVALID_HANDLE_VALUE)`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L456) **binary_expression** `m_hwnd != NULL`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L456) **call_expression** `_ASSERTE(m_hwnd != NULL)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L457) **assignment_expression** `m_hFile = hFile`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L458) **assignment_expression** `m_pDecoder = CBaseDecoder::GetDecoder(eEncoding)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L458) **call_expression** `CBaseDecoder::GetDecoder(eEncoding)`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L459) **binary_expression** `m_pDecoder != NULL`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L459) **call_expression** `_ASSERTE(m_pDecoder != NULL)`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L460) **call_expression** `SetFilePointer(hFile, dwSignatureSize, NULL, FILE_BEGIN)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L461) **call_expression** `CountLines()`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L462) **call_expression** `LoadCache()`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L463) **call_expression** `ResizeTextView(TRUE)`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L464) **call_expression** `InvalidateRect(m_hwnd, NULL, FALSE)`


### CTextView::ResetFile — [L467–479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L467-L479)

`void CTextView::ResetFile(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L469) **assignment_expression** `m_hFile = INVALID_HANDLE_VALUE`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L470) **assignment_expression** `m_pDecoder = NULL`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L471) **call_expression** `m_arrLines.DeleteAll(true)`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L472) **assignment_expression** `m_dwFirstCachedLine = m_dwNumCachedLines = 0`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L472) **assignment_expression** `m_dwNumCachedLines = 0`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L473) **delete_expression** `delete[] m_pTextCache`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L474) **assignment_expression** `m_pTextCache = NULL`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L475) **assignment_expression** `m_dwLineBufferSize = 0`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L476) **assignment_expression** `m_nMaxLineWidth = 0`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L477) **delete_expression** `delete[] m_pLineBuffer`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L478) **assignment_expression** `m_pLineBuffer = NULL`


### CTextView::CountLines — [L481–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L481-L603)

`void CTextView::CountLines(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L483) **binary_expression** `m_hFile != INVALID_HANDLE_VALUE`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L483) **call_expression** `_ASSERTE(m_hFile != INVALID_HANDLE_VALUE)`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L484) **call_expression** `m_arrLines.DeleteAll(false)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L486) **call_expression** `GetFileSize(m_hFile, NULL)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L486) **init_declarator** `dwFileSize = GetFileSize(m_hFile, NULL)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L487) **call_expression** `SetFilePointer(m_hFile, 0, NULL, FILE_CURRENT)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L487) **init_declarator** `dwFilePos = SetFilePointer(m_hFile, 0, NULL, FILE_CURRENT)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L488) **assignment_expression** `dwFileSize -= dwFilePos`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L489) **call_expression** `min(dwFileSize, g_dwMaxBufferSize)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L489) **init_declarator** `dwBufferSize = min(dwFileSize, g_dwMaxBufferSize)`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L490) **init_declarator** `pFileBuffer = new BYTE[dwBufferSize]`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L490) **new_expression** `new BYTE[dwBufferSize]`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L491) **binary_expression** `pFileBuffer == NULL`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L491) **if_statement** `if (pFileBuffer == NULL)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L492) **return_statement** `return;`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L494) **binary_expression** `dwFileSize / APROX_NUMBER_OF_SYMBOLS`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L494) **call_expression** `m_arrLines.EnsureSize(dwFileSize / APROX_NUMBER_OF_SYMBOLS, false)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L495) **init_declarator** `dwBufferPos = 0`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L495) **init_declarator** `dwLineEndPos = dwFilePos`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L495) **init_declarator** `dwLineStartPos = dwFilePos`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L495) **init_declarator** `dwNumChars = 0`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L495) **init_declarator** `dwNumSymbols = 0`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L496) **call_expression** `_T("<string>")`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L496) **init_declarator** `chPrevLineEnd = _T("<string>")`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L497) **assignment_expression** `m_dwLineBufferSize = 0`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L499) **for_statement** `for (;;)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L501) **binary_expression** `dwBufferSize - dwBufferPos`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L501) **init_declarator** `dwFreeSize = dwBufferSize - dwBufferPos`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L501) **init_declarator** `dwNumRead = 0`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L502) **binary_expression** `pFileBuffer + dwBufferPos`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L502) **call_expression** `ReadFile(m_hFile, pFileBuffer + dwBufferPos, dwFreeSize, &dwNumRead, NULL)`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L502) **if_statement** `if (! ReadFile(m_hFile, pFileBuffer + dwBufferPos, dwFreeSize, &dwNumRead, NULL))`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L502) **unary_expression** `! ReadFile(m_hFile, pFileBuffer + dwBufferPos, dwFreeSize, &dwNumRead, NULL)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L503) **break_statement** `break;`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L504) **binary_expression** `dwNumRead < dwFreeSize`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L504) **init_declarator** `bEndOfFile = dwNumRead < dwFreeSize`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L505) **assignment_expression** `dwNumRead += dwBufferPos`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L506) **assignment_expression** `dwBufferPos = 0`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L507) **binary_expression** `dwNumRead == 0`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L507) **if_statement** `if (dwNumRead == 0)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L508) **break_statement** `break;`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L509) **for_statement** `for (;;)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L511) **binary_expression** `dwNumRead - dwBufferPos`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L511) **init_declarator** `dwBytesLeft = dwNumRead - dwBufferPos`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L517) **binary_expression** `dwBytesLeft < 4`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L517) **binary_expression** `dwBytesLeft < 4 && ! bEndOfFile`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L517) **if_statement** `if (dwBytesLeft < 4 && ! bEndOfFile)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L517) **unary_expression** `! bEndOfFile`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L519) **binary_expression** `pFileBuffer + dwBufferPos`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L519) **call_expression** `MoveMemory(pFileBuffer, pFileBuffer + dwBufferPos, dwBytesLeft)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L520) **assignment_expression** `dwBufferPos = dwBytesLeft`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L521) **break_statement** `break;`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L524) **binary_expression** `dwBytesLeft > 0`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L524) **if_statement** `if (dwBytesLeft > 0)`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L528) **assignment_expression** `nNumBytesInChar = m_pDecoder->DecodeChar(pFileBuffer + dwBufferPos, dwBytesLeft, arrChar, nCharSize)`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L528) **binary_expression** `pFileBuffer + dwBufferPos`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L528) **call_expression** `m_pDecoder->DecodeChar(pFileBuffer + dwBufferPos, dwBytesLeft, arrChar, nCharSize)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L529) **binary_expression** `nCharSize == 0`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L529) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L529) **binary_expression** `nCharSize == MAXSIZE_T`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L529) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L531) **update_expression** `++dwBufferPos`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L532) **update_expression** `++dwFilePos`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L533) **update_expression** `++dwLineEndPos`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L534) **continue_statement** `continue;`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L538) **assignment_expression** `dwBufferPos += (DWORD)nNumBytesInChar`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L538) **cast_expression** `(DWORD)nNumBytesInChar`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L539) **assignment_expression** `dwFilePos += (DWORD)nNumBytesInChar`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L539) **cast_expression** `(DWORD)nNumBytesInChar`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L541) **binary_expression** `arrChar[0] == _T("<string>")`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L541) **binary_expression** `arrChar[0] == _T("<string>") \|\| arrChar[0] == _T("<string>")`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L541) **binary_expression** `nCharSize == 1`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L541) **binary_expression** `nCharSize == 1 && (arrChar[0] == _T("<string>") \|\| arrChar[0] == _T("<string>"))`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L541) **call_expression** `_T("<string>")`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L541) **if_statement** `if (nCharSize == 1 && (arrChar[0] == _T("<string>") \|\| arrChar[0] == _T("<string>")))`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L543) **assignment_expression** `bGotoNewLine = bLineEndChar = TRUE`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L543) **assignment_expression** `bLineEndChar = TRUE`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L544) **binary_expression** `chPrevLineEnd != _T("<string>")`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L544) **binary_expression** `chPrevLineEnd != _T("<string>") && chPrevLineEnd != arrChar[0]`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L544) **binary_expression** `chPrevLineEnd != arrChar[0]`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L544) **call_expression** `_T("<string>")`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L544) **if_statement** `if (chPrevLineEnd != _T("<string>") && chPrevLineEnd != arrChar[0])`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L546) **assignment_expression** `chPrevLineEnd = _T("<string>")`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L546) **call_expression** `_T("<string>")`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L547) **assignment_expression** `bSkipLineEnd = TRUE`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L551) **assignment_expression** `chPrevLineEnd = arrChar[0]`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L552) **assignment_expression** `bSkipLineEnd = FALSE`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L557) **update_expression** `++dwNumSymbols`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L558) **assignment_expression** `dwNumChars += (DWORD)nCharSize`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L558) **cast_expression** `(DWORD)nCharSize`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L559) **assignment_expression** `bGotoNewLine = dwNumSymbols == MAX_NUMBER_OF_SYMBOLS`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L559) **binary_expression** `dwNumSymbols == MAX_NUMBER_OF_SYMBOLS`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L560) **assignment_expression** `chPrevLineEnd = _T("<string>")`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L560) **call_expression** `_T("<string>")`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L561) **assignment_expression** `bLineEndChar = FALSE`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L561) **assignment_expression** `bSkipLineEnd = bLineEndChar = FALSE`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L562) **assignment_expression** `dwLineEndPos = dwFilePos`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L567) **assignment_expression** `bGotoNewLine = TRUE`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L568) **assignment_expression** `bSkipLineEnd = FALSE`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L569) **assignment_expression** `bLineEndChar = TRUE`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L571) **if_statement** `if (bGotoNewLine)`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L573) **if_statement** `if (! bSkipLineEnd)`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L573) **unary_expression** `! bSkipLineEnd`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L576) **assignment_expression** `LineInfo.m_dwLineStart = dwLineStartPos`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L577) **assignment_expression** `LineInfo.m_dwLength = dwNumChars`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L578) **assignment_expression** `LineInfo.m_dwSize = dwLineEndPos - dwLineStartPos`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L578) **binary_expression** `dwLineEndPos - dwLineStartPos`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L579) **assignment_expression** `LineInfo.m_bTruncated = ! bLineEndChar`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L579) **unary_expression** `! bLineEndChar`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L580) **call_expression** `m_arrLines.AddItem(LineInfo)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L581) **binary_expression** `m_dwLineBufferSize < LineInfo.m_dwSize`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L581) **if_statement** `if (m_dwLineBufferSize < LineInfo.m_dwSize)`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L582) **assignment_expression** `m_dwLineBufferSize = LineInfo.m_dwSize`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L583) **binary_expression** `dwBytesLeft == 0`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L583) **if_statement** `if (dwBytesLeft == 0)`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L584) **goto_statement** `goto end;`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L586) **assignment_expression** `dwLineEndPos = dwFilePos`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L586) **assignment_expression** `dwLineStartPos = dwLineEndPos = dwFilePos`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L587) **assignment_expression** `dwNumSymbols = 0`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L588) **assignment_expression** `dwNumChars = 0`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L593) **delete_expression** `delete[] pFileBuffer`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L596) **assignment_expression** `m_dwLineBufferSize += 4`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L598) **binary_expression** `m_dwLineBufferSize < LINE_BUFFER_SIZE`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L598) **if_statement** `if (m_dwLineBufferSize < LINE_BUFFER_SIZE)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L599) **assignment_expression** `m_dwLineBufferSize = LINE_BUFFER_SIZE`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L600) **assignment_expression** `m_pLineBuffer = new BYTE[m_dwLineBufferSize]`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L600) **new_expression** `new BYTE[m_dwLineBufferSize]`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L601) **binary_expression** `m_pLineBuffer == NULL`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L601) **if_statement** `if (m_pLineBuffer == NULL)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L602) **call_expression** `ResetFile()`


### CTextView::LoadCache — [L605–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L605-L684)

`void CTextView::LoadCache(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L607) **binary_expression** `m_hFile != INVALID_HANDLE_VALUE`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L607) **call_expression** `_ASSERTE(m_hFile != INVALID_HANDLE_VALUE)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L608) **assignment_expression** `m_dwFirstCachedLine = m_dwNumCachedLines = 0`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L608) **assignment_expression** `m_dwNumCachedLines = 0`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L609) **assignment_expression** `m_nMaxLineWidth = 0`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L610) **call_expression** `m_arrLines.GetCount()`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L610) **cast_expression** `(DWORD)m_arrLines.GetCount()`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L610) **init_declarator** `dwNumLines = (DWORD)m_arrLines.GetCount()`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L611) **binary_expression** `dwNumLines > 0`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L611) **if_statement** `if (dwNumLines > 0)`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L613) **call_expression** `GetDC(m_hwnd)`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L613) **init_declarator** `hdc = GetDC(m_hwnd)`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L614) **call_expression** `SelectFont(hdc, g_pResManager->m_hFixedFont)`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L614) **conditional_expression** `g_pResManager->m_hFixedFont ? SelectFont(hdc, g_pResManager->m_hFixedFont) : NULL`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L614) **init_declarator** `hOldFont = g_pResManager->m_hFixedFont ? SelectFont(hdc, g_pResManager->m_hFixedFont) : NULL`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L616) **call_expression** `::GetTextMetrics(hdc, &tmetr)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L617) **binary_expression** `tmetr.tmAveCharWidth + LOWORD(GetTabbedTextExtent(hdc, g_szEllipsis, g_dwEllipsisLength, 0, NULL))`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L617) **call_expression** `GetTabbedTextExtent(hdc, g_szEllipsis, g_dwEllipsisLength, 0, NULL)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L617) **call_expression** `LOWORD(GetTabbedTextExtent(hdc, g_szEllipsis, g_dwEllipsisLength, 0, NULL))`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L617) **init_declarator** `nExtraWidth = tmetr.tmAveCharWidth + LOWORD(GetTabbedTextExtent(hdc, g_szEllipsis, g_dwEllipsisLength, 0, NULL))`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L619) **binary_expression** `m_pTextCache == NULL`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L619) **if_statement** `if (m_pTextCache == NULL)`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L621) **binary_expression** `MAX_NUMBER_OF_SYMBOLS <= TEXT_CACHE_SIZE`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L621) **call_expression** `_ASSERTE(MAX_NUMBER_OF_SYMBOLS <= TEXT_CACHE_SIZE)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L622) **assignment_expression** `m_pTextCache = new TCHAR[TEXT_CACHE_SIZE]`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L622) **new_expression** `new TCHAR[TEXT_CACHE_SIZE]`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L623) **binary_expression** `m_pTextCache == NULL`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L623) **if_statement** `if (m_pTextCache == NULL)`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L625) **call_expression** `ResetFile()`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L626) **goto_statement** `goto end;`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L629) **cast_expression** `(size_t)0`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L629) **init_declarator** `& rLineInfo = m_arrLines[(size_t)0]`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L630) **call_expression** `SetFilePointer(m_hFile, rLineInfo.m_dwLineStart, NULL, FILE_BEGIN)`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L631) **init_declarator** `dwLineBufferPos = 0`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L631) **init_declarator** `dwTextCachePos = 0`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L632) **for_statement** `for (;;)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L634) **init_declarator** `dwNumRead = 0`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L635) **binary_expression** `m_dwLineBufferSize - dwLineBufferPos`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L635) **binary_expression** `m_pLineBuffer + dwLineBufferPos`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L635) **call_expression** `ReadFile(m_hFile, m_pLineBuffer + dwLineBufferPos, m_dwLineBufferSize - dwLineBufferPos, &dwNumRead, NULL)`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L635) **if_statement** `if (! ReadFile(m_hFile, m_pLineBuffer + dwLineBufferPos, m_dwLineBufferSize - dwLineBufferPos, &dwNumRead, NULL))`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L635) **unary_expression** `! ReadFile(m_hFile, m_pLineBuffer + dwLineBufferPos, m_dwLineBufferSize - dwLineBufferPos, &dwNumRead, NULL)`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L636) **goto_statement** `goto end;`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L637) **assignment_expression** `dwNumRead += dwLineBufferPos`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L638) **assignment_expression** `dwLineBufferPos = 0`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L639) **binary_expression** `dwNumRead == 0`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L639) **if_statement** `if (dwNumRead == 0)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L640) **break_statement** `break;`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L641) **for_statement** `for (;;)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L643) **binary_expression** `dwNumRead - dwLineBufferPos`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L643) **init_declarator** `dwBytesLeft = dwNumRead - dwLineBufferPos`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L644) **binary_expression** `dwBytesLeft == 0`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L644) **if_statement** `if (dwBytesLeft == 0)`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L646) **assignment_expression** `dwLineBufferPos = 0`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L647) **break_statement** `break;`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L649) **cast_expression** `(size_t)m_dwNumCachedLines`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L649) **init_declarator** `& rLineInfo = m_arrLines[(size_t)m_dwNumCachedLines]`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L650) **binary_expression** `dwTextCachePos + rLineInfo.m_dwLength`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L650) **binary_expression** `dwTextCachePos + rLineInfo.m_dwLength > TEXT_CACHE_SIZE`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L650) **if_statement** `if (dwTextCachePos + rLineInfo.m_dwLength > TEXT_CACHE_SIZE)`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L651) **goto_statement** `goto end;`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L653) **binary_expression** `m_dwNumCachedLines + 1`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L653) **binary_expression** `m_dwNumCachedLines + 1 < dwNumLines`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L653) **if_statement** `if (m_dwNumCachedLines + 1 < dwNumLines)`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L655) **binary_expression** `m_dwNumCachedLines + 1`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L655) **cast_expression** `(size_t)(m_dwNumCachedLines + 1)`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L655) **init_declarator** `& rNextLineInfo = m_arrLines[(size_t)(m_dwNumCachedLines + 1)]`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L656) **assignment_expression** `dwLineSize = rNextLineInfo.m_dwLineStart - rLineInfo.m_dwLineStart`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L656) **binary_expression** `rNextLineInfo.m_dwLineStart - rLineInfo.m_dwLineStart`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L659) **assignment_expression** `dwLineSize = rLineInfo.m_dwSize`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L660) **binary_expression** `dwLineSize > dwBytesLeft`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L660) **if_statement** `if (dwLineSize > dwBytesLeft)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L662) **binary_expression** `m_pLineBuffer + dwLineBufferPos`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L662) **call_expression** `MoveMemory(m_pLineBuffer, m_pLineBuffer + dwLineBufferPos, dwBytesLeft)`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L663) **assignment_expression** `dwLineBufferPos = dwBytesLeft`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L664) **break_statement** `break;`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L666) **binary_expression** `m_pLineBuffer + dwLineBufferPos`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L666) **binary_expression** `m_pTextCache + dwTextCachePos`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L666) **call_expression** `m_pDecoder->DecodeString(m_pLineBuffer + dwLineBufferPos, rLineInfo.m_dwSize, m_pTextCache + dwTextCachePos, rLineInfo.m_dwLength)`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L667) **binary_expression** `m_pTextCache + dwTextCachePos`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L667) **call_expression** `GetTabbedTextExtent(hdc, m_pTextCache + dwTextCachePos, rLineInfo.m_dwLength, 0, NULL)`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L667) **call_expression** `LOWORD(GetTabbedTextExtent(hdc, m_pTextCache + dwTextCachePos, rLineInfo.m_dwLength, 0, NULL))`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L667) **init_declarator** `nLineWidth = LOWORD(GetTabbedTextExtent(hdc, m_pTextCache + dwTextCachePos, rLineInfo.m_dwLength, 0, NULL))`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L668) **binary_expression** `m_nMaxLineWidth < nLineWidth`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L668) **if_statement** `if (m_nMaxLineWidth < nLineWidth)`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L669) **assignment_expression** `m_nMaxLineWidth = nLineWidth`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L671) **assignment_expression** `rLineInfo.m_dwTextStart = dwTextCachePos`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L672) **assignment_expression** `dwTextCachePos += rLineInfo.m_dwLength`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L673) **assignment_expression** `dwLineBufferPos += dwLineSize`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L674) **update_expression** `++m_dwNumCachedLines`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L678) **assignment_expression** `m_nMaxLineWidth += nExtraWidth`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L679) **call_expression** `ResizeTextView(TRUE)`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L680) **if_statement** `if (hOldFont)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L681) **call_expression** `SelectFont(hdc, hOldFont)`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L682) **call_expression** `ReleaseDC(m_hwnd, hdc)`


### CTextView::CacheLine — [L689–867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L689-L867)

`BOOL CTextView::CacheLine(DWORD dwCachedLineNum, HDC hdc, const TEXTMETRIC& tmetr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L691) **binary_expression** `dwCachedLineNum < m_dwFirstCachedLine + m_dwNumCachedLines`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L691) **binary_expression** `dwCachedLineNum >= m_dwFirstCachedLine`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L691) **binary_expression** `dwCachedLineNum >= m_dwFirstCachedLine && dwCachedLineNum < m_dwFirstCachedLine + m_dwNumCachedLines`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L691) **binary_expression** `m_dwFirstCachedLine + m_dwNumCachedLines`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L691) **if_statement** `if (dwCachedLineNum >= m_dwFirstCachedLine && dwCachedLineNum < m_dwFirstCachedLine + m_dwNumCachedLines)`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L692) **return_statement** `return FALSE;`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L694) **binary_expression** `tmetr.tmAveCharWidth + LOWORD(GetTabbedTextExtent(hdc, g_szEllipsis, g_dwEllipsisLength, 0, NULL))`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L694) **call_expression** `GetTabbedTextExtent(hdc, g_szEllipsis, g_dwEllipsisLength, 0, NULL)`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L694) **call_expression** `LOWORD(GetTabbedTextExtent(hdc, g_szEllipsis, g_dwEllipsisLength, 0, NULL))`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L694) **init_declarator** `nExtraWidth = tmetr.tmAveCharWidth + LOWORD(GetTabbedTextExtent(hdc, g_szEllipsis, g_dwEllipsisLength, 0, NULL))`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L695) **init_declarator** `nMaxLineWidth = 0`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L697) **call_expression** `m_arrLines.GetCount()`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L697) **cast_expression** `(DWORD)m_arrLines.GetCount()`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L697) **init_declarator** `dwNumLines = (DWORD)m_arrLines.GetCount()`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L698) **binary_expression** `dwCachedLineNum < dwNumLines`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L698) **call_expression** `_ASSERT(dwCachedLineNum < dwNumLines)`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L700) **cast_expression** `(size_t)dwCachedLineNum`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L700) **init_declarator** `& rLineInfo = m_arrLines[(size_t)dwCachedLineNum]`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L701) **init_declarator** `dwFirstCachedLine = dwCachedLineNum`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L702) **init_declarator** `dwLastCachedLine = dwCachedLineNum`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L703) **init_declarator** `dwTotalSize = rLineInfo.m_dwLength`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L704) **init_declarator** `bCanMoveFirstCachedLine = TRUE`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L704) **init_declarator** `bCanMoveLastCachedLine = TRUE`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L705) **do_statement** `do`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L707) **if_statement** `if (bCanMoveFirstCachedLine)`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L709) **init_declarator** `bLineNumberChanged = FALSE`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L710) **binary_expression** `dwFirstCachedLine > 0`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L710) **if_statement** `if (dwFirstCachedLine > 0)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L712) **binary_expression** `dwFirstCachedLine - 1`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L712) **cast_expression** `(size_t)(dwFirstCachedLine - 1)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L712) **init_declarator** `& rLineInfo = m_arrLines[(size_t)(dwFirstCachedLine - 1)]`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L713) **binary_expression** `dwTotalSize + rLineInfo.m_dwLength`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L713) **binary_expression** `dwTotalSize + rLineInfo.m_dwLength <= TEXT_CACHE_SIZE`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L713) **if_statement** `if (dwTotalSize + rLineInfo.m_dwLength <= TEXT_CACHE_SIZE)`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L715) **assignment_expression** `dwTotalSize += rLineInfo.m_dwLength`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L716) **update_expression** `--dwFirstCachedLine`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L717) **assignment_expression** `bLineNumberChanged = TRUE`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L720) **assignment_expression** `bCanMoveFirstCachedLine = bLineNumberChanged`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L722) **if_statement** `if (bCanMoveLastCachedLine)`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L724) **init_declarator** `bLineNumberChanged = FALSE`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L725) **binary_expression** `dwLastCachedLine + 1`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L725) **binary_expression** `dwLastCachedLine + 1 < dwNumLines`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L725) **if_statement** `if (dwLastCachedLine + 1 < dwNumLines)`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L727) **binary_expression** `dwLastCachedLine + 1`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L727) **cast_expression** `(size_t)(dwLastCachedLine + 1)`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L727) **init_declarator** `& rLineInfo = m_arrLines[(size_t)(dwLastCachedLine + 1)]`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L728) **binary_expression** `dwTotalSize + rLineInfo.m_dwLength`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L728) **binary_expression** `dwTotalSize + rLineInfo.m_dwLength <= TEXT_CACHE_SIZE`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L728) **if_statement** `if (dwTotalSize + rLineInfo.m_dwLength <= TEXT_CACHE_SIZE)`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L730) **assignment_expression** `dwTotalSize += rLineInfo.m_dwLength`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L731) **update_expression** `++dwLastCachedLine`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L732) **assignment_expression** `bLineNumberChanged = TRUE`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L735) **assignment_expression** `bCanMoveLastCachedLine = bLineNumberChanged`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L738) **binary_expression** `bCanMoveFirstCachedLine \|\| bCanMoveLastCachedLine`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L740) **binary_expression** `dwLastCachedLine - dwFirstCachedLine`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L740) **binary_expression** `dwLastCachedLine - dwFirstCachedLine + 1`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L740) **init_declarator** `dwNumCachedLines = dwLastCachedLine - dwFirstCachedLine + 1`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L742) **binary_expression** `dwFirstCachedLine < m_dwFirstCachedLine + m_dwNumCachedLines`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L742) **binary_expression** `m_dwFirstCachedLine + m_dwNumCachedLines`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L742) **binary_expression** `m_dwFirstCachedLine <= dwFirstCachedLine`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L742) **binary_expression** `m_dwFirstCachedLine <= dwFirstCachedLine && dwFirstCachedLine < m_dwFirstCachedLine + m_dwNumCachedLines`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L742) **if_statement** `if (m_dwFirstCachedLine <= dwFirstCachedLine && dwFirstCachedLine < m_dwFirstCachedLine + m_dwNumCachedLines)`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L744) **assignment_expression** `dwFirstMappedLine = dwFirstCachedLine`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L745) **assignment_expression** `dwNumMappedLines = m_dwNumCachedLines - (dwFirstCachedLine - m_dwFirstCachedLine)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L745) **binary_expression** `dwFirstCachedLine - m_dwFirstCachedLine`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L745) **binary_expression** `m_dwNumCachedLines - (dwFirstCachedLine - m_dwFirstCachedLine)`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L746) **assignment_expression** `dwLastMappedLine = dwFirstMappedLine + dwNumMappedLines - 1`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L746) **binary_expression** `dwFirstMappedLine + dwNumMappedLines`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L746) **binary_expression** `dwFirstMappedLine + dwNumMappedLines - 1`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L748) **assignment_expression** `dwFirstLoadedLine = dwFirstMappedLine + dwNumMappedLines`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L748) **binary_expression** `dwFirstMappedLine + dwNumMappedLines`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L749) **assignment_expression** `dwNumLoadedLines = dwNumCachedLines - dwNumMappedLines`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L749) **binary_expression** `dwNumCachedLines - dwNumMappedLines`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L750) **assignment_expression** `dwLastLoadedLine = dwFirstLoadedLine + dwNumLoadedLines - 1`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L750) **binary_expression** `dwFirstLoadedLine + dwNumLoadedLines`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L750) **binary_expression** `dwFirstLoadedLine + dwNumLoadedLines - 1`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L752) **cast_expression** `(size_t)dwFirstMappedLine`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L752) **init_declarator** `& rLineInfo1 = m_arrLines[(size_t)dwFirstMappedLine]`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L753) **cast_expression** `(size_t)dwLastMappedLine`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L753) **init_declarator** `& rLineInfo2 = m_arrLines[(size_t)dwLastMappedLine]`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L754) **assignment_expression** `dwFromMemOffset = rLineInfo1.m_dwTextStart`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L755) **assignment_expression** `dwToMemOffset = 0`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L756) **assignment_expression** `dwLoadOffset = dwMemSize = rLineInfo2.m_dwTextStart + rLineInfo2.m_dwLength - rLineInfo1.m_dwTextStart`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L756) **assignment_expression** `dwMemSize = rLineInfo2.m_dwTextStart + rLineInfo2.m_dwLength - rLineInfo1.m_dwTextStart`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L756) **binary_expression** `rLineInfo2.m_dwTextStart + rLineInfo2.m_dwLength`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L756) **binary_expression** `rLineInfo2.m_dwTextStart + rLineInfo2.m_dwLength - rLineInfo1.m_dwTextStart`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L758) **binary_expression** `dwFirstCachedLine + dwNumCachedLines`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L758) **binary_expression** `dwFirstCachedLine <= m_dwFirstCachedLine`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L758) **binary_expression** `dwFirstCachedLine <= m_dwFirstCachedLine && m_dwFirstCachedLine < dwFirstCachedLine + dwNumCachedLines`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L758) **binary_expression** `m_dwFirstCachedLine < dwFirstCachedLine + dwNumCachedLines`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L758) **if_statement** `if (dwFirstCachedLine <= m_dwFirstCachedLine && m_dwFirstCachedLine < dwFirstCachedLine + dwNumCachedLines)`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L760) **assignment_expression** `dwFirstMappedLine = m_dwFirstCachedLine`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L761) **assignment_expression** `dwNumMappedLines = dwNumCachedLines - (m_dwFirstCachedLine - dwFirstCachedLine)`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L761) **binary_expression** `dwNumCachedLines - (m_dwFirstCachedLine - dwFirstCachedLine)`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L761) **binary_expression** `m_dwFirstCachedLine - dwFirstCachedLine`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L762) **assignment_expression** `dwLastMappedLine = dwFirstMappedLine + dwNumMappedLines - 1`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L762) **binary_expression** `dwFirstMappedLine + dwNumMappedLines`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L762) **binary_expression** `dwFirstMappedLine + dwNumMappedLines - 1`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L764) **assignment_expression** `dwFirstLoadedLine = dwFirstCachedLine`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L765) **assignment_expression** `dwNumLoadedLines = dwNumCachedLines - dwNumMappedLines`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L765) **binary_expression** `dwNumCachedLines - dwNumMappedLines`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L766) **assignment_expression** `dwLastLoadedLine = dwFirstLoadedLine + dwNumLoadedLines - 1`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L766) **binary_expression** `dwFirstLoadedLine + dwNumLoadedLines`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L766) **binary_expression** `dwFirstLoadedLine + dwNumLoadedLines - 1`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L768) **cast_expression** `(size_t)dwFirstMappedLine`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L768) **init_declarator** `& rLineInfo1 = m_arrLines[(size_t)dwFirstMappedLine]`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L769) **cast_expression** `(size_t)dwLastMappedLine`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L769) **init_declarator** `& rLineInfo2 = m_arrLines[(size_t)dwLastMappedLine]`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L770) **assignment_expression** `dwFromMemOffset = rLineInfo1.m_dwTextStart`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L771) **assignment_expression** `dwToMemOffset = 0`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L772) **assignment_expression** `dwMemSize = rLineInfo2.m_dwTextStart + rLineInfo2.m_dwLength - rLineInfo1.m_dwTextStart`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L772) **binary_expression** `rLineInfo2.m_dwTextStart + rLineInfo2.m_dwLength`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L772) **binary_expression** `rLineInfo2.m_dwTextStart + rLineInfo2.m_dwLength - rLineInfo1.m_dwTextStart`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L773) **binary_expression** `dwLineNum <= dwLastLoadedLine`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L773) **for_statement** `for (DWORD dwLineNum = dwFirstLoadedLine; dwLineNum <= dwLastLoadedLine; ++dwLineNum)`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L773) **init_declarator** `dwLineNum = dwFirstLoadedLine`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L773) **update_expression** `++dwLineNum`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L775) **cast_expression** `(size_t)dwLineNum`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L775) **init_declarator** `& rLineInfo = m_arrLines[(size_t)dwLineNum]`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L776) **assignment_expression** `dwToMemOffset += rLineInfo.m_dwLength`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L778) **assignment_expression** `dwLoadOffset = 0`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L782) **assignment_expression** `dwFirstMappedLine = dwLastMappedLine = dwNumMappedLines = dwFromMemOffset = dwToMemOffset = dwMemSize = 0`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L782) **assignment_expression** `dwFromMemOffset = dwToMemOffset = dwMemSize = 0`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L782) **assignment_expression** `dwLastMappedLine = dwNumMappedLines = dwFromMemOffset = dwToMemOffset = dwMemSize = 0`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L782) **assignment_expression** `dwMemSize = 0`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L782) **assignment_expression** `dwNumMappedLines = dwFromMemOffset = dwToMemOffset = dwMemSize = 0`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L782) **assignment_expression** `dwToMemOffset = dwMemSize = 0`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L784) **assignment_expression** `dwFirstLoadedLine = dwFirstCachedLine`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L785) **assignment_expression** `dwNumLoadedLines = dwNumCachedLines`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L786) **assignment_expression** `dwLastLoadedLine = dwFirstLoadedLine + dwNumLoadedLines - 1`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L786) **binary_expression** `dwFirstLoadedLine + dwNumLoadedLines`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L786) **binary_expression** `dwFirstLoadedLine + dwNumLoadedLines - 1`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L787) **assignment_expression** `dwLoadOffset = 0`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L790) **binary_expression** `m_pTextCache != NULL`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L790) **call_expression** `_ASSERTE(m_pTextCache != NULL)`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L791) **binary_expression** `dwNumMappedLines > 0`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L791) **if_statement** `if (dwNumMappedLines > 0)`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L793) **binary_expression** `dwMemSize * sizeof(TCHAR)`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L793) **binary_expression** `m_pTextCache + dwFromMemOffset`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L793) **binary_expression** `m_pTextCache + dwToMemOffset`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L793) **call_expression** `MoveMemory(m_pTextCache + dwToMemOffset, m_pTextCache + dwFromMemOffset, dwMemSize * sizeof(TCHAR))`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L793) **sizeof_expression** `sizeof(TCHAR)`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L794) **binary_expression** `dwLineNum <= dwLastMappedLine`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L794) **for_statement** `for (DWORD dwLineNum = dwFirstMappedLine; dwLineNum <= dwLastMappedLine; ++dwLineNum)`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L794) **init_declarator** `dwLineNum = dwFirstMappedLine`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L794) **update_expression** `++dwLineNum`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L796) **cast_expression** `(size_t)dwLineNum`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L796) **init_declarator** `& rLineInfo = m_arrLines[(size_t)dwLineNum]`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L797) **assignment_expression** `rLineInfo.m_dwTextStart = dwToMemOffset`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L798) **assignment_expression** `dwToMemOffset += rLineInfo.m_dwLength`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L802) **binary_expression** `dwNumLoadedLines > 0`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L802) **if_statement** `if (dwNumLoadedLines > 0)`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L804) **init_declarator** `dwLineBufferPos = 0`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L804) **init_declarator** `dwLineNum = dwFirstLoadedLine`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L805) **cast_expression** `(size_t)dwLineNum`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L805) **init_declarator** `& rLineInfo = m_arrLines[(size_t)dwLineNum]`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L806) **call_expression** `SetFilePointer(m_hFile, rLineInfo.m_dwLineStart, NULL, FILE_BEGIN)`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L807) **binary_expression** `dwLineNum <= dwLastLoadedLine`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L807) **while_statement** `while (dwLineNum <= dwLastLoadedLine)`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L809) **init_declarator** `dwNumRead = 0`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L810) **binary_expression** `m_dwLineBufferSize - dwLineBufferPos`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L810) **binary_expression** `m_pLineBuffer + dwLineBufferPos`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L810) **call_expression** `ReadFile(m_hFile, m_pLineBuffer + dwLineBufferPos, m_dwLineBufferSize - dwLineBufferPos, &dwNumRead, NULL)`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L810) **if_statement** `if (! ReadFile(m_hFile, m_pLineBuffer + dwLineBufferPos, m_dwLineBufferSize - dwLineBufferPos, &dwNumRead, NULL))`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L810) **unary_expression** `! ReadFile(m_hFile, m_pLineBuffer + dwLineBufferPos, m_dwLineBufferSize - dwLineBufferPos, &dwNumRead, NULL)`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L811) **return_statement** `return FALSE;`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L812) **assignment_expression** `dwNumRead += dwLineBufferPos`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L813) **assignment_expression** `dwLineBufferPos = 0`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L814) **binary_expression** `dwNumRead == 0`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L814) **if_statement** `if (dwNumRead == 0)`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L815) **break_statement** `break;`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L816) **binary_expression** `dwLineNum <= dwLastLoadedLine`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L816) **while_statement** `while (dwLineNum <= dwLastLoadedLine)`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L818) **cast_expression** `(size_t)dwLineNum`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L818) **init_declarator** `& rLineInfo = m_arrLines[(size_t)dwLineNum]`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L820) **binary_expression** `dwLineNum < dwLastLoadedLine`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L820) **if_statement** `if (dwLineNum < dwLastLoadedLine)`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L822) **binary_expression** `dwLineNum + 1`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L822) **cast_expression** `(size_t)(dwLineNum + 1)`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L822) **init_declarator** `& rNextLineInfo = m_arrLines[(size_t)(dwLineNum + 1)]`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L823) **assignment_expression** `dwLineSize = rNextLineInfo.m_dwLineStart - rLineInfo.m_dwLineStart`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L823) **binary_expression** `rNextLineInfo.m_dwLineStart - rLineInfo.m_dwLineStart`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L826) **assignment_expression** `dwLineSize = rLineInfo.m_dwSize`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L827) **binary_expression** `dwNumRead - dwLineBufferPos`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L827) **init_declarator** `dwBytesLeft = dwNumRead - dwLineBufferPos`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L828) **binary_expression** `dwLineSize > dwBytesLeft`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L828) **if_statement** `if (dwLineSize > dwBytesLeft)`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L830) **binary_expression** `m_pLineBuffer + dwLineBufferPos`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L830) **call_expression** `MoveMemory(m_pLineBuffer, m_pLineBuffer + dwLineBufferPos, dwBytesLeft)`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L831) **assignment_expression** `dwLineBufferPos = dwBytesLeft`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L832) **break_statement** `break;`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L834) **binary_expression** `m_pLineBuffer + dwLineBufferPos`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L834) **binary_expression** `m_pTextCache + dwLoadOffset`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L834) **call_expression** `m_pDecoder->DecodeString(m_pLineBuffer + dwLineBufferPos, rLineInfo.m_dwSize, m_pTextCache + dwLoadOffset, rLineInfo.m_dwLength)`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp#L835) **binary_expression** `m_pTextCache + dwLoadOffset`
