# RanSource/BugTrap/DescribeErrorDlg.cpp

Source: [RanSource/BugTrap/DescribeErrorDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp)

- Encoding: `utf-8-sig`; lines: 168
- Parsed function definitions: 5; syntax errors: 1
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L16) `resource.h` — relative-exact: [RanSource/BugTrap/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/resource.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L17) `DescribeErrorDlg.h` — relative-exact: [RanSource/BugTrap/DescribeErrorDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L18) `BugTrapUI.h` — relative-exact: [RanSource/BugTrap/BugTrapUI.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L19) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L20) `WaitCursor.h` — relative-exact: [RanSource/BugTrap/WaitCursor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L21) `LayoutManager.h` — relative-exact: [RanSource/BugTrap/LayoutManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L22) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L23) `MemStream.h` — relative-exact: [RanSource/BugTrap/MemStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.h)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L24) `Encoding.h` — relative-exact: [RanSource/BugTrap/Encoding.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.h)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L25) `textFormat.h` — relative-casefold: [RanSource/BugTrap/TextFormat.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h)

## Types, fields, declarations, enumerators and macros
- [L28–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L28-L29) **preproc_def** `#define new DEBUG_NEW`
- [L37–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L37-L42) **declaration** `static LAYOUT_INFO g_arrDescribeErrorLayout[] = { LAYOUT_INFO(IDC_DETAILS, ALIGN_LEFT, ALIGN_TOP, ALIGN_RIGHT, ALIGN_BOTTOM), LAYOUT_INFO(IDOK, ALIGN_RIGHT, ALIGN_BOTTOM, ALIGN_RIGHT, ALIGN_BOTTOM), LAYOUT_INFO(IDCANCEL, ALIGN_RIGHT, ALIGN_BOTTOM, ALIGN_RIGHT, ALIGN_BOTTOM) };`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L45) **declaration** `static CLayoutManager g_LayoutMgr;`

## Conditional compilation and directives
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L27) `#ifdef _DEBUG`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L28) `#define new DEBUG_NEW`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L29) `#endif`

## Function list
- [L54–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L54-L98) `static void DescribeErrorDlg_OnCommand(HWND hwnd, int id, HWND hwndCtl, UINT codeNotify)` → [`DescribeErrorDlg_OnCommand`](../../symbols/c0.md#sym-c0e91789f8c97aa64da153df0d0b1f0225112254)
- [L107–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L107-L122) `static BOOL DescribeErrorDlg_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM lParam)` → [`DescribeErrorDlg_OnInitDialog`](../../symbols/59.md#sym-591e346d9dec96572a982468bf234e92279ce41c)
- [L131–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L131-L135) `static void DescribeErrorDlg_OnSize(HWND hwnd, UINT state, int cx, int cy)` → [`DescribeErrorDlg_OnSize`](../../symbols/b4.md#sym-b4e66727e30f29bd4e620e69fd3c232ee0471777)
- [L142–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L142-L146) `static void DescribeErrorDlg_OnGetMinMaxInfo(HWND hwnd, PMINMAXINFO pMinMaxInfo)` → [`DescribeErrorDlg_OnGetMinMaxInfo`](../../symbols/9e.md#sym-9e1dc3519e137ee3b7e14ac0215f04ed983fcbe1)
- [L156–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L156-L166) `INT_PTR CALLBACK DescribeErrorDlgProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`DescribeErrorDlgProc`](../../symbols/81.md#sym-815a2888cecfd7543864f4efa239a665e1f1ddb1)

### DescribeErrorDlg_OnCommand — [L54–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L54-L98)

`static void DescribeErrorDlg_OnCommand(HWND hwnd, int id, HWND hwndCtl, UINT codeNotify)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L56) **switch_statement** `switch (codeNotify)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L58) **case_statement** `case BN_CLICKED`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L59) **switch_statement** `switch (id)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L61) **case_statement** `case IDOK`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L63) **init_declarator** `wait(true)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L64) **assignment_expression** `hwndCtl = GetDlgItem(hwnd, IDC_DETAILS)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L64) **call_expression** `GetDlgItem(hwnd, IDC_DETAILS)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L65) **binary_expression** `GetWindowTextLength(hwndCtl) + 1`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L65) **call_expression** `GetWindowTextLength(hwndCtl)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L65) **init_declarator** `nTextLength = GetWindowTextLength(hwndCtl) + 1`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L66) **init_declarator** `pszMessage = new TCHAR[nTextLength]`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L66) **new_expression** `new TCHAR[nTextLength]`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L67) **if_statement** `if (! pszMessage)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L67) **unary_expression** `! pszMessage`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L68) **return_statement** `return;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L69) **call_expression** `GetWindowText(hwndCtl, pszMessage, nTextLength)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L70) **if_statement** `if (*pszMessage)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L73) **call_expression** `PathCombine(szFileName, g_szInternalReportFolder, _T("<string>"))`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L73) **call_expression** `_T("<string>")`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L74) **call_expression** `CreateFile(szFileName, GENERIC_WRITE, 0, NULL, CREATE_NEW, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L74) **init_declarator** `hFile = CreateFile(szFileName, GENERIC_WRITE, 0, NULL, CREATE_NEW, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L75) **binary_expression** `hFile != INVALID_HANDLE_VALUE`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L75) **if_statement** `if (hFile != INVALID_HANDLE_VALUE)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L78) **call_expression** `WriteFile(hFile, g_arrUTF8Preamble, sizeof(g_arrUTF8Preamble), &dwWritten, NULL)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L78) **sizeof_expression** `sizeof(g_arrUTF8Preamble)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L80) **init_declarator** `EncStream(&MemStream)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L81) **call_expression** `EncStream.WriteUTF8Bin(pszMessage)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L82) **call_expression** `MemStream.GetLength()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L82) **cast_expression** `(DWORD)MemStream.GetLength()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L82) **init_declarator** `dwMessageLength = (DWORD)MemStream.GetLength()`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L83) **call_expression** `MemStream.GetBuffer()`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L83) **call_expression** `WriteFile(hFile, MemStream.GetBuffer(), dwMessageLength, &dwWritten, NULL)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L84) **call_expression** `CloseHandle(hFile)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L85) **call_expression** `g_pSymEngine->AppendFileToReport(g_szInternalReportFilePath, szFileName)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L88) **delete_expression** `delete[] pszMessage`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L89) **call_expression** `EndDialog(hwnd, TRUE)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L91) **break_statement** `break;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L92) **case_statement** `case IDCANCEL`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L93) **call_expression** `EndDialog(hwnd, FALSE)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L94) **break_statement** `break;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L96) **break_statement** `break;`

### DescribeErrorDlg_OnInitDialog — [L107–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L107-L122)

`static BOOL DescribeErrorDlg_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L111) **binary_expression** `g_pResManager != NULL`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L111) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L112) **if_statement** `if (g_pResManager->m_hBigAppIcon)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L113) **call_expression** `SendMessage(hwnd, WM_SETICON, ICON_BIG, (LPARAM)g_pResManager->m_hBigAppIcon)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L113) **cast_expression** `(LPARAM)g_pResManager->m_hBigAppIcon`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L114) **if_statement** `if (g_pResManager->m_hSmallAppIcon)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L115) **call_expression** `SendMessage(hwnd, WM_SETICON, ICON_SMALL, (LPARAM)g_pResManager->m_hSmallAppIcon)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L115) **cast_expression** `(LPARAM)g_pResManager->m_hSmallAppIcon`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L116) **call_expression** `CenterWindow(hwnd, GetParent(hwnd))`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L116) **call_expression** `GetParent(hwnd)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L117) **call_expression** `countof(g_arrDescribeErrorLayout)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L117) **call_expression** `g_LayoutMgr.InitLayout(hwnd, g_arrDescribeErrorLayout, countof(g_arrDescribeErrorLayout))`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L119) **assignment_expression** `hwndCtl = GetDlgItem(hwnd, IDC_DETAILS)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L119) **call_expression** `GetDlgItem(hwnd, IDC_DETAILS)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L120) **call_expression** `SetFocus(hwndCtl)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L121) **return_statement** `return FALSE;`

### DescribeErrorDlg_OnSize — [L131–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L131-L135)

`static void DescribeErrorDlg_OnSize(HWND hwnd, UINT state, int cx, int cy)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L134) **call_expression** `g_LayoutMgr.ApplyLayout()`

### DescribeErrorDlg_OnGetMinMaxInfo — [L142–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L142-L146)

`static void DescribeErrorDlg_OnGetMinMaxInfo(HWND hwnd, PMINMAXINFO pMinMaxInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L145) **assignment_expression** `pMinMaxInfo->ptMinTrackSize = g_LayoutMgr.GetMinTrackSize()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L145) **call_expression** `g_LayoutMgr.GetMinTrackSize()`

### DescribeErrorDlgProc — [L156–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L156-L166)

`INT_PTR CALLBACK DescribeErrorDlgProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L158) **switch_statement** `switch (uMsg)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L160) **call_expression** `HANDLE_MSG(hwndDlg, WM_INITDIALOG, DescribeErrorDlg_OnInitDialog)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L161) **call_expression** `HANDLE_MSG(hwndDlg, WM_COMMAND, DescribeErrorDlg_OnCommand)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L162) **call_expression** `HANDLE_MSG(hwndDlg, WM_SIZE, DescribeErrorDlg_OnSize)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L163) **call_expression** `HANDLE_MSG(hwndDlg, WM_GETMINMAXINFO, DescribeErrorDlg_OnGetMinMaxInfo)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L164) **case_statement** `default`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L164) **return_statement** `return FALSE;`

## Global, member initializer and inline expression evidence
- [L37–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L37-L42) **init_declarator** `g_arrDescribeErrorLayout[] = { LAYOUT_INFO(IDC_DETAILS, ALIGN_LEFT, ALIGN_TOP, ALIGN_RIGHT, ALIGN_BOTTOM), LAYOUT_INFO(IDOK, ALIGN_RIGHT, ALIGN_BOTTOM, ALIGN_RIGHT, ALIGN_BOTTOM), LAYOUT_INFO(IDCANCEL, ALIGN_RIGHT, ALIGN_BOTTOM, ALIGN_RIGHT, ALIGN_BOTTOM) }`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L39) **call_expression** `LAYOUT_INFO(IDC_DETAILS, ALIGN_LEFT, ALIGN_TOP, ALIGN_RIGHT, ALIGN_BOTTOM)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L40) **call_expression** `LAYOUT_INFO(IDOK, ALIGN_RIGHT, ALIGN_BOTTOM, ALIGN_RIGHT, ALIGN_BOTTOM)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L41) **call_expression** `LAYOUT_INFO(IDCANCEL, ALIGN_RIGHT, ALIGN_BOTTOM, ALIGN_RIGHT, ALIGN_BOTTOM)`

## Call-name cross-reference candidates
- [`AppendFileToReport`](../../symbols/bd.md#sym-bd8026a310e0b1d4cef85430aa80d2e7ef7483f4): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L85)
- [`ApplyLayout`](../../symbols/30.md#sym-3018de8515618dbfcfb106e0f5961bd6aeafb719): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L134)
- [`CenterWindow`](../../symbols/7a.md#sym-7a40059b37dc9ec31cee9e9e5d201b4e31f76e54): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L116)
- [`CloseHandle`](../../symbols/7c.md#sym-7c376981e20d6d653e0df1db5c58fa5d8bb42c5c): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L84)
- [`CreateFile`](../../symbols/8f.md#sym-8f40f57f9492b3e48f797cfcaf50c07df2a5569c): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L74)
- [`EndDialog`](../../symbols/0a.md#sym-0adb058d311b2a6924980f625ef6d8b2ade635be): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L89), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L93)
- [`GetBuffer`](../../symbols/e1.md#sym-e179077f5b191d92bcc76b1b276ac334f3d44b14): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L83)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L64), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L119)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L82)
- [`GetMinTrackSize`](../../symbols/72.md#sym-7264a38f6fb43c5160eea662738bd13e47d5b37a): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L145)
- [`GetParent`](../../symbols/7f.md#sym-7f3ad117787a4da60ab94bbb28a9a48439a095cf): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L116)
- [`GetWindowText`](../../symbols/24.md#sym-24872ad7e1ab9db50d99287bd54f74da9ea3ec1b): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L69)
- [`GetWindowTextLength`](../../symbols/51.md#sym-51edc178c257a4ac061fa9f53a84f1e560f0c5a8): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L65)
- [`HANDLE_MSG`](../../symbols/02.md#sym-02492e7b56e71f0ac4eb4e193fa3d648ac2ccf58): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L160), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L161), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L162), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L163)
- [`InitLayout`](../../symbols/81.md#sym-8113fbd6fbfdf955f955902de7a4f2ddc8e248e6): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L117)
- [`LAYOUT_INFO`](../../symbols/4c.md#sym-4c880214d06ec7fc70d174b7936499c40cf930c9): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L41)
- [`PathCombine`](../../symbols/37.md#sym-371d818be0953c31ee82ca9c27298340da8d0328): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L73)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L113), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L115)
- [`SetFocus`](../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L120)
- [`WriteFile`](../../symbols/94.md#sym-94dee2fafe1d10d5ce6db659eb0c0fcb3d5842be): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L78), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L83)
- [`WriteUTF8Bin`](../../symbols/dc.md#sym-dc5ff8ef8a9da4837cdd7b8a29f03a844da515d8): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L81)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L111)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L73)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L117)

## Parser issue locations
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp#L156) ERROR
