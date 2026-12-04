# RanSource/BugTrap/TransferProgressDlg.cpp

Source: [RanSource/BugTrap/TransferProgressDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp)

- Encoding: `utf-8-sig`; lines: 365
- Parsed function definitions: 13; syntax errors: 3
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L16) `resource.h` — relative-exact: [RanSource/BugTrap/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/resource.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L17) `TransferProgressDlg.h` — relative-exact: [RanSource/BugTrap/TransferProgressDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L18) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L19) `BugTrapUI.h` — relative-exact: [RanSource/BugTrap/BugTrapUI.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L20) `StrStream.h` — relative-exact: [RanSource/BugTrap/StrStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrStream.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L21) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)

## Types, fields, declarations, enumerators and macros
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L24-L25) **preproc_def** `#define new DEBUG_NEW`
- [L32–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L32-L33) **preproc_def** `#define IDC_DIALOG_PANE 100`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L35) **declaration** `static HANDLE g_hTransferThread = NULL;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L37) **declaration** `static CTransferThreadParams* g_pTransferThreadParams = NULL;`

## Conditional compilation and directives
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L23) `#ifdef _DEBUG`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L24) `#define new DEBUG_NEW`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L25) `#endif`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L32) `#define IDC_DIALOG_PANE 100`

## Function list
- [L45–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L45-L86) `static BOOL TransferStatusPane_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM /*lParam*/)` → [`TransferStatusPane_OnInitDialog`](../../symbols/b4.md#sym-b48696ed581c35f6dc1fad03cd1b57d1f9369c80)
- [L95–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L95-L106) `static void TransferStatusPane_OnCommand(HWND hwnd, int id, HWND hwndCtl, UINT codeNotify)` → [`TransferStatusPane_OnCommand`](../../symbols/f5.md#sym-f553096dd0d21ae63c583048a9cb8e70ef6ef932)
- [L116–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L116-L125) `static INT_PTR CALLBACK TransferStatusPaneProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`TransferStatusPaneProc`](../../symbols/22.md#sym-227cd4c0fdce4448e2f8ff90d05d258cb2d8fe64)
- [L131–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L131-L136) `static void StartProgressAnimation(HWND hwnd)` → [`StartProgressAnimation`](../../symbols/a4.md#sym-a4e85ee6d6f6879a421035f9bb5998db6bd8b003)
- [L142–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L142-L147) `static void StopProgressAnimation(HWND hwnd)` → [`StopProgressAnimation`](../../symbols/b4.md#sym-b463f68cb0b78a4bf98b3c34ce847367de319fdf)
- [L156–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L156-L170) `static BOOL TransferProgressPane_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM lParam)` → [`TransferProgressPane_OnInitDialog`](../../symbols/5b.md#sym-5bb71f569242a5867e4988e9b8f430dcc0646f49)
- [L176–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L176-L179) `static inline void TransferProgressPane_OnDestroy(HWND hwnd)` → [`TransferProgressPane_OnDestroy`](../../symbols/62.md#sym-62d81acd91b7a01e6b6e3897d0ee7f514481b0c0)
- [L188–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L188-L199) `static void TransferProgressPane_OnCommand(HWND hwnd, int id, HWND hwndCtl, UINT codeNotify)` → [`TransferProgressPane_OnCommand`](../../symbols/b0.md#sym-b0c07b70afb60f3e6bd2dcd953e3d19027e648b2)
- [L209–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L209-L232) `static INT_PTR CALLBACK TransferProgressPaneProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`TransferProgressPaneProc`](../../symbols/1c.md#sym-1c8d0d8ec3c1cf8413d4ccea19d284ce5aff434c)
- [L241–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L241-L260) `static HWND CreateDialogPane(HWND hwndParent, UINT uDialogID, DLGPROC pfnDlgProc, LPARAM lParam = 0)` → [`CreateDialogPane`](../../symbols/ee.md#sym-eeefe36bfb62480025b1bedfa90ea4b540657f2a)
- [L269–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L269-L294) `static BOOL TransferProgressDlg_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM lParam)` → [`TransferProgressDlg_OnInitDialog`](../../symbols/20.md#sym-20b1277387424045f01e8279cd80af78374eb042)
- [L300–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L300-L311) `static void TransferProgressDlg_OnDestroy(HWND hwnd)` → [`TransferProgressDlg_OnDestroy`](../../symbols/ac.md#sym-aca9f7ddc509bb44930ff8a9213a4f9c1aca38f4)
- [L321–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L321-L363) `INT_PTR CALLBACK TransferProgressDlgProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`TransferProgressDlgProc`](../../symbols/c6.md#sym-c66a69563d8565877d07b5608a586786071d522d)

### TransferStatusPane_OnInitDialog — [L45–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L45-L86)

`static BOOL TransferStatusPane_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM /*lParam*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L49) **init_declarator** `Stream(1024)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L53) **call_expression** `g_pTransferThreadParams->GetErrorCode()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L53) **init_declarator** `dwErrorCode = g_pTransferThreadParams->GetErrorCode()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L54) **binary_expression** `dwErrorCode == ERROR_SUCCESS`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L54) **if_statement** `if (dwErrorCode == ERROR_SUCCESS)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L56) **assignment_expression** `hIcon = LoadIcon(NULL, IDI_INFORMATION)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L56) **call_expression** `LoadIcon(NULL, IDI_INFORMATION)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L57) **call_expression** `LoadString(g_hInstance, IDS_STATUS_REPORTSENT, szMessageText, countof(szMessageText))`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L57) **call_expression** `countof(szMessageText)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L58) **binary_expression** `Stream << szMessageText`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L62) **assignment_expression** `hIcon = LoadIcon(NULL, IDI_ERROR)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L62) **call_expression** `LoadIcon(NULL, IDI_ERROR)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L63) **call_expression** `LoadString(g_hInstance, IDS_ERROR_TRANSFERFAILED, szMessageText, countof(szMessageText))`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L63) **call_expression** `countof(szMessageText)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L64) **binary_expression** `Stream << szMessageText`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L64) **binary_expression** `Stream << szMessageText << _T("<string>")`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L64) **call_expression** `_T("<string>")`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L65) **call_expression** `g_pTransferThreadParams->GetErrorMessage()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L65) **init_declarator** `pszErrorMessage = g_pTransferThreadParams->GetErrorMessage()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L66) **binary_expression** `pszErrorMessage == NULL`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L66) **if_statement** `if (pszErrorMessage == NULL)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L69) **call_expression** `LoadString(g_hInstance, IDS_UNDEFINED_ERROR_EX, szErrorMessageTemplate, countof(szErrorMessageTemplate))`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L69) **call_expression** `countof(szErrorMessageTemplate)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L71) **call_expression** `_stprintf_s(szErrorMessage, countof(szErrorMessage), szErrorMessageTemplate, dwErrorCode)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L71) **call_expression** `countof(szErrorMessage)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L72) **assignment_expression** `pszErrorMessage = szErrorMessage`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L74) **binary_expression** `Stream << pszErrorMessage`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L77) **call_expression** `GetDlgItem(hwnd, IDC_STATUSMESSAGE)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L77) **init_declarator** `hwndCtl = GetDlgItem(hwnd, IDC_STATUSMESSAGE)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L78) **call_expression** `SetWindowText(hwndCtl, Stream)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L79) **call_expression** `ShowWindow(hwndCtl, SW_SHOW)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L81) **assignment_expression** `hwndCtl = GetDlgItem(hwnd, IDC_STATUSICON)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L81) **call_expression** `GetDlgItem(hwnd, IDC_STATUSICON)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L82) **call_expression** `Static_SetIcon(hwndCtl, hIcon)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L83) **call_expression** `ShowWindow(hwndCtl, SW_SHOW)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L85) **return_statement** `return TRUE;`

### TransferStatusPane_OnCommand — [L95–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L95-L106)

`static void TransferStatusPane_OnCommand(HWND hwnd, int id, HWND hwndCtl, UINT codeNotify)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L98) **switch_statement** `switch (id)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L100) **case_statement** `case IDCANCEL`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L101) **call_expression** `GetParent(hwnd)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L101) **init_declarator** `hwndParent = GetParent(hwnd)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L102) **binary_expression** `g_pTransferThreadParams->GetErrorCode() == ERROR_SUCCESS`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L102) **call_expression** `g_pTransferThreadParams->GetErrorCode()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L102) **init_declarator** `nResult = g_pTransferThreadParams->GetErrorCode() == ERROR_SUCCESS`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L103) **call_expression** `EndDialog(hwndParent, nResult)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L104) **break_statement** `break;`

### TransferStatusPaneProc — [L116–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L116-L125)

`static INT_PTR CALLBACK TransferStatusPaneProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L118) **switch_statement** `switch (uMsg)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L120) **call_expression** `HANDLE_MSG(hwndDlg, WM_INITDIALOG, TransferStatusPane_OnInitDialog)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L121) **call_expression** `HANDLE_MSG(hwndDlg, WM_COMMAND, TransferStatusPane_OnCommand)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L122) **case_statement** `default`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L123) **return_statement** `return FALSE;`

### StartProgressAnimation — [L131–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L131-L136)

`static void StartProgressAnimation(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L133) **call_expression** `GetDlgItem(hwnd, IDC_UPLOAD_ANIMATION)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L133) **init_declarator** `hwndCtl = GetDlgItem(hwnd, IDC_UPLOAD_ANIMATION)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L134) **call_expression** `Animate_Open(hwndCtl, MAKEINTRESOURCE(IDR_UPLOAD_ANIMATION))`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L134) **call_expression** `MAKEINTRESOURCE(IDR_UPLOAD_ANIMATION)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L135) **call_expression** `Animate_Play(hwndCtl, 0, -1, -1)`

### StopProgressAnimation — [L142–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L142-L147)

`static void StopProgressAnimation(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L144) **call_expression** `GetDlgItem(hwnd, IDC_UPLOAD_ANIMATION)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L144) **init_declarator** `hwndCtl = GetDlgItem(hwnd, IDC_UPLOAD_ANIMATION)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L145) **call_expression** `Animate_Stop(hwndCtl)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L146) **call_expression** `Animate_Close(hwndCtl)`

### TransferProgressPane_OnInitDialog — [L156–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L156-L170)

`static BOOL TransferProgressPane_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L161) **call_expression** `StartProgressAnimation(hwnd)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L162) **assignment_expression** `hwndCtl = GetDlgItem(hwnd, IDC_CONNECTINGTOSERVER_CMARK)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L162) **call_expression** `GetDlgItem(hwnd, IDC_CONNECTINGTOSERVER_CMARK)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L163) **call_expression** `SendMessage(hwndCtl, STM_SETIMAGE, IMAGE_BITMAP, (LPARAM)g_pResManager->m_hCheckMark)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L163) **cast_expression** `(LPARAM)g_pResManager->m_hCheckMark`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L164) **assignment_expression** `hwndCtl = GetDlgItem(hwnd, IDC_SENDINGREPORT_CMARK)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L164) **call_expression** `GetDlgItem(hwnd, IDC_SENDINGREPORT_CMARK)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L165) **call_expression** `SendMessage(hwndCtl, STM_SETIMAGE, IMAGE_BITMAP, (LPARAM)g_pResManager->m_hCheckMark)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L165) **cast_expression** `(LPARAM)g_pResManager->m_hCheckMark`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L166) **assignment_expression** `hwndCtl = GetDlgItem(hwnd, IDC_CHECKINGERRORSTATUS_CMARK)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L166) **call_expression** `GetDlgItem(hwnd, IDC_CHECKINGERRORSTATUS_CMARK)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L167) **call_expression** `SendMessage(hwndCtl, STM_SETIMAGE, IMAGE_BITMAP, (LPARAM)g_pResManager->m_hCheckMark)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L167) **cast_expression** `(LPARAM)g_pResManager->m_hCheckMark`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L169) **return_statement** `return TRUE;`

### TransferProgressPane_OnDestroy — [L176–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L176-L179)

`static inline void TransferProgressPane_OnDestroy(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L178) **call_expression** `StopProgressAnimation(hwnd)`

### TransferProgressPane_OnCommand — [L188–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L188-L199)

`static void TransferProgressPane_OnCommand(HWND hwnd, int id, HWND hwndCtl, UINT codeNotify)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L191) **switch_statement** `switch (id)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L193) **case_statement** `case IDCANCEL`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L194) **binary_expression** `g_hTransferThread != NULL`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L194) **binary_expression** `g_hTransferThread != NULL && g_pTransferThreadParams != NULL`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L194) **binary_expression** `g_pTransferThreadParams != NULL`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L194) **call_expression** `_ASSERTE(g_hTransferThread != NULL && g_pTransferThreadParams != NULL)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L195) **call_expression** `g_pTransferThreadParams->GetCancellationEvent()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L195) **init_declarator** `hCancellationEvent = g_pTransferThreadParams->GetCancellationEvent()`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L196) **call_expression** `SetEvent(hCancellationEvent)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L197) **break_statement** `break;`

### TransferProgressPaneProc — [L209–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L209-L232)

`static INT_PTR CALLBACK TransferProgressPaneProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L212) **switch_statement** `switch (uMsg)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L214) **call_expression** `HANDLE_MSG(hwndDlg, WM_INITDIALOG, TransferProgressPane_OnInitDialog)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L215) **call_expression** `HANDLE_MSG(hwndDlg, WM_COMMAND, TransferProgressPane_OnCommand)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L216) **call_expression** `HANDLE_MSG(hwndDlg, WM_DESTROY, TransferProgressPane_OnDestroy)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L217) **case_statement** `case UM_CONNECTINGTOSERVER`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L218) **assignment_expression** `hwndCtl = GetDlgItem(hwndDlg, IDC_CONNECTINGTOSERVER_CMARK)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L218) **call_expression** `GetDlgItem(hwndDlg, IDC_CONNECTINGTOSERVER_CMARK)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L219) **call_expression** `ShowWindow(hwndCtl, SW_SHOW)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L220) **return_statement** `return TRUE;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L221) **case_statement** `case UM_SENDINGREPORT`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L222) **assignment_expression** `hwndCtl = GetDlgItem(hwndDlg, IDC_SENDINGREPORT_CMARK)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L222) **call_expression** `GetDlgItem(hwndDlg, IDC_SENDINGREPORT_CMARK)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L223) **call_expression** `ShowWindow(hwndCtl, SW_SHOW)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L224) **return_statement** `return TRUE;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L225) **case_statement** `case UM_CHECKINGERRORSTATUS`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L226) **assignment_expression** `hwndCtl = GetDlgItem(hwndDlg, IDC_CHECKINGERRORSTATUS_CMARK)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L226) **call_expression** `GetDlgItem(hwndDlg, IDC_CHECKINGERRORSTATUS_CMARK)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L227) **call_expression** `ShowWindow(hwndCtl, SW_SHOW)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L228) **return_statement** `return TRUE;`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L229) **case_statement** `default`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L230) **return_statement** `return FALSE;`

### CreateDialogPane — [L241–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L241-L260)

`static HWND CreateDialogPane(HWND hwndParent, UINT uDialogID, DLGPROC pfnDlgProc, LPARAM lParam = 0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L243) **call_expression** `CreateDialogParam(g_hInstance, MAKEINTRESOURCE(uDialogID), hwndParent, pfnDlgProc, lParam)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L243) **call_expression** `MAKEINTRESOURCE(uDialogID)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L243) **init_declarator** `hwndPane = CreateDialogParam(g_hInstance, MAKEINTRESOURCE(uDialogID), hwndParent, pfnDlgProc, lParam)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L244) **if_statement** `if (hwndPane)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L246) **call_expression** `SetWindowLong(hwndPane, GWL_ID, IDC_DIALOG_PANE)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L247) **call_expression** `GetWindowLong(hwndPane, GWL_EXSTYLE)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L247) **init_declarator** `dwStyleEx = GetWindowLong(hwndPane, GWL_EXSTYLE)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L248) **binary_expression** `dwStyleEx \| WS_EX_STATICEDGE`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L248) **call_expression** `SetWindowLong(hwndPane, GWL_EXSTYLE, dwStyleEx \| WS_EX_STATICEDGE)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L250) **call_expression** `GetClientRect(hwndParent, &rcClient)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L252) **call_expression** `GetWindowRect(hwndPane, &rcPane)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L253) **binary_expression** `(PPOINT)&rcPane`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L253) **call_expression** `ScreenToClient(hwndParent, (PPOINT)&rcPane)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L254) **binary_expression** `(PPOINT)&rcPane + 1`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L254) **call_expression** `ScreenToClient(hwndParent, (PPOINT)&rcPane + 1)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L254) **cast_expression** `(PPOINT)&rcPane`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L255) **binary_expression** `(rcClient.right - (rcPane.right - rcPane.left)) / 2`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L255) **binary_expression** `rcClient.right - (rcPane.right - rcPane.left)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L255) **binary_expression** `rcPane.right - rcPane.left`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L255) **init_declarator** `x = (rcClient.right - (rcPane.right - rcPane.left)) / 2`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L256) **binary_expression** `(rcClient.bottom - (rcPane.bottom - rcPane.top)) / 2`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L256) **binary_expression** `rcClient.bottom - (rcPane.bottom - rcPane.top)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L256) **binary_expression** `rcPane.bottom - rcPane.top`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L256) **init_declarator** `y = (rcClient.bottom - (rcPane.bottom - rcPane.top)) / 2`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L257) **binary_expression** `SWP_NOACTIVATE \| SWP_NOZORDER`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L257) **binary_expression** `SWP_NOACTIVATE \| SWP_NOZORDER \| SWP_NOSIZE`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L257) **binary_expression** `SWP_NOACTIVATE \| SWP_NOZORDER \| SWP_NOSIZE \| SWP_SHOWWINDOW`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L257) **binary_expression** `SWP_NOACTIVATE \| SWP_NOZORDER \| SWP_NOSIZE \| SWP_SHOWWINDOW \| SWP_FRAMECHANGED`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L257) **call_expression** `SetWindowPos(hwndPane, NULL, x, y, 0, 0, SWP_NOACTIVATE \| SWP_NOZORDER \| SWP_NOSIZE \| SWP_SHOWWINDOW \| SWP_FRAMECHANGED)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L259) **return_statement** `return hwndPane;`

### TransferProgressDlg_OnInitDialog — [L269–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L269-L294)

`static BOOL TransferProgressDlg_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L273) **call_expression** `CenterWindow(hwnd, GetParent(hwnd))`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L273) **call_expression** `GetParent(hwnd)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L275) **call_expression** `CreateDialogPane(hwnd, IDD_TRANSFERPROGRESS_PANE, TransferProgressPaneProc)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L275) **init_declarator** `hwndPane = CreateDialogPane(hwnd, IDD_TRANSFERPROGRESS_PANE, TransferProgressPaneProc)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L276) **binary_expression** `hwndPane == NULL`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L276) **if_statement** `if (hwndPane == NULL)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L277) **goto_statement** `goto error;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L279) **binary_expression** `g_pTransferThreadParams == NULL`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L279) **call_expression** `_ASSERTE(g_pTransferThreadParams == NULL)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L280) **assignment_expression** `g_pTransferThreadParams = new CTransferThreadParams`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L280) **new_expression** `new CTransferThreadParams`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L281) **binary_expression** `g_pTransferThreadParams == NULL`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L281) **if_statement** `if (g_pTransferThreadParams == NULL)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L282) **goto_statement** `goto error;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L283) **call_expression** `g_pTransferThreadParams->SetSinkWnd(hwnd)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L284) **binary_expression** `g_hTransferThread == NULL`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L284) **call_expression** `_ASSERTE(g_hTransferThread == NULL)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L285) **assignment_expression** `g_hTransferThread = StartTransferThread(g_pTransferThreadParams)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L285) **call_expression** `StartTransferThread(g_pTransferThreadParams)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L286) **binary_expression** `g_hTransferThread == NULL`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L286) **if_statement** `if (g_hTransferThread == NULL)`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L287) **goto_statement** `goto error;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L289) **return_statement** `return TRUE;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L292) **call_expression** `EndDialog(hwnd, FALSE)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L293) **return_statement** `return TRUE;`

### TransferProgressDlg_OnDestroy — [L300–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L300-L311)

`static void TransferProgressDlg_OnDestroy(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L304) **binary_expression** `g_hTransferThread != NULL`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L304) **binary_expression** `g_hTransferThread != NULL && g_pTransferThreadParams != NULL`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L304) **binary_expression** `g_pTransferThreadParams != NULL`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L304) **call_expression** `_ASSERTE(g_hTransferThread != NULL && g_pTransferThreadParams != NULL)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L306) **call_expression** `CloseTransferThread(g_hTransferThread)`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L307) **assignment_expression** `g_hTransferThread = NULL`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L309) **delete_expression** `delete g_pTransferThreadParams`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L310) **assignment_expression** `g_pTransferThreadParams = NULL`

### TransferProgressDlgProc — [L321–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L321-L363)

`INT_PTR CALLBACK TransferProgressDlgProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L324) **switch_statement** `switch (uMsg)`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L326) **call_expression** `HANDLE_MSG(hwndDlg, WM_INITDIALOG, TransferProgressDlg_OnInitDialog)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L327) **call_expression** `HANDLE_MSG(hwndDlg, WM_DESTROY, TransferProgressDlg_OnDestroy)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L328) **case_statement** `case WM_COMMAND`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L329) **case_statement** `case UM_CONNECTINGTOSERVER`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L330) **case_statement** `case UM_SENDINGREPORT`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L331) **case_statement** `case UM_CHECKINGERRORSTATUS`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L332) **assignment_expression** `hwndPane = GetDlgItem(hwndDlg, IDC_DIALOG_PANE)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L332) **call_expression** `GetDlgItem(hwndDlg, IDC_DIALOG_PANE)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L333) **if_statement** `if (hwndPane)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L334) **call_expression** `SendMessage(hwndPane, uMsg, wParam, lParam)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L335) **return_statement** `return TRUE;`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L336) **case_statement** `case UM_TRANSFERCOMPLETE`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L337) **assignment_expression** `hwndPane = GetDlgItem(hwndDlg, IDC_DIALOG_PANE)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L337) **call_expression** `GetDlgItem(hwndDlg, IDC_DIALOG_PANE)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L338) **if_statement** `if (hwndPane)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L344) **call_expression** `ShowWindow(hwndPane, SW_HIDE)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L346) **call_expression** `StopProgressAnimation(hwndPane)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L348) **call_expression** `SetWindowLong(hwndPane, GWL_ID, -1)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L350) **assignment_expression** `hwndPane = CreateDialogPane(hwndDlg, IDD_TRANSFERSTATUS_PANE, TransferStatusPaneProc, wParam)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L350) **call_expression** `CreateDialogPane(hwndDlg, IDD_TRANSFERSTATUS_PANE, TransferStatusPaneProc, wParam)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L351) **if_statement** `if (hwndPane)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L353) **call_expression** `SetFocus(hwndPane)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L354) **call_expression** `SendMessage(hwndPane, DM_SETDEFID, IDCANCEL, 0)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L357) **call_expression** `EndDialog(hwndDlg, FALSE)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L359) **return_statement** `return TRUE;`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L360) **case_statement** `default`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L361) **return_statement** `return FALSE;`

## Global, member initializer and inline expression evidence
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L35) **init_declarator** `g_hTransferThread = NULL`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L37) **init_declarator** `* g_pTransferThreadParams = NULL`

## Call-name cross-reference candidates
- [`Animate_Close`](../../symbols/9d.md#sym-9dd0d9c17cc3cb049a71226d0f10fc6cfb615ac3): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L146)
- [`Animate_Open`](../../symbols/7e.md#sym-7e46a2d842501bea6f4fced2ddc740cf35b73e6c): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L134)
- [`Animate_Play`](../../symbols/b3.md#sym-b399c8972bd99d05df4b95fe4e915398f57c8b69): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L135)
- [`Animate_Stop`](../../symbols/f2.md#sym-f25e5638a5c42925eea1a990cbd0ba620134ef86): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L145)
- [`CenterWindow`](../../symbols/7a.md#sym-7a40059b37dc9ec31cee9e9e5d201b4e31f76e54): [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L273)
- [`CloseTransferThread`](../../symbols/a8.md#sym-a8348c15b725f547462eb0dc37cb0865acc33b13): [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L306)
- [`CreateDialogPane`](../../symbols/ee.md#sym-eeefe36bfb62480025b1bedfa90ea4b540657f2a): [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L275), [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L350)
- [`CreateDialogParam`](../../symbols/29.md#sym-29a2f43a2f9fd441eca87a5801606605991fe327): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L243)
- [`EndDialog`](../../symbols/0a.md#sym-0adb058d311b2a6924980f625ef6d8b2ade635be): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L103), [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L292), [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L357)
- [`GetCancellationEvent`](../../symbols/55.md#sym-5549714beb37873e22ffd8f219251fa7b117ef33): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L195)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L250)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L77), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L81), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L133), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L144), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L162), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L164), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L166), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L218), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L222), [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L226), [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L332), [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L337)
- [`GetErrorCode`](../../symbols/b9.md#sym-b9d1a747b8ca0559534892984f58b56850f261fc): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L53), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L102)
- [`GetErrorMessage`](../../symbols/63.md#sym-6310da54b9435d8290eb4434f495bcdf7f30bcd7): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L65)
- [`GetParent`](../../symbols/7f.md#sym-7f3ad117787a4da60ab94bbb28a9a48439a095cf): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L101), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L273)
- [`GetWindowLong`](../../symbols/5a.md#sym-5ada07b40b90c794e7ab5638a6859d763762fb66): [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L247)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L252)
- [`HANDLE_MSG`](../../symbols/02.md#sym-02492e7b56e71f0ac4eb4e193fa3d648ac2ccf58): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L120), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L121), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L214), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L215), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L216), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L326), [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L327)
- [`LoadIcon`](../../symbols/41.md#sym-41a851195f60cc230a8ec1b666636f5fdae0bbf2): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L56), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L62)
- [`LoadString`](../../symbols/ee.md#sym-eebe82bd4a8e023fc8c2c235b6d9cb3a4d82ee4a): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L57), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L63), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L69)
- [`MAKEINTRESOURCE`](../../symbols/cf.md#sym-cf79747fcd49307426393ba78c42e7570e3991e3): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L134), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L243)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L253), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L254)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L163), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L165), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L167), [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L334), [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L354)
- [`SetEvent`](../../symbols/b2.md#sym-b2d00097ba8d8ed696a6a55e721f21ae363f08fc): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L196)
- [`SetFocus`](../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L353)
- [`SetSinkWnd`](../../symbols/c4.md#sym-c49a618bb369dc54e2326e56afef55ddee9f236a): [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L283)
- [`SetWindowLong`](../../symbols/39.md#sym-3925a23c6bc3f89b80e9f8808ac3ba32b7da4e6a): [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L246), [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L248), [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L348)
- [`SetWindowPos`](../../symbols/6a.md#sym-6a363a78b76687678ba719627a0c707cb56d28ac): [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L257)
- [`SetWindowText`](../../symbols/20.md#sym-207e720194a279bde6daaf9a65fffc4fe0aa6eda): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L78)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L79), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L83), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L219), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L223), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L227), [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L344)
- [`StartProgressAnimation`](../../symbols/a4.md#sym-a4e85ee6d6f6879a421035f9bb5998db6bd8b003): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L161)
- [`StartTransferThread`](../../symbols/ff.md#sym-ff989ff7e58496f37bcc820b45379b6f9c072c50): [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L285)
- [`Static_SetIcon`](../../symbols/96.md#sym-96d578d0d65d8bd89108ef27b826b6538cc85d8a): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L82)
- [`StopProgressAnimation`](../../symbols/b4.md#sym-b463f68cb0b78a4bf98b3c34ce847367de319fdf): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L178), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L346)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L194), [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L279), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L284), [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L304)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L64)
- [`_stprintf_s`](../../symbols/89.md#sym-89d7a2f9ab964719c42c4993439fb60abc4ba1a1): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L71)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L57), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L63), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L69), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L71)

## Lexical fallback (review macro or parser coverage)
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L60) `else`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L241) `static HWND CreateDialogPane(HWND hwndParent, UINT uDialogID, DLGPROC pfnDlgProc, LPARAM lParam = 0)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L356) `else`

## Parser issue locations
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L116) ERROR
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L209) ERROR
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp#L321) ERROR
