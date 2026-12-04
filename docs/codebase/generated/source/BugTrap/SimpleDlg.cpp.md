# RanSource/BugTrap/SimpleDlg.cpp

Source: [RanSource/BugTrap/SimpleDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp)

- Encoding: `utf-8-sig`; lines: 224
- Parsed function definitions: 7; syntax errors: 1
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L16) `resource.h` — relative-exact: [RanSource/BugTrap/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/resource.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L17) `SimpleDlg.h` — relative-exact: [RanSource/BugTrap/SimpleDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L18) `BugTrapUI.h` — relative-exact: [RanSource/BugTrap/BugTrapUI.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L19) `AboutDlg.h` — relative-exact: [RanSource/BugTrap/AboutDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AboutDlg.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L20) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)

## Types, fields, declarations, enumerators and macros
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L23-L24) **preproc_def** `#define new DEBUG_NEW`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L32) **declaration** `static HWND g_hwndToolTip = NULL;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L34) **declaration** `static CHyperLink g_hlURL;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L36) **declaration** `static CHyperLink g_hlMailTo;`

## Conditional compilation and directives
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L22) `#ifdef _DEBUG`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L23) `#define new DEBUG_NEW`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L24) `#endif`

## Function list
- [L45–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L45-L64) `static void SimpleDlg_OnCommand(HWND hwnd, int id, HWND hwndCtl, UINT codeNotify)` → [`SimpleDlg_OnCommand`](../../symbols/c3.md#sym-c3ff757c5dc233f8e023ac2c387445c6905dc8d7)
- [L70–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L70-L125) `static void InitControls(HWND hwnd)` → [`InitControls`](../../symbols/5c.md#sym-5c25896d4318dfd8658de8faa728b61d450a9ee5)
- [L134–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L134-L143) `static BOOL SimpleDlg_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM lParam)` → [`SimpleDlg_OnInitDialog`](../../symbols/e3.md#sym-e39fbd1ed87c048785f7bce8d4da813c58658e9f)
- [L153–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L153-L169) `static HBRUSH SimpleDlg_OnCtlColor(HWND hwnd, HDC hdc, HWND hwndChild, int type)` → [`SimpleDlg_OnCtlColor`](../../symbols/e6.md#sym-e6b50469603c317f70f1df13e7a8ef76f3844f35)
- [L175–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L175-L187) `static void SimpleDlg_OnDestroy(HWND hwnd)` → [`SimpleDlg_OnDestroy`](../../symbols/80.md#sym-80ac13aa282454dbc26040f1980603d8cf1977d8)
- [L196–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L196-L201) `void SimpleDlg_OnSysCommand(HWND hwnd, UINT cmd, int x, int y)` → [`SimpleDlg_OnSysCommand`](../../symbols/8c.md#sym-8c992af581e12936c8e25e450a279a41fc2d6a57)
- [L211–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L211-L222) `INT_PTR CALLBACK SimpleDlgProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`SimpleDlgProc`](../../symbols/0a.md#sym-0aca4a8b732bd725c70b8b13e0399ca4ae437d7a)

### SimpleDlg_OnCommand — [L45–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L45-L64)

`static void SimpleDlg_OnCommand(HWND hwnd, int id, HWND hwndCtl, UINT codeNotify)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L49) **switch_statement** `switch (id)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L51) **case_statement** `case IDC_MAILTO`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L52) **call_expression** `MailTempReportEx(hwnd)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L53) **break_statement** `break;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L54) **case_statement** `case IDC_SUBMIT_BUG`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L55) **call_expression** `SubmitTempReport(hwnd)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L56) **break_statement** `break;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L57) **case_statement** `case IDC_MORE`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L58) **call_expression** `EndDialog(hwnd, TRUE)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L59) **break_statement** `break;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L60) **case_statement** `case IDCANCEL`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L61) **call_expression** `EndDialog(hwnd, FALSE)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L62) **break_statement** `break;`

### InitControls — [L70–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L70-L125)

`static void InitControls(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L72) **call_expression** `GetDlgItem(hwnd, IDC_MAILTO)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L72) **init_declarator** `hwndMailTo = GetDlgItem(hwnd, IDC_MAILTO)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L73) **call_expression** `GetDlgItem(hwnd, IDC_SUBMIT_BUG)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L73) **init_declarator** `hwndSubmitBug = GetDlgItem(hwnd, IDC_SUBMIT_BUG)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L74) **call_expression** `GetDlgItem(hwnd, IDC_MORE)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L74) **init_declarator** `hwndMore = GetDlgItem(hwnd, IDC_MORE)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L75) **call_expression** `GetDlgItem(hwnd, IDCANCEL)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L75) **init_declarator** `hwndClose = GetDlgItem(hwnd, IDCANCEL)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L77) **call_expression** `g_hlMailTo.Attach(hwndMailTo)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L78) **binary_expression** `WS_EX_TOOLWINDOW \| WS_EX_TOPMOST`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L78) **binary_expression** `WS_POPUP \| TTS_NOPREFIX`
- [L78–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L78-L80) **assignment_expression** `g_hwndToolTip = CreateWindowEx(WS_EX_TOOLWINDOW \| WS_EX_TOPMOST, TOOLTIPS_CLASS, NULL, WS_POPUP \| TTS_NOPREFIX, CW_USEDEFAULT, CW_USEDEFAULT, CW_USEDEFAULT, CW_USEDEFAULT, hwnd, NULL, g_hInstance, 0l)`
- [L78–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L78-L80) **call_expression** `CreateWindowEx(WS_EX_TOOLWINDOW \| WS_EX_TOPMOST, TOOLTIPS_CLASS, NULL, WS_POPUP \| TTS_NOPREFIX, CW_USEDEFAULT, CW_USEDEFAULT, CW_USEDEFAULT, CW_USEDEFAULT, hwnd, NULL, g_hInstance, 0l)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L81) **if_statement** `if (g_hwndToolTip)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L84) **call_expression** `GetClientRect(hwndClose, &rcCtl)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L85) **binary_expression** `rcCtl.right * 2`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L85) **call_expression** `SendMessage(g_hwndToolTip, TTM_SETMAXTIPWIDTH, 0, rcCtl.right * 2)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L88) **call_expression** `ZeroMemory(&tinfo, sizeof(tinfo))`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L88) **sizeof_expression** `sizeof(tinfo)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L89) **assignment_expression** `tinfo.cbSize = sizeof(tinfo)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L89) **sizeof_expression** `sizeof(tinfo)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L90) **assignment_expression** `tinfo.uFlags = TTF_SUBCLASS \| TTF_IDISHWND`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L90) **binary_expression** `TTF_SUBCLASS \| TTF_IDISHWND`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L91) **assignment_expression** `tinfo.hinst = g_hInstance`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L93) **assignment_expression** `tinfo.uId = (UINT_PTR)hwndMailTo`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L93) **cast_expression** `(UINT_PTR)hwndMailTo`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L94) **assignment_expression** `tinfo.lpszText = (PTSTR)IDS_MAILTO_TIP`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L94) **cast_expression** `(PTSTR)IDS_MAILTO_TIP`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L95) **binary_expression** `(LPARAM)&tinfo`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L95) **call_expression** `SendMessage(g_hwndToolTip, TTM_ADDTOOL, 0, (LPARAM)&tinfo)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L97) **assignment_expression** `tinfo.uId = (UINT_PTR)hwndSubmitBug`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L97) **cast_expression** `(UINT_PTR)hwndSubmitBug`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L98) **assignment_expression** `tinfo.lpszText = (PTSTR)IDS_SUBMIT_BUG_TIP`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L98) **cast_expression** `(PTSTR)IDS_SUBMIT_BUG_TIP`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L99) **binary_expression** `(LPARAM)&tinfo`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L99) **call_expression** `SendMessage(g_hwndToolTip, TTM_ADDTOOL, 0, (LPARAM)&tinfo)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L101) **assignment_expression** `tinfo.uId = (UINT_PTR)hwndMore`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L101) **cast_expression** `(UINT_PTR)hwndMore`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L102) **assignment_expression** `tinfo.lpszText = (PTSTR)IDS_MORE_TIP`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L102) **cast_expression** `(PTSTR)IDS_MORE_TIP`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L103) **binary_expression** `(LPARAM)&tinfo`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L103) **call_expression** `SendMessage(g_hwndToolTip, TTM_ADDTOOL, 0, (LPARAM)&tinfo)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L105) **assignment_expression** `tinfo.uId = (UINT_PTR)hwndClose`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L105) **cast_expression** `(UINT_PTR)hwndClose`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L106) **assignment_expression** `tinfo.lpszText = (PTSTR)IDS_CLOSE_TIP`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L106) **cast_expression** `(PTSTR)IDS_CLOSE_TIP`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L107) **binary_expression** `(LPARAM)&tinfo`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L107) **call_expression** `SendMessage(g_hwndToolTip, TTM_ADDTOOL, 0, (LPARAM)&tinfo)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L110) **binary_expression** `*g_szSupportHost == _T("<string>")`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L110) **binary_expression** `*g_szSupportHost == _T("<string>") \|\| g_nSupportPort == 0`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L110) **binary_expression** `g_nSupportPort == 0`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L110) **call_expression** `_T("<string>")`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L110) **if_statement** `if (*g_szSupportHost == _T("<string>") \|\| g_nSupportPort == 0)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L112) **call_expression** `ShowWindow(hwndMailTo, SW_HIDE)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L113) **binary_expression** `*g_szSupportEMail == _T("<string>")`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L113) **call_expression** `_T("<string>")`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L113) **if_statement** `if (*g_szSupportEMail == _T("<string>"))`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L114) **call_expression** `EnableWindow(hwndSubmitBug, FALSE)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L118) **binary_expression** `*g_szSupportEMail == _T("<string>")`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L118) **call_expression** `_T("<string>")`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L118) **if_statement** `if (*g_szSupportEMail == _T("<string>"))`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L119) **call_expression** `ShowWindow(hwndMailTo, SW_HIDE)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L122) **call_expression** `IsWindowEnabled(hwndSubmitBug)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L122) **conditional_expression** `IsWindowEnabled(hwndSubmitBug) ? hwndSubmitBug : hwndClose`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L122) **init_declarator** `hwndFocus = IsWindowEnabled(hwndSubmitBug) ? hwndSubmitBug : hwndClose`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L123) **call_expression** `SetFocus(hwndFocus)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L124) **call_expression** `GetDlgCtrlID(hwndFocus)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L124) **call_expression** `SendMessage(hwnd, DM_SETDEFID, GetDlgCtrlID(hwndFocus), 0l)`

### SimpleDlg_OnInitDialog — [L134–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L134-L143)

`static BOOL SimpleDlg_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L138) **call_expression** `InitControls(hwnd)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L139) **call_expression** `InitIntro(hwnd, g_hlURL)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L140) **call_expression** `InitAbout(hwnd)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L142) **return_statement** `return FALSE;`

### SimpleDlg_OnCtlColor — [L153–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L153-L169)

`static HBRUSH SimpleDlg_OnCtlColor(HWND hwnd, HDC hdc, HWND hwndChild, int type)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L156) **binary_expression** `type == CTLCOLOR_STATIC`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L156) **if_statement** `if (type == CTLCOLOR_STATIC)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L158) **call_expression** `GetDlgCtrlID(hwndChild)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L158) **init_declarator** `nChildID = GetDlgCtrlID(hwndChild)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L159) **binary_expression** `nChildID == IDC_INTRO_BKGND`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L159) **if_statement** `if (nChildID == IDC_INTRO_BKGND \|\| nChildID == IDC_INTRO1 \|\| nChildID == IDC_INTRO2)`
- [L159–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L159-L160) **binary_expression** `nChildID == IDC_INTRO_BKGND \|\| nChildID == IDC_INTRO1`
- [L159–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L159-L161) **binary_expression** `nChildID == IDC_INTRO_BKGND \|\| nChildID == IDC_INTRO1 \|\| nChildID == IDC_INTRO2`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L160) **binary_expression** `nChildID == IDC_INTRO1`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L161) **binary_expression** `nChildID == IDC_INTRO2`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L163) **binary_expression** `g_pResManager != NULL`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L163) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L164) **call_expression** `GetSysColor(COLOR_WINDOW)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L164) **call_expression** `SetBkColor(hdc, GetSysColor(COLOR_WINDOW))`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L165) **return_statement** `return g_pResManager->m_hbrWindowBrush;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L168) **return_statement** `return NULL;`

### SimpleDlg_OnDestroy — [L175–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L175-L187)

`static void SimpleDlg_OnDestroy(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L179) **call_expression** `g_hlURL.Detach()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L180) **call_expression** `g_hlMailTo.Detach()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L182) **if_statement** `if (g_hwndToolTip)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L184) **call_expression** `DestroyWindow(g_hwndToolTip)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L185) **assignment_expression** `g_hwndToolTip = NULL`

### SimpleDlg_OnSysCommand — [L196–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L196-L201)

`void SimpleDlg_OnSysCommand(HWND hwnd, UINT cmd, int x, int y)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L199) **binary_expression** `(cmd & 0xFFF0) == IDM_ABOUTBOX`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L199) **binary_expression** `cmd & 0xFFF0`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L199) **if_statement** `if ((cmd & 0xFFF0) == IDM_ABOUTBOX)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L200) **call_expression** `DialogBox(g_hInstance, MAKEINTRESOURCE(IDD_ABOUT_BUGTRAP_DLG), hwnd, AboutDlgProc)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L200) **call_expression** `MAKEINTRESOURCE(IDD_ABOUT_BUGTRAP_DLG)`

### SimpleDlgProc — [L211–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L211-L222)

`INT_PTR CALLBACK SimpleDlgProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L213) **switch_statement** `switch (uMsg)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L215) **call_expression** `HANDLE_MSG(hwndDlg, WM_INITDIALOG, SimpleDlg_OnInitDialog)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L216) **call_expression** `HANDLE_MSG(hwndDlg, WM_COMMAND, SimpleDlg_OnCommand)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L217) **call_expression** `HANDLE_MSG(hwndDlg, WM_SYSCOMMAND, SimpleDlg_OnSysCommand)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L218) **call_expression** `HANDLE_MSG(hwndDlg, WM_CTLCOLORSTATIC, SimpleDlg_OnCtlColor)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L219) **call_expression** `HANDLE_MSG(hwndDlg, WM_DESTROY, SimpleDlg_OnDestroy)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L220) **case_statement** `default`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L220) **return_statement** `return FALSE;`

## Global, member initializer and inline expression evidence
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L32) **init_declarator** `g_hwndToolTip = NULL`

## Call-name cross-reference candidates
- [`Attach`](../../symbols/1a.md#sym-1afff0157ce3602cca97d4aee826ff3bb0a1d284): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L77)
- [`CreateWindowEx`](../../symbols/09.md#sym-090e193f96a21fa576e9212cc4107e7ace6c14e6): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L78)
- [`DestroyWindow`](../../symbols/8c.md#sym-8c13ab8d1e1e9cb414fd9695011b4351ec1ad441): [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L184)
- [`Detach`](../../symbols/3a.md#sym-3a095fef14a405d511c23851e4cbef7c3d327c1e): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L179), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L180)
- [`DialogBox`](../../symbols/62.md#sym-62f49108255cda60558e159ac9738e1d6d6c9c8a): [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L200)
- [`EnableWindow`](../../symbols/55.md#sym-550c96802aa821d7166db79f525ffe6435e6ce7a): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L114)
- [`EndDialog`](../../symbols/0a.md#sym-0adb058d311b2a6924980f625ef6d8b2ade635be): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L58), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L61)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L84)
- [`GetDlgCtrlID`](../../symbols/90.md#sym-90560121e7ea663c3c1acd7f94ff0031e314d00b): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L124), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L158)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L72), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L73), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L74), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L75)
- [`GetSysColor`](../../symbols/08.md#sym-086c0232928f6ffe608babae68f89709b3d1ea2c): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L164)
- [`HANDLE_MSG`](../../symbols/02.md#sym-02492e7b56e71f0ac4eb4e193fa3d648ac2ccf58): [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L215), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L216), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L217), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L218), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L219)
- [`InitAbout`](../../symbols/0a.md#sym-0a0fdd8e156c7ff150365e24690e12d8ba00da7e): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L140)
- [`InitControls`](../../symbols/5c.md#sym-5c25896d4318dfd8658de8faa728b61d450a9ee5): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L138)
- [`InitIntro`](../../symbols/01.md#sym-014b5c8dfd2aee5ba63f23fdd2565b02d8b38745): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L139)
- [`IsWindowEnabled`](../../symbols/26.md#sym-262ac5b85b100404f6912a8eedaa9d1576b05920): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L122)
- [`MAKEINTRESOURCE`](../../symbols/cf.md#sym-cf79747fcd49307426393ba78c42e7570e3991e3): [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L200)
- [`MailTempReportEx`](../../symbols/b3.md#sym-b3dff9783c6cbffe6fb85f67b14124a471ec21b4): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L52)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L85), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L95), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L99), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L103), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L107), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L124)
- [`SetBkColor`](../../symbols/42.md#sym-42b976a949fae98600db82db15f7122f898efa2d): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L164)
- [`SetFocus`](../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L123)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L112), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L119)
- [`SubmitTempReport`](../../symbols/31.md#sym-3174b6d85c894c99c38066cc05d744f919e08a97): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L55)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L88)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L163)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L110), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L113), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L118)

## Lexical fallback (review macro or parser coverage)
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L116) `else`

## Parser issue locations
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp#L211) ERROR
