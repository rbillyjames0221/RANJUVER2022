# RanSource/EditorText/mainfrm.cpp

Source: [RanSource/EditorText/mainfrm.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp)

- Encoding: `cp949`; lines: 161
- Parsed function definitions: 6; syntax errors: 6
- Project membership: [RanSource/EditorText/EditorText.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L14) `EditorText.h` — relative-exact: [RanSource/EditorText/EditorText.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L15) `mainfrm.h` — relative-exact: [RanSource/EditorText/mainfrm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L16) `imm.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L18-L19) **preproc_def** `#define ID_IME_MODE 61446`
- [L29–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L29-L35) **declaration** `static UINT BASED_CODE buttons[] = { // same order as in the bitmap "<string>" ID_FILE_NEW, ID_FILE_OPEN, ID_FILE_SAVE, 0, ID_EDIT_CUT, ID_EDIT_COPY, ID_EDIT_PASTE, 0, ID_FILE_PRINT, ID_APP_ABOUT, };`
- [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L37-L40) **declaration** `static UINT BASED_CODE indicators[] = { 0, ID_IME_MODE, ID_INDICATOR_CAPS, ID_INDICATOR_NUM, ID_INDICATOR_SCRL, };`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L72) **declaration** `static TCHAR BASED_CODE szSection[] = _T("<string>");`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L73) **declaration** `static TCHAR BASED_CODE szWindowPos[] = _T("<string>");`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L74) **declaration** `static TCHAR szFormat[] = _T("<string>");`

## Conditional compilation and directives
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L18) `#define ID_IME_MODE 61446`

## Function list
- [L42–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L42-L67) `int CMainFrame::OnCreate(LPCREATESTRUCT lpCreateStruct)` → [`OnCreate`](../../symbols/ad.md#sym-ade6c2484f5a2eeeaea5406fc65de147dc40ebb2)
- [L76–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L76-L96) `static BOOL PASCAL NEAR ReadWindowPlacement(LPWINDOWPLACEMENT pwp)` → [`ReadWindowPlacement`](../../symbols/1a.md#sym-1a2e805835205a07cdc5494324a1d7553d785ae7)
- [L98–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L98-L110) `static void PASCAL NEAR WriteWindowPlacement(LPWINDOWPLACEMENT pwp) // write a window placement to settings section of app's ini file` → [`WriteWindowPlacement`](../../symbols/0c.md#sym-0c0c94104bfdf10d87252327972f289f278f299c)
- [L114–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L114-L126) `void CMainFrame::InitialShowWindow(UINT nCmdShow)` → [`InitialShowWindow`](../../symbols/11.md#sym-111701324abfc033b36991263d483fd48e4e61de)
- [L128–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L128-L143) `void CMainFrame::OnClose()` → [`OnClose`](../../symbols/a5.md#sym-a553070b8038618ecb5814e3862e10548e9e3606)
- [L145–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L145-L160) `void CMainFrame::OnUpdateIMEPane(CCmdUI* pCmdUI)` → [`OnUpdateIMEPane`](../../symbols/04.md#sym-047971678d503bd005a0c3e855977360ab2f0e42)

### CMainFrame::OnCreate — [L42–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L42-L67)

`int CMainFrame::OnCreate(LPCREATESTRUCT lpCreateStruct)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L44) **binary_expression** `CMDIFrameWnd::OnCreate(lpCreateStruct) == -1`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L44) **call_expression** `CMDIFrameWnd::OnCreate(lpCreateStruct)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L44) **if_statement** `if (CMDIFrameWnd::OnCreate(lpCreateStruct) == -1)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L45) **return_statement** `return -1;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L47) **binary_expression** `WS_CHILD \| WS_VISIBLE`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L47) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L47) **if_statement** `if (!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC) \|\| !m_wndToolBar.LoadBitmap(IDR_MAINFRAME) \|\| !m_wndToolBar.SetButtons(buttons, sizeof(buttons)/sizeof(UINT)))`
- [L47–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L47-L48) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER`
- [L47–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L47-L48) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS`
- [L47–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L47-L48) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY`
- [L47–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L47-L48) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC`
- [L47–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L47-L48) **call_expression** `m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC)`
- [L47–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L47-L48) **unary_expression** `!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC)`
- [L47–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L47-L49) **binary_expression** `!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC) \|\| !m_wndToolBar.LoadBitmap(IDR_MAINFRAME)`
- [L47–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L47-L50) **binary_expression** `!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC) \|\| !m_wndToolBar.LoadBitmap(IDR_MAINFRAME) \|\| !m_wndToolBar.SetButtons(buttons, sizeof(buttons)/sizeof(UINT))`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L49) **call_expression** `m_wndToolBar.LoadBitmap(IDR_MAINFRAME)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L49) **unary_expression** `!m_wndToolBar.LoadBitmap(IDR_MAINFRAME)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L50) **binary_expression** `sizeof(buttons)/sizeof(UINT)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L50) **call_expression** `m_wndToolBar.SetButtons(buttons, sizeof(buttons)/sizeof(UINT))`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L50) **sizeof_expression** `sizeof(UINT)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L50) **sizeof_expression** `sizeof(buttons)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L50) **unary_expression** `!m_wndToolBar.SetButtons(buttons, sizeof(buttons)/sizeof(UINT))`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L52) **return_statement** `return -1;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L54) **call_expression** `m_wndStatusBar.Create(this)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L54) **if_statement** `if (!m_wndStatusBar.Create(this) \|\| !m_wndStatusBar.SetIndicators(indicators, sizeof(indicators)/sizeof(UINT)))`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L54) **unary_expression** `!m_wndStatusBar.Create(this)`
- [L54–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L54-L56) **binary_expression** `!m_wndStatusBar.Create(this) \|\| !m_wndStatusBar.SetIndicators(indicators, sizeof(indicators)/sizeof(UINT))`
- [L55–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L55-L56) **call_expression** `m_wndStatusBar.SetIndicators(indicators, sizeof(indicators)/sizeof(UINT))`
- [L55–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L55-L56) **unary_expression** `!m_wndStatusBar.SetIndicators(indicators, sizeof(indicators)/sizeof(UINT))`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L56) **binary_expression** `sizeof(indicators)/sizeof(UINT)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L56) **sizeof_expression** `sizeof(UINT)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L56) **sizeof_expression** `sizeof(indicators)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L58) **return_statement** `return -1;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L62) **call_expression** `m_wndToolBar.EnableDocking(CBRS_ALIGN_ANY)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L63) **call_expression** `EnableDocking(CBRS_ALIGN_ANY)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L64) **call_expression** `DockControlBar(&m_wndToolBar)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L66) **return_statement** `return 0;`

### ReadWindowPlacement — [L76–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L76-L96)

`static BOOL PASCAL NEAR ReadWindowPlacement(LPWINDOWPLACEMENT pwp)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L78) **call_expression** `AfxGetApp()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L78) **call_expression** `AfxGetApp()->GetProfileString(szSection, szWindowPos)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L78) **init_declarator** `strBuffer = AfxGetApp()->GetProfileString(szSection, szWindowPos)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L79) **call_expression** `strBuffer.IsEmpty()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L79) **if_statement** `if (strBuffer.IsEmpty())`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L80) **return_statement** `return FALSE;`
- [L83–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L83-L88) **call_expression** `_stscanf(strBuffer, szFormat, &wp.flags, &wp.showCmd, &wp.ptMinPosition.x, &wp.ptMinPosition.y, &wp.ptMaxPosition.x, &wp.ptMaxPosition.y, &wp.rcNormalPosition.left, &wp.rcNormalPosition.top, &wp.rcNormalPosition.right, &wp.rcNormalPosition.bottom)`
- [L83–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L83-L88) **init_declarator** `nRead = _stscanf(strBuffer, szFormat, &wp.flags, &wp.showCmd, &wp.ptMinPosition.x, &wp.ptMinPosition.y, &wp.ptMaxPosition.x, &wp.ptMaxPosition.y, &wp.rcNormalPosition.left, &wp.rcNormalPosition.top, &wp.rcNormalPosition.right, &wp.rcNormalPosition.bottom)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L90) **binary_expression** `nRead != 10`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L90) **if_statement** `if (nRead != 10)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L91) **return_statement** `return FALSE;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L93) **assignment_expression** `wp.length = sizeof wp`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L93) **sizeof_expression** `sizeof wp`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L94) **assignment_expression** `*pwp = wp`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L95) **return_statement** `return TRUE;`

### WriteWindowPlacement — [L98–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L98-L110)

`static void PASCAL NEAR WriteWindowPlacement(LPWINDOWPLACEMENT pwp) // write a window placement to settings section of app's ini file`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L101) **binary_expression** `sizeof("<string>")*2`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L101) **binary_expression** `sizeof("<string>")*8`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L101) **binary_expression** `sizeof("<string>")*8 + sizeof("<string>")*2`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L101) **sizeof_expression** `sizeof("<string>")`
- [L103–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L103-L108) **call_expression** `wsprintf(szBuffer, szFormat, pwp->flags, pwp->showCmd, pwp->ptMinPosition.x, pwp->ptMinPosition.y, pwp->ptMaxPosition.x, pwp->ptMaxPosition.y, pwp->rcNormalPosition.left, pwp->rcNormalPosition.top, pwp->rcNormalPosition.right, pwp->rcNormalPosition.bottom)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L109) **call_expression** `AfxGetApp()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L109) **call_expression** `AfxGetApp()->WriteProfileString(szSection, szWindowPos, szBuffer)`

### CMainFrame::InitialShowWindow — [L114–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L114-L126)

`void CMainFrame::InitialShowWindow(UINT nCmdShow)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L117) **call_expression** `ReadWindowPlacement(&wp)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L117) **if_statement** `if (!ReadWindowPlacement(&wp))`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L117) **unary_expression** `!ReadWindowPlacement(&wp)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L119) **call_expression** `ShowWindow(nCmdShow)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L120) **return_statement** `return;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L122) **binary_expression** `nCmdShow != SW_SHOWNORMAL`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L122) **if_statement** `if (nCmdShow != SW_SHOWNORMAL)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L123) **assignment_expression** `wp.showCmd = nCmdShow`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L124) **call_expression** `SetWindowPlacement(&wp)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L125) **call_expression** `ShowWindow(wp.showCmd)`

### CMainFrame::OnClose — [L128–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L128-L143)

`void CMainFrame::OnClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L132) **assignment_expression** `wp.length = sizeof wp`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L132) **sizeof_expression** `sizeof wp`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L133) **call_expression** `GetWindowPlacement(&wp)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L133) **if_statement** `if (GetWindowPlacement(&wp))`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L135) **assignment_expression** `wp.flags = 0`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L136) **call_expression** `IsZoomed()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L136) **if_statement** `if (IsZoomed())`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L137) **assignment_expression** `wp.flags \|= WPF_RESTORETOMAXIMIZED`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L139) **call_expression** `WriteWindowPlacement(&wp)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L142) **call_expression** `CMDIFrameWnd::OnClose()`

### CMainFrame::OnUpdateIMEPane — [L145–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L145-L160)

`void CMainFrame::OnUpdateIMEPane(CCmdUI* pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L148) **call_expression** `GetSafeHwnd()`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L148) **call_expression** `ImmGetContext(GetSafeHwnd())`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L148) **init_declarator** `hIMC = ImmGetContext(GetSafeHwnd())`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L149) **if_statement** `if( hIMC )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L151) **call_expression** `ImmGetConversionStatus(hIMC,&immState,&immSentence)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L151) **if_statement** `if(ImmGetConversionStatus(hIMC,&immState,&immSentence))`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L153) **binary_expression** `immState == IME_CMODE_HANGEUL`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L153) **if_statement** `if(immState == IME_CMODE_HANGEUL)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L154) **call_expression** `_T("<string>")`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L154) **call_expression** `m_wndStatusBar.SetPaneText(1,_T("<string>"))`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L156) **call_expression** `_T("<string>")`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L156) **call_expression** `m_wndStatusBar.SetPaneText(1,_T("<string>"))`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L158) **call_expression** `GetSafeHwnd()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L158) **call_expression** `ImmReleaseContext(GetSafeHwnd(),hIMC)`

## Global, member initializer and inline expression evidence
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L20) **call_expression** `IMPLEMENT_DYNCREATE(CMainFrame, CMDIFrameWnd)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L21) **call_expression** `BEGIN_MESSAGE_MAP(CMainFrame, CMDIFrameWnd)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L23) **call_expression** `ON_WM_CREATE()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L24) **call_expression** `ON_WM_CLOSE()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L25) **call_expression** `ON_UPDATE_COMMAND_UI(ID_IME_MODE, OnUpdateIMEPane)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L27) **call_expression** `END_MESSAGE_MAP()`
- [L29–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L29-L35) **init_declarator** `buttons[] = { // same order as in the bitmap "<string>" ID_FILE_NEW, ID_FILE_OPEN, ID_FILE_SAVE, 0, ID_EDIT_CUT, ID_EDIT_COPY, ID_EDIT_PASTE, 0, ID_FILE_PRINT, ID_APP_ABOUT, }`
- [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L37-L40) **init_declarator** `indicators[] = { 0, ID_IME_MODE, ID_INDICATOR_CAPS, ID_INDICATOR_NUM, ID_INDICATOR_SCRL, }`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L72) **call_expression** `_T("<string>")`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L72) **init_declarator** `szSection[] = _T("<string>")`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L73) **call_expression** `_T("<string>")`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L73) **init_declarator** `szWindowPos[] = _T("<string>")`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L74) **call_expression** `_T("<string>")`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L74) **init_declarator** `szFormat[] = _T("<string>")`

## Call-name cross-reference candidates
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L78), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L109)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L21)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L54)
- [`CreateEx`](../../symbols/8b.md#sym-8b4deb5925b01efde673580e7aeab91c1b7e2ae8): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L47)
- [`DockControlBar`](../../symbols/1f.md#sym-1ffbe462fa161487c04a6d14cd63971fc3382cc6): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L64)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L27)
- [`EnableDocking`](../../symbols/71.md#sym-716ad79cf6fe5bb2a081f4a18d54f3c6126d1182): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L62), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L63)
- [`GetProfileString`](../../symbols/31.md#sym-317c33648c0d60a9d0df5914a0214d93dec7a764): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L78)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L148), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L158)
- [`GetWindowPlacement`](../../symbols/43.md#sym-43323a9f4768830d7fc4c0aafbed04b8861aa7a1): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L133)
- [`IMPLEMENT_DYNCREATE`](../../symbols/84.md#sym-84e042df9ce13fe2986194bc04575c885c2e6d36): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L20)
- [`ImmGetContext`](../../symbols/a7.md#sym-a73328b6913487c9405fc8bd1eb26a724a90de19): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L148)
- [`ImmGetConversionStatus`](../../symbols/9b.md#sym-9b70b5a7b18068c0199ca0c7b9fa01941406b8a4): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L151)
- [`ImmReleaseContext`](../../symbols/4b.md#sym-4bfb09a6385588417b25c6a3e1c76387eb0ea63e): [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L158)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L79)
- [`IsZoomed`](../../symbols/9d.md#sym-9d9e3444108d83e4a13d83fb482a302e647c963e): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L136)
- [`LoadBitmap`](../../symbols/46.md#sym-465434108542a1d0327e1a37490e66ce48e664a8): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L49)
- [`ON_UPDATE_COMMAND_UI`](../../symbols/ee.md#sym-ee91bea0baf2b7137f02e23794bf6ce6473fb635): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L25)
- [`ON_WM_CLOSE`](../../symbols/2f.md#sym-2fa458daf15162f136c8b2e23a56db2b3cedef08): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L24)
- [`ON_WM_CREATE`](../../symbols/13.md#sym-138a1299ee1f03dbc4cb0698068525df6e78f548): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L23)
- [`OnClose`](../../symbols/a5.md#sym-a553070b8038618ecb5814e3862e10548e9e3606): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L142)
- [`OnCreate`](../../symbols/ad.md#sym-ade6c2484f5a2eeeaea5406fc65de147dc40ebb2): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L44)
- [`ReadWindowPlacement`](../../symbols/1a.md#sym-1a2e805835205a07cdc5494324a1d7553d785ae7): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L117)
- [`SetButtons`](../../symbols/2f.md#sym-2f0c7adaf1b04df79929fcc833cca9ebe1d78533): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L50)
- [`SetIndicators`](../../symbols/46.md#sym-46f6f80451f6bad94e0ad664e289b62bd1cd65ba): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L55)
- [`SetPaneText`](../../symbols/cf.md#sym-cf64021a4e814756d405f987661715195c22908a): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L154), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L156)
- [`SetWindowPlacement`](../../symbols/97.md#sym-97e65cf05eb35ae15e356760ccf049f7a1b5fe2f): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L124)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L119), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L125)
- [`WriteProfileString`](../../symbols/f1.md#sym-f1382cc89da51946a3d8d616583f62051032219c): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L109)
- [`WriteWindowPlacement`](../../symbols/0c.md#sym-0c0c94104bfdf10d87252327972f289f278f299c): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L139)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L72), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L73), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L74), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L154), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L156)
- [`_stscanf`](../../symbols/df.md#sym-df3c260dbc2a44cae51a9389817be5f802a5ad6c): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L83)
- [`wsprintf`](../../symbols/59.md#sym-591eca90446581ef22f5639ad9c8a6045cf2645e): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L103)

## Lexical fallback (review macro or parser coverage)
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L145) `void CMainFrame::OnUpdateIMEPane(CCmdUI* pCmdUI)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L155) `else`

## Parser issue locations
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L29) ERROR
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L37) ERROR
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L72) ERROR
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L73) ERROR
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L76) ERROR
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp#L98) ERROR
