# RanSource/BugTrap/WaitDlg.cpp

Source: [RanSource/BugTrap/WaitDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp)

- Encoding: `utf-8-sig`; lines: 187
- Parsed function definitions: 10; syntax errors: 2
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L16) `resource.h` — relative-exact: [RanSource/BugTrap/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/resource.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L17) `WaitDlg.h` — relative-exact: [RanSource/BugTrap/WaitDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L18) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L19) `ResManager.h` — relative-exact: [RanSource/BugTrap/ResManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ResManager.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L20) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)

## Types, fields, declarations, enumerators and macros
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L23-L24) **preproc_def** `#define new DEBUG_NEW`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L32) **declaration** `BOOL CWaitDialog::m_bDone;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L34) **declaration** `CAnimProgressBar CWaitDialog::m_pbAnim;`

## Conditional compilation and directives
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L22) `#ifdef _DEBUG`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L23) `#define new DEBUG_NEW`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L24) `#endif`

## Function list
- [L36–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L36-L42) `void CWaitDialog::InitVars(void)` → [`InitVars`](../../symbols/e8.md#sym-e85898c23538114de12aeb023964b1c62e9a900e)
- [L50–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L50-L60) `BOOL CWaitDialog::WaitDlg_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM lParam)` → [`WaitDlg_OnInitDialog`](../../symbols/53.md#sym-533e7455727a2d4aebcb9431259c672d3a72b269)
- [L68–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L68-L83) `void CWaitDialog::WaitDlg_OnCommand(HWND hwnd, int id, HWND hwndCtl, UINT codeNotify)` → [`WaitDlg_OnCommand`](../../symbols/9b.md#sym-9bfce79a89d80624ec91f3466545303a6d4f4861)
- [L88–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L88-L93) `void CWaitDialog::WaitDlg_OnDestroy(HWND hwnd)` → [`WaitDlg_OnDestroy`](../../symbols/cc.md#sym-cc33cdf0b47fc6a2185b3ff08a4ad77300da0945)
- [L100–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L100-L105) `UINT CWaitDialog::WaitDlg_OnNCHitTest(HWND hwnd, int x, int y)` → [`WaitDlg_OnNCHitTest`](../../symbols/9c.md#sym-9cefc2eca0a60030cebed8e6e527af1c653758a1)
- [L114–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L114-L124) `INT_PTR CALLBACK CWaitDialog::WaitDlgProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`WaitDlgProc`](../../symbols/d3.md#sym-d3ece1ffc14390d4e72220e9caa5df3c42f586ac)
- [L129–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L129-L133) `CWaitDialog::CWaitDialog(HWND hwndParent)` → [`CWaitDialog`](../../symbols/01.md#sym-01ff206aa99386c2599cf286d3384e0ca379d933)
- [L139–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L139-L161) `UINT CALLBACK CWaitDialog::WaitThreadProc(PVOID pParam)` → [`WaitThreadProc`](../../symbols/d2.md#sym-d29c42bdb5f33410d98be0e6bac92fd4552712bf)
- [L167–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L167-L173) `BOOL CWaitDialog::BeginWait(HWND hwndParent)` → [`BeginWait`](../../symbols/9b.md#sym-9baff1d719422581bb7276ede39b7ddd5d83fa55)
- [L175–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L175-L185) `void CWaitDialog::EndWait(void)` → [`EndWait`](../../symbols/7d.md#sym-7d22546299d731af5c49a087ad99ec6caeed6d25)

### CWaitDialog::InitVars — [L36–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L36-L42)

`void CWaitDialog::InitVars(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L38) **assignment_expression** `m_hThread = NULL`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L39) **assignment_expression** `m_hwndParent = NULL`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L40) **assignment_expression** `m_hwndWait = NULL`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L41) **assignment_expression** `m_bDone = FALSE`

### CWaitDialog::WaitDlg_OnInitDialog — [L50–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L50-L60)

`BOOL CWaitDialog::WaitDlg_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L54) **call_expression** `GetDlgItem(hwnd, IDC_PROGRESS_BAR)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L54) **init_declarator** `hwndCtl = GetDlgItem(hwnd, IDC_PROGRESS_BAR)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L55) **call_expression** `m_pbAnim.Attach(hwndCtl)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L56) **call_expression** `m_pbAnim.SetNumChunks(3)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L57) **call_expression** `m_pbAnim.Play()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L59) **return_statement** `return FALSE;`

### CWaitDialog::WaitDlg_OnCommand — [L68–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L68-L83)

`void CWaitDialog::WaitDlg_OnCommand(HWND hwnd, int id, HWND hwndCtl, UINT codeNotify)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L71) **switch_statement** `switch (id)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L73) **case_statement** `case IDOK`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L74) **case_statement** `case IDCANCEL`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L75) **if_statement** `if (m_bDone)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L79) **call_expression** `DestroyWindow(hwnd)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L81) **break_statement** `break;`

### CWaitDialog::WaitDlg_OnDestroy — [L88–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L88-L93)

`void CWaitDialog::WaitDlg_OnDestroy(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L91) **call_expression** `m_pbAnim.Detach()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L92) **call_expression** `PostQuitMessage(0)`

### CWaitDialog::WaitDlg_OnNCHitTest — [L100–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L100-L105)

`UINT CWaitDialog::WaitDlg_OnNCHitTest(HWND hwnd, int x, int y)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L103) **call_expression** `SetWindowLongPtr(hwnd, DWLP_MSGRESULT, HTCAPTION)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L104) **return_statement** `return TRUE;`

### CWaitDialog::WaitDlgProc — [L114–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L114-L124)

`INT_PTR CALLBACK CWaitDialog::WaitDlgProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L116) **switch_statement** `switch (uMsg)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L118) **call_expression** `HANDLE_MSG(hwndDlg, WM_INITDIALOG, WaitDlg_OnInitDialog)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L119) **call_expression** `HANDLE_MSG(hwndDlg, WM_COMMAND, WaitDlg_OnCommand)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L120) **call_expression** `HANDLE_MSG(hwndDlg, WM_DESTROY, WaitDlg_OnDestroy)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L121) **call_expression** `HANDLE_MSG(hwndDlg, WM_NCHITTEST, WaitDlg_OnNCHitTest)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L122) **case_statement** `default`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L122) **return_statement** `return FALSE;`

### CWaitDialog::CWaitDialog — [L129–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L129-L133)

`CWaitDialog::CWaitDialog(HWND hwndParent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L131) **call_expression** `InitVars()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L132) **call_expression** `BeginWait(hwndParent)`

### CWaitDialog::WaitThreadProc — [L139–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L139-L161)

`UINT CALLBACK CWaitDialog::WaitThreadProc(PVOID pParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L141) **cast_expression** `(CWaitDialog*)pParam`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L141) **init_declarator** `* _this = (CWaitDialog*)pParam`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L142) **binary_expression** `_this != NULL`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L142) **call_expression** `_ASSERT(_this != NULL)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L144) **call_expression** `SetCursor(g_pResManager->m_hWaitCursor)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L144) **init_declarator** `hOldCursor = SetCursor(g_pResManager->m_hWaitCursor)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L146) **assignment_expression** `_this->m_hwndWait = CreateDialog(g_hInstance, MAKEINTRESOURCE(IDD_WAIT_DLG), _this->m_hwndParent, WaitDlgProc)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L146) **call_expression** `CreateDialog(g_hInstance, MAKEINTRESOURCE(IDD_WAIT_DLG), _this->m_hwndParent, WaitDlgProc)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L146) **call_expression** `MAKEINTRESOURCE(IDD_WAIT_DLG)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L147) **binary_expression** `_this->m_hwndWait != NULL`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L147) **if_statement** `if (_this->m_hwndWait != NULL)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L149) **call_expression** `CenterWindow(_this->m_hwndWait, _this->m_hwndParent)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L150) **call_expression** `ShowWindow(_this->m_hwndWait, SW_SHOW)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L151) **call_expression** `UpdateWindow(_this->m_hwndWait)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L154) **call_expression** `GetMessage(&msg, NULL, 0, 0)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L154) **while_statement** `while (GetMessage(&msg, NULL, 0, 0))`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L155) **call_expression** `DispatchMessage(&msg)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L158) **call_expression** `SetCursor(hOldCursor)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L160) **return_statement** `return 0;`

### CWaitDialog::BeginWait — [L167–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L167-L173)

`BOOL CWaitDialog::BeginWait(HWND hwndParent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L169) **binary_expression** `m_hThread == NULL`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L169) **call_expression** `_ASSERT(m_hThread == NULL)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L170) **assignment_expression** `m_hwndParent = hwndParent`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L171) **assignment_expression** `m_hThread = (HANDLE)_beginthreadex(NULL, 0, WaitThreadProc, this, 0, NULL)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L171) **call_expression** `_beginthreadex(NULL, 0, WaitThreadProc, this, 0, NULL)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L171) **cast_expression** `(HANDLE)_beginthreadex(NULL, 0, WaitThreadProc, this, 0, NULL)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L172) **binary_expression** `m_hThread != NULL`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L172) **return_statement** `return (m_hThread != NULL);`

### CWaitDialog::EndWait — [L175–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L175-L185)

`void CWaitDialog::EndWait(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L177) **binary_expression** `m_hThread != NULL`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L177) **if_statement** `if (m_hThread != NULL)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L179) **assignment_expression** `m_bDone = TRUE`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L180) **call_expression** `PostMessage(m_hwndWait, WM_CLOSE, 0, 0)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L181) **call_expression** `WaitForSingleObject(m_hThread, INFINITE)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L182) **call_expression** `CloseHandle(m_hThread)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L184) **call_expression** `InitVars()`

## Call-name cross-reference candidates
- [`Attach`](../../symbols/1a.md#sym-1afff0157ce3602cca97d4aee826ff3bb0a1d284): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L55)
- [`BeginWait`](../../symbols/9b.md#sym-9baff1d719422581bb7276ede39b7ddd5d83fa55): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L132)
- [`CenterWindow`](../../symbols/7a.md#sym-7a40059b37dc9ec31cee9e9e5d201b4e31f76e54): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L149)
- [`CloseHandle`](../../symbols/7c.md#sym-7c376981e20d6d653e0df1db5c58fa5d8bb42c5c): [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L182)
- [`CreateDialog`](../../symbols/88.md#sym-88d564bbbb29d329697dbacf1f87bb022163f1d6): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L146)
- [`DestroyWindow`](../../symbols/8c.md#sym-8c13ab8d1e1e9cb414fd9695011b4351ec1ad441): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L79)
- [`Detach`](../../symbols/3a.md#sym-3a095fef14a405d511c23851e4cbef7c3d327c1e): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L91)
- [`DispatchMessage`](../../symbols/d9.md#sym-d9d8e2727b773797a0b5c68113bdb9d7dbb9f4e6): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L155)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L54)
- [`GetMessage`](../../symbols/62.md#sym-620359d989974d81c5e3e2a854a5fb4831814dfc): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L154)
- [`HANDLE_MSG`](../../symbols/02.md#sym-02492e7b56e71f0ac4eb4e193fa3d648ac2ccf58): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L118), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L119), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L120), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L121)
- [`InitVars`](../../symbols/e8.md#sym-e85898c23538114de12aeb023964b1c62e9a900e): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L131), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L184)
- [`MAKEINTRESOURCE`](../../symbols/cf.md#sym-cf79747fcd49307426393ba78c42e7570e3991e3): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L146)
- [`Play`](../../symbols/5d.md#sym-5d12bd53552cafc41ca6146c04870df2e1574e13): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L57)
- [`PostMessage`](../../symbols/97.md#sym-97a5da78c32cce53487e67066f0527558231a139): [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L180)
- [`PostQuitMessage`](../../symbols/13.md#sym-1334899eda4c2a78471f1e0a7db226f96a64ccb1): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L92)
- [`SetCursor`](../../symbols/f2.md#sym-f25decfd013a6d0b3dba29a72244c591fe21b7f5): [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L144), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L158)
- [`SetNumChunks`](../../symbols/64.md#sym-64a08e435eeec7a9c312637a5901e8ca416cf11c): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L56)
- [`SetWindowLongPtr`](../../symbols/5f.md#sym-5f5b0d6f4765cb539d1bdc20440c8945d9e797f3): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L103)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L150)
- [`UpdateWindow`](../../symbols/fc.md#sym-fc3a718c839e0d06108118f55ce3a92f5f9881dd): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L151)
- [`WaitForSingleObject`](../../symbols/68.md#sym-681e778499375c2fb42da094ca5119ae773c189b): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L181)
- [`_ASSERT`](../../symbols/a6.md#sym-a6fb5bfbe57466617840d618337d309d05bff0d9): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L142), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L169)
- [`_beginthreadex`](../../symbols/03.md#sym-03aaa2c8b77847f666fb410f3091bb87063a8347): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L171)

## Parser issue locations
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L114) ERROR
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp#L139) ERROR
