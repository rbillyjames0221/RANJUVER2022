# RanSource/BugTrap/LayoutManager.cpp

Source: [RanSource/BugTrap/LayoutManager.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp)

- Encoding: `utf-8-sig`; lines: 160
- Parsed function definitions: 3; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L16) `LayoutManager.h` — relative-exact: [RanSource/BugTrap/LayoutManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L17) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)

## Types, fields, declarations, enumerators and macros
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L20-L21) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L19) `#ifdef _DEBUG`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L20) `#define new DEBUG_NEW`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L21) `#endif`

## Function list
- [L30–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L30-L38) `LAYOUT_INFO::LAYOUT_INFO(int nCtlID, int nRatioX1, int nRatioY1, int nRatioX2, int nRatioY2)` → [`LAYOUT_INFO`](../../symbols/4c.md#sym-4c880214d06ec7fc70d174b7936499c40cf930c9)
- [L46–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L46-L79) `void CLayoutManager::InitLayout(HWND hwndParent, LAYOUT_INFO arrLayout[], int nItemCount, bool bAddSizeBox)` → [`InitLayout`](../../symbols/81.md#sym-8113fbd6fbfdf955f955902de7a4f2ddc8e248e6)
- [L81–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L81-L160) `void CLayoutManager::ApplyLayout(void)` → [`ApplyLayout`](../../symbols/30.md#sym-3018de8515618dbfcfb106e0f5961bd6aeafb719)

### LAYOUT_INFO::LAYOUT_INFO — [L30–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L30-L38)

`LAYOUT_INFO::LAYOUT_INFO(int nCtlID, int nRatioX1, int nRatioY1, int nRatioX2, int nRatioY2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L32) **assignment_expression** `m_nCtlID = nCtlID`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L33) **assignment_expression** `m_nRatioX1 = nRatioX1`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L34) **assignment_expression** `m_nRatioY1 = nRatioY1`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L35) **assignment_expression** `m_nRatioX2 = nRatioX2`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L36) **assignment_expression** `m_nRatioY2 = nRatioY2`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L37) **call_expression** `ZeroMemory(&m_rcOriginal, sizeof(m_rcOriginal))`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L37) **sizeof_expression** `sizeof(m_rcOriginal)`

### CLayoutManager::InitLayout — [L46–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L46-L79)

`void CLayoutManager::InitLayout(HWND hwndParent, LAYOUT_INFO arrLayout[], int nItemCount, bool bAddSizeBox)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L48) **call_expression** `GetWindowLong(hwndParent, GWL_STYLE)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L48) **init_declarator** `lStyle = GetWindowLong(hwndParent, GWL_STYLE)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L49) **assignment_expression** `lStyle \|= WS_CLIPCHILDREN \| WS_CLIPSIBLINGS`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L49) **binary_expression** `WS_CLIPCHILDREN \| WS_CLIPSIBLINGS`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L50) **call_expression** `SetWindowLong(hwndParent, GWL_STYLE, lStyle)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L53) **call_expression** `GetWindowRect(hwndParent, &rcWindow)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L54) **assignment_expression** `m_ptMinWindowSize.x = rcWindow.right - rcWindow.left`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L54) **binary_expression** `rcWindow.right - rcWindow.left`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L55) **assignment_expression** `m_ptMinWindowSize.y = rcWindow.bottom - rcWindow.top`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L55) **binary_expression** `rcWindow.bottom - rcWindow.top`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L58) **call_expression** `GetClientRect(hwndParent, &rcClient)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L59) **assignment_expression** `m_ptMinClientSize.x = rcClient.right`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L60) **assignment_expression** `m_ptMinClientSize.y = rcClient.bottom`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L62) **assignment_expression** `m_hwndParent = hwndParent`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L63) **assignment_expression** `m_arrLayout = arrLayout`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L64) **assignment_expression** `m_nItemCount = nItemCount`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L66) **binary_expression** `iPos < nItemCount`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L66) **for_statement** `for (int iPos = 0; iPos < nItemCount; ++iPos)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L66) **init_declarator** `iPos = 0`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L66) **update_expression** `++iPos`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L68) **init_declarator** `& rLayoutInfo = arrLayout[iPos]`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L69) **call_expression** `GetDlgItem(hwndParent, rLayoutInfo.m_nCtlID)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L69) **init_declarator** `hwndCtl = GetDlgItem(hwndParent, rLayoutInfo.m_nCtlID)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L70) **init_declarator** `& rcOriginal = rLayoutInfo.m_rcOriginal`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L71) **call_expression** `GetWindowRect(hwndCtl, &rcOriginal)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L72) **binary_expression** `(PPOINT)&rcOriginal`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L72) **call_expression** `ScreenToClient(hwndParent, (PPOINT)&rcOriginal)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L73) **binary_expression** `(PPOINT)&rcOriginal + 1`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L73) **call_expression** `ScreenToClient(hwndParent, (PPOINT)&rcOriginal + 1)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L73) **cast_expression** `(PPOINT)&rcOriginal`
- [L76–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L76-L78) **assignment_expression** `m_hwndSizeBox = bAddSizeBox ? CreateWindow(WC_SCROLLBAR, NULL, WS_CHILD \| WS_VISIBLE \| WS_GROUP \| SBS_SIZEGRIP \| SBS_SIZEBOXBOTTOMRIGHTALIGN \| WS_CLIPSIBLINGS, rcClient.left, rcClient.top, rcClient.right, rcClient.bottom, hwndParent, NULL, g_hInstance, NULL) : NULL`
- [L76–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L76-L78) **conditional_expression** `bAddSizeBox ? CreateWindow(WC_SCROLLBAR, NULL, WS_CHILD \| WS_VISIBLE \| WS_GROUP \| SBS_SIZEGRIP \| SBS_SIZEBOXBOTTOMRIGHTALIGN \| WS_CLIPSIBLINGS, rcClient.left, rcClient.top, rcClient.right, rcClient.bottom, hwndParent, NULL, g_hInstance, NULL) : NULL`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L77) **binary_expression** `WS_CHILD \| WS_VISIBLE`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L77) **binary_expression** `WS_CHILD \| WS_VISIBLE \| WS_GROUP`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L77) **binary_expression** `WS_CHILD \| WS_VISIBLE \| WS_GROUP \| SBS_SIZEGRIP`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L77) **binary_expression** `WS_CHILD \| WS_VISIBLE \| WS_GROUP \| SBS_SIZEGRIP \| SBS_SIZEBOXBOTTOMRIGHTALIGN`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L77) **binary_expression** `WS_CHILD \| WS_VISIBLE \| WS_GROUP \| SBS_SIZEGRIP \| SBS_SIZEBOXBOTTOMRIGHTALIGN \| WS_CLIPSIBLINGS`
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L77-L78) **call_expression** `CreateWindow(WC_SCROLLBAR, NULL, WS_CHILD \| WS_VISIBLE \| WS_GROUP \| SBS_SIZEGRIP \| SBS_SIZEBOXBOTTOMRIGHTALIGN \| WS_CLIPSIBLINGS, rcClient.left, rcClient.top, rcClient.right, rcClient.bottom, hwndParent, NULL, g_hInstance, NULL)`

### CLayoutManager::ApplyLayout — [L81–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L81-L160)

`void CLayoutManager::ApplyLayout(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L83) **if_statement** `if (! m_arrLayout)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L83) **unary_expression** `! m_arrLayout`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L84) **return_statement** `return;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L87) **call_expression** `GetClientRect(m_hwndParent, &rcClient)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L88) **binary_expression** `rcClient.right - m_ptMinClientSize.x`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L88) **init_declarator** `nWindowDeltaX = rcClient.right - m_ptMinClientSize.x`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L89) **binary_expression** `rcClient.bottom - m_ptMinClientSize.y`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L89) **init_declarator** `nWindowDeltaY = rcClient.bottom - m_ptMinClientSize.y`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L91) **call_expression** `IsWindowVisible(m_hwndParent)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L91) **init_declarator** `bVisible = IsWindowVisible(m_hwndParent)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L92) **if_statement** `if (bVisible)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L93) **call_expression** `SendMessage(m_hwndParent, WM_SETREDRAW, FALSE, 0)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L96) **assignment_expression** `iPos = 0`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L96) **binary_expression** `iPos < m_nItemCount`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L96) **for_statement** `for (iPos = 0; iPos < m_nItemCount; ++iPos)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L96) **update_expression** `++iPos`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L98) **init_declarator** `& rLayoutInfo = m_arrLayout[iPos]`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L99) **init_declarator** `& rcOriginal = rLayoutInfo.m_rcOriginal`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L102) **binary_expression** `nWindowDeltaX > 0`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L102) **if_statement** `if (nWindowDeltaX > 0)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L104) **assignment_expression** `rcCtl.left = rcOriginal.left + nWindowDeltaX * rLayoutInfo.m_nRatioX1 / ALIGN_RANGE`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L104) **binary_expression** `nWindowDeltaX * rLayoutInfo.m_nRatioX1`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L104) **binary_expression** `nWindowDeltaX * rLayoutInfo.m_nRatioX1 / ALIGN_RANGE`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L104) **binary_expression** `rcOriginal.left + nWindowDeltaX * rLayoutInfo.m_nRatioX1 / ALIGN_RANGE`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L105) **assignment_expression** `rcCtl.right = rcOriginal.right + nWindowDeltaX * rLayoutInfo.m_nRatioX2 / ALIGN_RANGE`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L105) **binary_expression** `nWindowDeltaX * rLayoutInfo.m_nRatioX2`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L105) **binary_expression** `nWindowDeltaX * rLayoutInfo.m_nRatioX2 / ALIGN_RANGE`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L105) **binary_expression** `rcOriginal.right + nWindowDeltaX * rLayoutInfo.m_nRatioX2 / ALIGN_RANGE`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L109) **assignment_expression** `rcCtl.left = rcOriginal.left`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L110) **assignment_expression** `rcCtl.right = rcOriginal.right`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L113) **binary_expression** `nWindowDeltaY > 0`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L113) **if_statement** `if (nWindowDeltaY > 0)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L115) **assignment_expression** `rcCtl.top = rcOriginal.top + nWindowDeltaY * rLayoutInfo.m_nRatioY1 / ALIGN_RANGE`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L115) **binary_expression** `nWindowDeltaY * rLayoutInfo.m_nRatioY1`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L115) **binary_expression** `nWindowDeltaY * rLayoutInfo.m_nRatioY1 / ALIGN_RANGE`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L115) **binary_expression** `rcOriginal.top + nWindowDeltaY * rLayoutInfo.m_nRatioY1 / ALIGN_RANGE`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L116) **assignment_expression** `rcCtl.bottom = rcOriginal.bottom + nWindowDeltaY * rLayoutInfo.m_nRatioY2 / ALIGN_RANGE`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L116) **binary_expression** `nWindowDeltaY * rLayoutInfo.m_nRatioY2`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L116) **binary_expression** `nWindowDeltaY * rLayoutInfo.m_nRatioY2 / ALIGN_RANGE`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L116) **binary_expression** `rcOriginal.bottom + nWindowDeltaY * rLayoutInfo.m_nRatioY2 / ALIGN_RANGE`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L120) **assignment_expression** `rcCtl.top = rcOriginal.top`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L121) **assignment_expression** `rcCtl.bottom = rcOriginal.bottom`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L124) **call_expression** `GetScrollPos(m_hwndParent, SB_HORZ)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L124) **init_declarator** `nHorScrollVal = GetScrollPos(m_hwndParent, SB_HORZ)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L125) **assignment_expression** `rcCtl.left -= nHorScrollVal`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L126) **assignment_expression** `rcCtl.right -= nHorScrollVal`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L127) **call_expression** `GetScrollPos(m_hwndParent, SB_VERT)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L127) **init_declarator** `nVertScrollVal = GetScrollPos(m_hwndParent, SB_VERT)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L128) **assignment_expression** `rcCtl.top -= nVertScrollVal`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L129) **assignment_expression** `rcCtl.bottom -= nVertScrollVal`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L131) **call_expression** `GetDlgItem(m_hwndParent, rLayoutInfo.m_nCtlID)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L131) **init_declarator** `hwndCtl = GetDlgItem(m_hwndParent, rLayoutInfo.m_nCtlID)`
- [L132–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L132-L138) **call_expression** `SetWindowPos(hwndCtl, NULL, rcCtl.left, rcCtl.top, rcCtl.right - rcCtl.left, rcCtl.bottom - rcCtl.top, SWP_NOACTIVATE \| SWP_NOOWNERZORDER \| SWP_NOZORDER \| SWP_NOREDRAW)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L136) **binary_expression** `rcCtl.right - rcCtl.left`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L137) **binary_expression** `rcCtl.bottom - rcCtl.top`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L138) **binary_expression** `SWP_NOACTIVATE \| SWP_NOOWNERZORDER`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L138) **binary_expression** `SWP_NOACTIVATE \| SWP_NOOWNERZORDER \| SWP_NOZORDER`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L138) **binary_expression** `SWP_NOACTIVATE \| SWP_NOOWNERZORDER \| SWP_NOZORDER \| SWP_NOREDRAW`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L141) **if_statement** `if (m_hwndSizeBox)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L144) **call_expression** `GetWindowRect(m_hwndSizeBox, &rcCtl)`
- [L145–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L145-L151) **call_expression** `SetWindowPos(m_hwndSizeBox, NULL, rcClient.right - (rcCtl.right - rcCtl.left), rcClient.bottom - (rcCtl.bottom - rcCtl.top), 0, 0, SWP_NOACTIVATE \| SWP_NOOWNERZORDER \| SWP_NOZORDER \| SWP_NOREDRAW \| SWP_NOSIZE)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L147) **binary_expression** `rcClient.right - (rcCtl.right - rcCtl.left)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L147) **binary_expression** `rcCtl.right - rcCtl.left`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L148) **binary_expression** `rcClient.bottom - (rcCtl.bottom - rcCtl.top)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L148) **binary_expression** `rcCtl.bottom - rcCtl.top`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L151) **binary_expression** `SWP_NOACTIVATE \| SWP_NOOWNERZORDER`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L151) **binary_expression** `SWP_NOACTIVATE \| SWP_NOOWNERZORDER \| SWP_NOZORDER`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L151) **binary_expression** `SWP_NOACTIVATE \| SWP_NOOWNERZORDER \| SWP_NOZORDER \| SWP_NOREDRAW`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L151) **binary_expression** `SWP_NOACTIVATE \| SWP_NOOWNERZORDER \| SWP_NOZORDER \| SWP_NOREDRAW \| SWP_NOSIZE`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L152) **call_expression** `IsMaximized(m_hwndParent)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L152) **call_expression** `ShowWindow(m_hwndSizeBox, IsMaximized(m_hwndParent) ? SW_HIDE : SW_SHOW)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L152) **conditional_expression** `IsMaximized(m_hwndParent) ? SW_HIDE : SW_SHOW`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L155) **if_statement** `if (bVisible)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L157) **call_expression** `SendMessage(m_hwndParent, WM_SETREDRAW, TRUE, 0)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L158) **binary_expression** `RDW_ERASE \| RDW_INVALIDATE`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L158) **binary_expression** `RDW_ERASE \| RDW_INVALIDATE \| RDW_UPDATENOW`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L158) **binary_expression** `RDW_ERASE \| RDW_INVALIDATE \| RDW_UPDATENOW \| RDW_ALLCHILDREN`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L158) **call_expression** `RedrawWindow(m_hwndParent, NULL, NULL, RDW_ERASE \| RDW_INVALIDATE \| RDW_UPDATENOW \| RDW_ALLCHILDREN)`

## Call-name cross-reference candidates
- [`CreateWindow`](../../symbols/a9.md#sym-a98e6d711d9af0fd16d01dfbb41496439d6f9cc2): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L77)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L58), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L87)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L69), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L131)
- [`GetScrollPos`](../../symbols/e4.md#sym-e4d2327fc8fcb51692b49e990c33d027d9a657b6): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L124), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L127)
- [`GetWindowLong`](../../symbols/5a.md#sym-5ada07b40b90c794e7ab5638a6859d763762fb66): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L48)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L53), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L71), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L144)
- [`IsMaximized`](../../symbols/d5.md#sym-d5e67a513b10364e0eb367e0f23667d2f48bf68b): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L152)
- [`IsWindowVisible`](../../symbols/bb.md#sym-bb97e78932cde96140bd84b635bdc5f37811a795): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L91)
- [`RedrawWindow`](../../symbols/50.md#sym-5051f1c8c5360d01d6f68cb6ecaab42de668c47e): [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L158)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L72), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L73)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L93), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L157)
- [`SetWindowLong`](../../symbols/39.md#sym-3925a23c6bc3f89b80e9f8808ac3ba32b7da4e6a): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L50)
- [`SetWindowPos`](../../symbols/6a.md#sym-6a363a78b76687678ba719627a0c707cb56d28ac): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L132), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L145)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L152)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L37)

## Lexical fallback (review macro or parser coverage)
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L107) `else`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp#L118) `else`
