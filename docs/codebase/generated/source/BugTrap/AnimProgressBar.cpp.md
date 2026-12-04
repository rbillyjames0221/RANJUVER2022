# RanSource/BugTrap/AnimProgressBar.cpp

Source: [RanSource/BugTrap/AnimProgressBar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp)

- Encoding: `utf-8-sig`; lines: 247
- Parsed function definitions: 8; syntax errors: 1
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L1) `StdAfx.h` — relative-casefold: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L16) `AnimProgressBar.h` — relative-exact: [RanSource/BugTrap/AnimProgressBar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L17) `ThemeXP.h` — relative-exact: [RanSource/BugTrap/ThemeXP.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.h)

## Types, fields, declarations, enumerators and macros
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L19-L20) **preproc_def** `#define USE_MEM_DC`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L21-L22) **preproc_def** `#define TIMER_ID 101`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L22-L23) **preproc_def** `#define DEFAULT_TIMEOUT 5`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L23-L24) **preproc_def** `#define DEFAULT_NUM_CHUNKS 5`

## Conditional compilation and directives
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L19) `#define USE_MEM_DC`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L21) `#define TIMER_ID 101`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L22) `#define DEFAULT_TIMEOUT 5`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L23) `#define DEFAULT_NUM_CHUNKS 5`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L102) `#ifdef USE_MEM_DC`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L118) `#else`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L126) `#endif`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L190) `#ifdef USE_MEM_DC`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L195) `#endif`

## Function list
- [L25–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L25-L33) `CAnimProgressBar::CAnimProgressBar(void)` → [`CAnimProgressBar`](../../symbols/cf.md#sym-cf967ad7b5df23133ac76ae3be2ed508c110800a)
- [L38–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L38-L46) `void CAnimProgressBar::Attach(HWND hwnd)` → [`Attach`](../../symbols/1a.md#sym-1afff0157ce3602cca97d4aee826ff3bb0a1d284)
- [L48–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L48-L59) `void CAnimProgressBar::Detach(void)` → [`Detach`](../../symbols/3a.md#sym-3a095fef14a405d511c23851e4cbef7c3d327c1e)
- [L61–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L61-L67) `void CAnimProgressBar::Play()` → [`Play`](../../symbols/5d.md#sym-5d12bd53552cafc41ca6146c04870df2e1574e13)
- [L69–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L69-L75) `void CAnimProgressBar::Stop()` → [`Stop`](../../symbols/9e.md#sym-9e253470c876ee6d5c720eb777aeb82d4c26e28f)
- [L80–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L80-L85) `void CAnimProgressBar::SetTimeout(DWORD dwTimeout)` → [`SetTimeout`](../../symbols/b3.md#sym-b3773d2f6ba1e3b91b5e8feaf1a5d810e66348f4)
- [L91–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L91-L196) `void CAnimProgressBar::DrawAnimProgressBar(HDC hdc, const RECT* prcPaint) const` → [`DrawAnimProgressBar`](../../symbols/e2.md#sym-e2c9892c831b9cdd03650e609f33ec1f97d1764d)
- [L204–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L204-L247) `LRESULT CALLBACK CAnimProgressBar::AnimProgressBarWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`AnimProgressBarWndProc`](../../symbols/63.md#sym-6303bf96ee2580f0b2e97383958d0cf2d2a2d4c3)

### CAnimProgressBar::CAnimProgressBar — [L25–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L25-L33)

`CAnimProgressBar::CAnimProgressBar(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L27) **assignment_expression** `m_bActive = FALSE`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L28) **assignment_expression** `m_dwTimeout = DEFAULT_TIMEOUT`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L29) **assignment_expression** `m_dwNumChunks = DEFAULT_NUM_CHUNKS`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L30) **assignment_expression** `m_dwPosition = 0`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L31) **assignment_expression** `m_hwnd = NULL`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L32) **assignment_expression** `m_pfnAnimProgressBarWndProc = NULL`

### CAnimProgressBar::Attach — [L38–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L38-L46)

`void CAnimProgressBar::Attach(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L40) **binary_expression** `hwnd != NULL`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L40) **call_expression** `_ASSERTE(hwnd != NULL)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L41) **binary_expression** `m_hwnd == NULL`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L41) **call_expression** `_ASSERTE(m_hwnd == NULL)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L42) **assignment_expression** `m_hwnd = hwnd`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L43) **call_expression** `SetWindowLongPtr(hwnd, GWL_USERDATA, (LONG_PTR)this)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L43) **cast_expression** `(LONG_PTR)this`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L44) **assignment_expression** `m_pfnAnimProgressBarWndProc = SubclassWindow(hwnd, AnimProgressBarWndProc)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L44) **call_expression** `SubclassWindow(hwnd, AnimProgressBarWndProc)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L45) **call_expression** `InvalidateRect(hwnd, NULL, TRUE)`

### CAnimProgressBar::Detach — [L48–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L48-L59)

`void CAnimProgressBar::Detach(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L50) **if_statement** `if (m_pfnAnimProgressBarWndProc)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L52) **call_expression** `Stop()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L53) **call_expression** `SubclassWindow(m_hwnd, m_pfnAnimProgressBarWndProc)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L54) **call_expression** `SetWindowLongPtr(m_hwnd, GWL_USERDATA, NULL)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L55) **call_expression** `InvalidateRect(m_hwnd, NULL, TRUE)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L56) **assignment_expression** `m_pfnAnimProgressBarWndProc = NULL`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L57) **assignment_expression** `m_hwnd = NULL`

### CAnimProgressBar::Play — [L61–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L61-L67)

`void CAnimProgressBar::Play()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L63) **if_statement** `if (m_bActive)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L64) **return_statement** `return;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L65) **assignment_expression** `m_bActive = TRUE`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L66) **call_expression** `SetTimer(m_hwnd, TIMER_ID, m_dwTimeout, NULL)`

### CAnimProgressBar::Stop — [L69–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L69-L75)

`void CAnimProgressBar::Stop()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L71) **if_statement** `if (! m_bActive)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L71) **unary_expression** `! m_bActive`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L72) **return_statement** `return;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L73) **assignment_expression** `m_bActive = FALSE`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L74) **call_expression** `KillTimer(m_hwnd, TIMER_ID)`

### CAnimProgressBar::SetTimeout — [L80–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L80-L85)

`void CAnimProgressBar::SetTimeout(DWORD dwTimeout)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L82) **assignment_expression** `m_dwTimeout = dwTimeout`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L83) **if_statement** `if (m_bActive)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L84) **call_expression** `SetTimer(m_hwnd, TIMER_ID, dwTimeout, NULL)`

### CAnimProgressBar::DrawAnimProgressBar — [L91–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L91-L196)

`void CAnimProgressBar::DrawAnimProgressBar(HDC hdc, const RECT* prcPaint) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L93) **binary_expression** `prcPaint == NULL`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L93) **if_statement** `if (prcPaint == NULL)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L96) **call_expression** `GetClientRect(m_hwnd, &rcClient)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L97) **assignment_expression** `prcPaint = &rcClient`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L99) **call_expression** `IsRectEmpty(prcPaint)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L99) **if_statement** `if (IsRectEmpty(prcPaint))`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L100) **return_statement** `return;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L103) **binary_expression** `prcPaint->right - prcPaint->left`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L103) **init_declarator** `nClientWidth = prcPaint->right - prcPaint->left`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L104) **binary_expression** `prcPaint->bottom - prcPaint->top`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L104) **init_declarator** `nClientHeight = prcPaint->bottom - prcPaint->top`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L106) **assignment_expression** `hbmpMem = CreateCompatibleBitmap(hdc, nClientWidth, nClientHeight)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L106) **call_expression** `CreateCompatibleBitmap(hdc, nClientWidth, nClientHeight)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L107) **binary_expression** `hbmpMem == NULL`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L107) **if_statement** `if (hbmpMem == NULL)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L108) **return_statement** `return;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L110) **assignment_expression** `hdcMem = CreateCompatibleDC(hdc)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L110) **call_expression** `CreateCompatibleDC(hdc)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L111) **binary_expression** `hdcMem == NULL`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L111) **if_statement** `if (hdcMem == NULL)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L113) **call_expression** `DeleteBitmap(hbmpMem)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L114) **return_statement** `return;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L116) **call_expression** `SetViewportOrgEx(hdcMem, -prcPaint->left, -prcPaint->top, NULL)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L116) **unary_expression** `-prcPaint->left`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L116) **unary_expression** `-prcPaint->top`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L117) **call_expression** `SelectBitmap(hdcMem, hbmpMem)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L117) **init_declarator** `hbmpSafe = SelectBitmap(hdcMem, hbmpMem)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L122) **call_expression** `CreateRectRgnIndirect(prcPaint)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L122) **init_declarator** `hrgn = CreateRectRgnIndirect(prcPaint)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L123) **call_expression** `SelectClipRgn(hdc, hrgn)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L124) **call_expression** `DeleteRgn(hrgn)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L125) **init_declarator** `hdcMem = hdc`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L129) **call_expression** `themeXP.IsAppThemed()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L129) **init_declarator** `bAppThemed = themeXP.IsAppThemed()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L130) **if_statement** `if (bAppThemed)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L132) **call_expression** `themeXP.OpenTheme(m_hwnd, L"<string>")`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L132) **if_statement** `if (! themeXP.OpenTheme(m_hwnd, L"<string>"))`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L132) **unary_expression** `! themeXP.OpenTheme(m_hwnd, L"<string>")`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L133) **assignment_expression** `bAppThemed = FALSE`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L137) **call_expression** `GetClientRect(m_hwnd, &rcClient)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L139) **call_expression** `GetClipBox(hdc, &rcClip)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L141) **if_statement** `if (bAppThemed)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L143) **call_expression** `themeXP.DrawThemeBackground(hdcMem, PP_BAR, 0, &rcClient, &rcClip)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L145) **call_expression** `themeXP.GetThemeBackgroundContentRect(hdcMem, PP_BAR, 0, &rcClient, &rcContent)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L147) **call_expression** `themeXP.GetThemePartSize(hdcMem, PP_CHUNK, 0, &rcContent, TS_TRUE, &szChunk)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L148) **binary_expression** `m_dwNumChunks * szChunk.cx`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L148) **init_declarator** `dwChunksWidth = m_dwNumChunks * szChunk.cx`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L149) **binary_expression** `m_dwPosition % (rcContent.right - rcContent.left + dwChunksWidth)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L149) **binary_expression** `rcContent.right - rcContent.left`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L149) **binary_expression** `rcContent.right - rcContent.left + dwChunksWidth`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L149) **init_declarator** `dwPosition = m_dwPosition % (rcContent.right - rcContent.left + dwChunksWidth)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L150) **binary_expression** `(int)dwPosition - (int)dwChunksWidth`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L150) **cast_expression** `(int)dwChunksWidth`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L150) **cast_expression** `(int)dwPosition`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L150) **init_declarator** `nPosition = (int)dwPosition - (int)dwChunksWidth`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L152) **assignment_expression** `rcChunk.left = rcContent.left + nPosition`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L152) **binary_expression** `rcContent.left + nPosition`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L153) **assignment_expression** `rcChunk.top = rcContent.top`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L154) **assignment_expression** `rcChunk.bottom = rcContent.bottom`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L155) **binary_expression** `dwChunkNum < m_dwNumChunks`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L155) **for_statement** `for (DWORD dwChunkNum = 0; dwChunkNum < m_dwNumChunks; ++dwChunkNum)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L155) **init_declarator** `dwChunkNum = 0`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L155) **update_expression** `++dwChunkNum`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L157) **assignment_expression** `rcChunk.right = rcChunk.left + szChunk.cx`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L157) **binary_expression** `rcChunk.left + szChunk.cx`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L158) **binary_expression** `rcChunk.left < rcClip.right`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L158) **binary_expression** `rcClip.left <= rcChunk.right`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L158) **binary_expression** `rcClip.left <= rcChunk.right && rcChunk.left < rcClip.right`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L158) **if_statement** `if (rcClip.left <= rcChunk.right && rcChunk.left < rcClip.right)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L159) **call_expression** `themeXP.DrawThemeBackground(hdcMem, PP_CHUNK, 0, &rcChunk, &rcClip)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L160) **assignment_expression** `rcChunk.left = rcChunk.right`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L165) **call_expression** `GetSysColorBrush(COLOR_BTNFACE)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L165) **init_declarator** `brushBtnFace = GetSysColorBrush(COLOR_BTNFACE)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L166) **call_expression** `FillRect(hdcMem, &rcClip, brushBtnFace)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L167) **call_expression** `GetSysColorBrush(COLOR_HIGHLIGHT)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L167) **init_declarator** `brushHighlight = GetSysColorBrush(COLOR_HIGHLIGHT)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L168) **call_expression** `GetSystemMetrics(SM_CXEDGE)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L168) **init_declarator** `nCXEdge = GetSystemMetrics(SM_CXEDGE)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L169) **call_expression** `GetSystemMetrics(SM_CYEDGE)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L169) **init_declarator** `nCYEdge = GetSystemMetrics(SM_CYEDGE)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L171) **assignment_expression** `szChunk.cy = rcClient.bottom - rcClient.top`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L171) **binary_expression** `rcClient.bottom - rcClient.top`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L172) **assignment_expression** `szChunk.cx = szChunk.cy * 3 / 4`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L172) **binary_expression** `szChunk.cy * 3`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L172) **binary_expression** `szChunk.cy * 3 / 4`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L173) **binary_expression** `m_dwNumChunks * szChunk.cx`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L173) **init_declarator** `dwChunksWidth = m_dwNumChunks * szChunk.cx`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L174) **binary_expression** `m_dwPosition % (rcClient.right - rcClient.left + dwChunksWidth)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L174) **binary_expression** `rcClient.right - rcClient.left`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L174) **binary_expression** `rcClient.right - rcClient.left + dwChunksWidth`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L174) **init_declarator** `dwPosition = m_dwPosition % (rcClient.right - rcClient.left + dwChunksWidth)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L175) **binary_expression** `(int)dwPosition - (int)dwChunksWidth`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L175) **cast_expression** `(int)dwChunksWidth`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L175) **cast_expression** `(int)dwPosition`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L175) **init_declarator** `nPosition = (int)dwPosition - (int)dwChunksWidth`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L177) **assignment_expression** `rcChunk.left = rcClient.left + nPosition + nCXEdge`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L177) **binary_expression** `rcClient.left + nPosition`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L177) **binary_expression** `rcClient.left + nPosition + nCXEdge`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L178) **assignment_expression** `rcChunk.top = rcClient.top + nCYEdge`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L178) **binary_expression** `rcClient.top + nCYEdge`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L179) **assignment_expression** `rcChunk.bottom = rcClient.bottom - nCYEdge`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L179) **binary_expression** `rcClient.bottom - nCYEdge`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L180) **assignment_expression** `szChunk.cx -= 2 * nCXEdge`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L180) **binary_expression** `2 * nCXEdge`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L181) **binary_expression** `dwChunkNum < m_dwNumChunks`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L181) **for_statement** `for (DWORD dwChunkNum = 0; dwChunkNum < m_dwNumChunks; ++dwChunkNum)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L181) **init_declarator** `dwChunkNum = 0`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L181) **update_expression** `++dwChunkNum`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L183) **assignment_expression** `rcChunk.right = rcChunk.left + szChunk.cx`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L183) **binary_expression** `rcChunk.left + szChunk.cx`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L184) **binary_expression** `rcChunk.left < rcClip.right`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L184) **binary_expression** `rcClip.left <= rcChunk.right`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L184) **binary_expression** `rcClip.left <= rcChunk.right && rcChunk.left < rcClip.right`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L184) **if_statement** `if (rcClip.left <= rcChunk.right && rcChunk.left < rcClip.right)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L185) **call_expression** `FillRect(hdcMem, &rcChunk, brushHighlight)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L186) **assignment_expression** `rcChunk.left = rcChunk.right + nCXEdge`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L186) **binary_expression** `rcChunk.right + nCXEdge`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L191) **call_expression** `BitBlt(hdc, prcPaint->left, prcPaint->top, nClientWidth, nClientHeight, hdcMem, prcPaint->left, prcPaint->top, SRCCOPY)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L192) **call_expression** `SelectBitmap(hdcMem, hbmpSafe)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L193) **call_expression** `DeleteDC(hdcMem)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L194) **call_expression** `DeleteBitmap(hbmpMem)`

### CAnimProgressBar::AnimProgressBarWndProc — [L204–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L204-L247)

`LRESULT CALLBACK CAnimProgressBar::AnimProgressBarWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L209) **call_expression** `GetWindowLongPtr(hwnd, GWL_USERDATA)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L209) **cast_expression** `(CAnimProgressBar*)GetWindowLongPtr(hwnd, GWL_USERDATA)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L209) **init_declarator** `* _this = (CAnimProgressBar*)GetWindowLongPtr(hwnd, GWL_USERDATA)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L210) **binary_expression** `_this != NULL`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L210) **call_expression** `_ASSERTE(_this != NULL)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L211) **switch_statement** `switch(uMsg)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L213) **case_statement** `case WM_ERASEBKGND`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L214) **return_statement** `return TRUE;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L215) **case_statement** `case WM_PAINT`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L216) **assignment_expression** `hdc = (HDC)wParam`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L216) **cast_expression** `(HDC)wParam`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L217) **if_statement** `if (! hdc)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L217) **unary_expression** `! hdc`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L219) **assignment_expression** `hdc = BeginPaint(hwnd, &ps)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L219) **call_expression** `BeginPaint(hwnd, &ps)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L220) **if_statement** `if (hdc)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L222) **call_expression** `_this->DrawAnimProgressBar(hdc, &ps.rcPaint)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L223) **call_expression** `EndPaint(hwnd, &ps)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L227) **call_expression** `_this->DrawAnimProgressBar(hdc, NULL)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L228) **return_statement** `return 0;`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L229) **case_statement** `case WM_PRINTCLIENT`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L230) **assignment_expression** `hdc = (HDC)wParam`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L230) **cast_expression** `(HDC)wParam`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L231) **call_expression** `_this->DrawAnimProgressBar(hdc, NULL)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L232) **return_statement** `return 0;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L233) **case_statement** `case WM_TIMER`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L234) **if_statement** `if (! _this->m_bActive)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L234) **unary_expression** `! _this->m_bActive`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L235) **return_statement** `return 0;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L236) **update_expression** `++_this->m_dwPosition`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L237) **call_expression** `RedrawWindow(_this->m_hwnd, NULL, NULL, RDW_INVALIDATE)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L238) **return_statement** `return 0;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L239) **case_statement** `case WM_DESTROY`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L240) **call_expression** `_this->Stop()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L241) **return_statement** `return 0;`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L242) **case_statement** `case WM_NCHITTEST`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L243) **return_statement** `return HTTRANSPARENT;`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L244) **case_statement** `default`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L245) **call_expression** `DefWindowProc(hwnd, uMsg, wParam, lParam)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L245) **return_statement** `return DefWindowProc(hwnd, uMsg, wParam, lParam);`

## Call-name cross-reference candidates
- [`BeginPaint`](../../symbols/4f.md#sym-4f791d00ad7e9e397f3ea0a9a014f2b780b3eb06): [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L219)
- [`BitBlt`](../../symbols/ef.md#sym-ef04d99519f916726cba31d88e4525ee1ceb8a90): [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L191)
- [`CreateCompatibleBitmap`](../../symbols/f5.md#sym-f5c4dc4340198bce432c2ff6f9ae948e237e8a5f): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L106)
- [`CreateCompatibleDC`](../../symbols/23.md#sym-23b5b23ac173fb6124a8d363ab25b0ca8542ccae): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L110)
- [`CreateRectRgnIndirect`](../../symbols/c7.md#sym-c7727e35cdc534639084f499e9d278328c9751b1): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L122)
- [`DefWindowProc`](../../symbols/cc.md#sym-ccb6ab31064893bd4ee070155bf2d29ddab2c0e5): [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L245)
- [`DeleteBitmap`](../../symbols/d8.md#sym-d80d4186e1ee263006eabb83402c8e8b0dfadcf7): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L113), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L194)
- [`DeleteDC`](../../symbols/28.md#sym-2895fb6921128ce96af4e78751dd856e84a5c9b2): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L193)
- [`DeleteRgn`](../../symbols/fd.md#sym-fde0d041f51826ddcbf48e4c70682da4ac5ec634): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L124)
- [`DrawAnimProgressBar`](../../symbols/e2.md#sym-e2c9892c831b9cdd03650e609f33ec1f97d1764d): [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L222), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L227), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L231)
- [`DrawThemeBackground`](../../symbols/5c.md#sym-5ce9892d6c4df271062151354e78f3453e5b0a7d): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L143), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L159)
- [`EndPaint`](../../symbols/50.md#sym-50ddae5da05e39a228df4e581d7f40d61214edd7): [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L223)
- [`FillRect`](../../symbols/3e.md#sym-3e6845a88325da068c43c84b9f0ee34991c25134): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L166), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L185)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L96), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L137)
- [`GetClipBox`](../../symbols/76.md#sym-76aff8bfb6c3e1668719245ab06c6a329744cc62): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L139)
- [`GetSysColorBrush`](../../symbols/40.md#sym-405f749df5e6c06428a4f702da984a0ef8107dd4): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L165), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L167)
- [`GetSystemMetrics`](../../symbols/65.md#sym-65bc621d9277c6960c961a2cf0670eb4aa0592c6): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L168), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L169)
- [`GetThemeBackgroundContentRect`](../../symbols/75.md#sym-755bce5a1b3fbd6f13d4e37669753ae2a0a77cf0): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L145)
- [`GetThemePartSize`](../../symbols/82.md#sym-825c228ca030961c562579d473518079ab760fae): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L147)
- [`GetWindowLongPtr`](../../symbols/3c.md#sym-3cd662b3e4d65d004c1b3376dfd35c69c298d967): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L209)
- [`InvalidateRect`](../../symbols/00.md#sym-008d7ffdaae610b8a5008f8d13c2529038ea85b9): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L45), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L55)
- [`IsAppThemed`](../../symbols/8a.md#sym-8a98244948cb490dc05744d643c2b71f2dfe2105): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L129)
- [`IsRectEmpty`](../../symbols/06.md#sym-06bbeea560547783fff77a6fd10caec57b57ddfd): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L99)
- [`KillTimer`](../../symbols/1c.md#sym-1cc274147508fd1f0d0b7335ba5408931bba7c5f): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L74)
- [`OpenTheme`](../../symbols/af.md#sym-af2ee6de19349214342963b6fd1107137fc9e946): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L132)
- [`RedrawWindow`](../../symbols/50.md#sym-5051f1c8c5360d01d6f68cb6ecaab42de668c47e): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L237)
- [`SelectBitmap`](../../symbols/dc.md#sym-dc2331bad3cfa344a30f99f27e529f7e188949c7): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L117), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L192)
- [`SelectClipRgn`](../../symbols/9f.md#sym-9fe504c7d067d306535109ae78969a53f0a37dc8): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L123)
- [`SetTimer`](../../symbols/80.md#sym-80438845b1fe34690333b032c11e762cc883bba8): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L66), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L84)
- [`SetViewportOrgEx`](../../symbols/33.md#sym-33b1ff71f233369163e38c2c528be2bab33f42fe): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L116)
- [`SetWindowLongPtr`](../../symbols/5f.md#sym-5f5b0d6f4765cb539d1bdc20440c8945d9e797f3): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L43), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L54)
- [`Stop`](../../symbols/9e.md#sym-9e253470c876ee6d5c720eb777aeb82d4c26e28f): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L52), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L240)
- [`SubclassWindow`](../../symbols/9a.md#sym-9a3e1d1131c510565b0f69c3be4963bde59959ba): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L44), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L53)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L41), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L210)

## Lexical fallback (review macro or parser coverage)
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L91) `void CAnimProgressBar::DrawAnimProgressBar(HDC hdc, const RECT* prcPaint) const`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L163) `else`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L226) `else`

## Parser issue locations
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp#L204) ERROR
