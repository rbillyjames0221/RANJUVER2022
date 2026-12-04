# RanSource/EditorQuest/SheetWithTab.cpp

Source: [RanSource/EditorQuest/SheetWithTab.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp)

- Encoding: `utf-8-sig`; lines: 277
- Parsed function definitions: 11; syntax errors: 0
- Project membership: [RanSource/EditorQuest/EditorQuest.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/EditorQuest.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L2) `resource.h` — relative-exact: [RanSource/EditorQuest/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/resource.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L4) `SheetWithTab.h` — relative-exact: [RanSource/EditorQuest/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L5) `EditorQuest.h` — relative-exact: [RanSource/EditorQuest/EditorQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/EditorQuest.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L7) `EditorQuestDlg.h` — relative-exact: [RanSource/EditorQuest/EditorQuestDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/EditorQuestDlg.h)

## Types, fields, declarations, enumerators and macros
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L12-L13) **preproc_def** `#define new DEBUG_NEW`
- [L15–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L15-L20) **declaration** `CString g_strEditSheet[EDITSHEET] = { "<string>", "<string>", "<string>", };`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L58) **declaration** `static int module_piButtons[] = { IDOK, IDCANCEL, ID_APPLY_NOW, IDHELP };`

## Conditional compilation and directives
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L11) `#ifdef _DEBUG`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L12) `#define new DEBUG_NEW`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L13) `#endif`

## Function list
- [L27–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L27-L51) `CsheetWithTab::CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd) : CPropertySheet("<string>", pParentWnd), m_bNoTabs(FALSE), m_pWndParent(NULL), m_iDistanceFromTop(0), m_PageQuestTree ( logfont ), m_PageQuestBasic ( logfont ), m_PageQuestStep ( logfont ), m_pFont ( NULL )` → [`CsheetWithTab`](../../symbols/09.md#sym-09d979eea7ff16e5f49e35078e8995689a854649)
- [L53–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L53-L56) `CsheetWithTab::~CsheetWithTab()` → [`~CsheetWithTab`](../../symbols/98.md#sym-9874710363e6c25b0518b466803986c965f7009c)
- [L60–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L60-L113) `BOOL CsheetWithTab::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L121–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L121-L133) `HBRUSH CsheetWithTab::CtlColor(CDC* pDc, UINT uCtlColor)` → [`CtlColor`](../../symbols/aa.md#sym-aa4fa136c9f5f35188ac053860bf167650368a20)
- [L135–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L135-L147) `BOOL CsheetWithTab::PreTranslateMessage(MSG* pMsg)` → [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746)
- [L149–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L149-L220) `void CsheetWithTab::ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag)` → [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046)
- [L222–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L222-L226) `void CsheetWithTab::ActiveQuestTreePage ()` → [`ActiveQuestTreePage`](../../symbols/3e.md#sym-3eea4a1e6f6f5e8f02afa5d416ff7656e21a984a)
- [L228–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L228-L232) `void CsheetWithTab::ActiveQuestBasicPage ( int CurPage, PQUESTNODE pQuestNode )` → [`ActiveQuestBasicPage`](../../symbols/d1.md#sym-d1e3fb2dbb733e26df206848fc235ba20f6fb9b2)
- [L234–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L234-L238) `void CsheetWithTab::ActiveQuestStepPage ( int CurPage, PQUESTNODE pQuestNode )` → [`ActiveQuestStepPage`](../../symbols/95.md#sym-95326a5e3c56dda6c7d1adb41f5a3f0a7234e708)
- [L240–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L240-L244) `void CsheetWithTab::UpdateQuestTreePage ()` → [`UpdateQuestTreePage`](../../symbols/81.md#sym-819548bec84aec11aa4c4ce5ca79c5a92f33b179)
- [L246–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L246-L277) `void CsheetWithTab::ClassConvert ()` → [`ClassConvert`](../../symbols/76.md#sym-761da54c88faa5f8abbc4f49a2909c936314dd42)

### CsheetWithTab::CsheetWithTab — [L27–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L27-L51)

`CsheetWithTab::CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd) : CPropertySheet("<string>", pParentWnd), m_bNoTabs(FALSE), m_pWndParent(NULL), m_iDistanceFromTop(0), m_PageQuestTree ( logfont ), m_PageQuestBasic ( logfont ), m_PageQuestStep ( logfont ), m_pFont ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L37) **assignment_expression** `m_pWndParent = pParentWnd`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L38) **assignment_expression** `m_Rect = rect`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L39) **assignment_expression** `m_bNoTabs = TRUE`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L40) **assignment_expression** `m_bStacked = FALSE`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L42) **call_expression** `m_PageQuestTree.SetSheetTab ( this )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L43) **call_expression** `m_PageQuestBasic.SetSheetTab ( this )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L44) **call_expression** `m_PageQuestStep.SetSheetTab ( this )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L45) **call_expression** `AddPage( &m_PageQuestTree )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L46) **call_expression** `AddPage( &m_PageQuestBasic )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L47) **call_expression** `AddPage( &m_PageQuestStep )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L49) **assignment_expression** `m_pFont = new CFont()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L49) **new_expression** `new CFont()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L50) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CsheetWithTab::~CsheetWithTab — [L53–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L53-L56)

`CsheetWithTab::~CsheetWithTab()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L55) **call_expression** `SAFE_DELETE( m_pFont )`

### CsheetWithTab::OnInitDialog — [L60–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L60-L113)

`BOOL CsheetWithTab::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L65) **call_expression** `ChangeDialogFont( this, m_pFont, CDF_NONE )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L67) **if_statement** `if( m_Rect.right )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L69) **assignment_expression** `hTabWnd = (HWND)::GetDlgItem(m_hWnd, AFX_IDC_TAB_CONTROL)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L69) **call_expression** `::GetDlgItem(m_hWnd, AFX_IDC_TAB_CONTROL)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L69) **cast_expression** `(HWND)::GetDlgItem(m_hWnd, AFX_IDC_TAB_CONTROL)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L70) **binary_expression** `hTabWnd != NULL`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L70) **call_expression** `ASSERT(hTabWnd != NULL)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L71) **call_expression** `::GetWindowRect(hTabWnd, &rectTabCtrl)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L72) **call_expression** `ScreenToClient(rectTabCtrl)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L74) **binary_expression** `!m_bNoTabs && rectTabCtrl.right > (m_Rect.Width() - 3)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L74) **binary_expression** `m_Rect.Width() - 3`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L74) **binary_expression** `rectTabCtrl.right > (m_Rect.Width() - 3)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L74) **call_expression** `m_Rect.Width()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L74) **if_statement** `if( !m_bNoTabs && rectTabCtrl.right > (m_Rect.Width() - 3) )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L74) **unary_expression** `!m_bNoTabs`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L76) **assignment_expression** `rectTabCtrl.right = m_Rect.Width() - 3`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L76) **binary_expression** `m_Rect.Width() - 3`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L76) **call_expression** `m_Rect.Width()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L79) **assignment_expression** `rectTabCtrl.bottom = 32`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L81) **call_expression** `::MoveWindow( hTabWnd, 0, m_iDistanceFromTop, rectTabCtrl.Width(), rectTabCtrl.bottom, TRUE )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L81) **call_expression** `rectTabCtrl.Width()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L82) **call_expression** `Default()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L82) **cast_expression** `(BOOL)Default()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L82) **init_declarator** `bResult = (BOOL)Default()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L84) **if_statement** `if( m_bNoTabs )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L86) **call_expression** `::ShowWindow(hTabWnd, SW_HIDE)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L87) **call_expression** `::EnableWindow(hTabWnd, FALSE)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L90) **if_statement** `if (!m_bStacked)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L90) **unary_expression** `!m_bStacked`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L92) **assignment_expression** `hTabWnd = (HWND)SendMessage(PSM_GETTABCONTROL)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L92) **call_expression** `SendMessage(PSM_GETTABCONTROL)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L92) **cast_expression** `(HWND)SendMessage(PSM_GETTABCONTROL)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L93) **binary_expression** `hTabWnd != NULL`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L93) **if_statement** `if (hTabWnd != NULL)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L95) **call_expression** `CWnd::ModifyStyle(hTabWnd, TCS_MULTILINE, TCS_SINGLELINE, 0)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L99) **binary_expression** `i < 4`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L99) **for_statement** `for (int i = 0; i < 4; i++)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L99) **init_declarator** `i = 0`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L99) **update_expression** `i++`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L101) **call_expression** `::GetDlgItem(m_hWnd, module_piButtons[i])`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L101) **init_declarator** `hWnd = ::GetDlgItem(m_hWnd, module_piButtons[i])`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L102) **binary_expression** `hWnd != NULL`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L102) **if_statement** `if (hWnd != NULL)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L104) **call_expression** `::ShowWindow(hWnd, SW_HIDE)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L105) **call_expression** `::EnableWindow(hWnd, FALSE)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L109) **call_expression** `MoveWindow( m_Rect.left, m_Rect.top, m_Rect.right, m_Rect.bottom /*- cyDiff*/ )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L110) **return_statement** `return bResult;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L112) **call_expression** `CPropertySheet::OnInitDialog()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L112) **return_statement** `return CPropertySheet::OnInitDialog();`

### CsheetWithTab::CtlColor — [L121–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L121-L133)

`HBRUSH CsheetWithTab::CtlColor(CDC* pDc, UINT uCtlColor)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L126) **assignment_expression** `pwndParent = GetParent()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L126) **call_expression** `GetParent()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L127) **call_expression** `ASSERT( pwndParent->IsKindOf( RUNTIME_CLASS( CWnd ) ) )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L127) **call_expression** `RUNTIME_CLASS( CWnd )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L127) **call_expression** `pwndParent->IsKindOf( RUNTIME_CLASS( CWnd ) )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L128) **assignment_expression** `pdcParent = pwndParent->GetDC()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L128) **call_expression** `pwndParent->GetDC()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L129) **assignment_expression** `color = pdcParent->GetBkColor()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L129) **call_expression** `pdcParent->GetBkColor()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L130) **call_expression** `pwndParent->ReleaseDC( pdcParent )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L132) **cast_expression** `(HBRUSH)brush`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L132) **return_statement** `return (HBRUSH)brush;`

### CsheetWithTab::PreTranslateMessage — [L135–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L135-L147)

`BOOL CsheetWithTab::PreTranslateMessage(MSG* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L137) **switch_statement** `switch ( pMsg->message )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L139) **case_statement** `case WM_KEYDOWN`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L141) **binary_expression** `pMsg->wParam == VK_ESCAPE`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L141) **if_statement** `if ( pMsg->wParam == VK_ESCAPE )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L144) **break_statement** `break;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L146) **call_expression** `CPropertySheet::PreTranslateMessage(pMsg)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L146) **return_statement** `return CPropertySheet::PreTranslateMessage(pMsg);`

### CsheetWithTab::ChangeDialogFont — [L149–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L149-L220)

`void CsheetWithTab::ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L153) **call_expression** `pWnd->GetDC()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L153) **init_declarator** `* pDC = pWnd->GetDC()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L154) **call_expression** `pDC->SelectObject(pWnd->GetFont())`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L154) **call_expression** `pWnd->GetFont()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L154) **init_declarator** `* pSavedFont = pDC->SelectObject(pWnd->GetFont())`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L155) **call_expression** `pDC->GetTextMetrics(&tmOld)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L156) **call_expression** `pDC->SelectObject(pFont)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L157) **call_expression** `pDC->GetTextMetrics(&tmNew)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L158) **call_expression** `pDC->SelectObject(pSavedFont)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L159) **call_expression** `pWnd->ReleaseDC(pDC)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L162) **call_expression** `pWnd->GetWindowRect(windowRect)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L163) **call_expression** `pWnd->GetClientRect(clientRect)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L164) **binary_expression** `(double)(m_Rect.bottom-m_Rect.top) / clientRect.bottom`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L164) **binary_expression** `m_Rect.bottom-m_Rect.top`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L164) **cast_expression** `(double)(m_Rect.bottom-m_Rect.top)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L164) **init_declarator** `fHeigth = (double)(m_Rect.bottom-m_Rect.top) / clientRect.bottom`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L165) **binary_expression** `(double) (m_Rect.right-m_Rect.left) / clientRect.right`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L165) **binary_expression** `m_Rect.right-m_Rect.left`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L165) **cast_expression** `(double) (m_Rect.right-m_Rect.left)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L165) **init_declarator** `fWidth = (double) (m_Rect.right-m_Rect.left) / clientRect.right`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L167) **binary_expression** `nFlag != CDF_NONE`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L167) **if_statement** `if (nFlag != CDF_NONE)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L169) **binary_expression** `windowRect.Width() - clientRect.Width()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L169) **call_expression** `clientRect.Width()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L169) **call_expression** `windowRect.Width()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L169) **init_declarator** `xDiff = windowRect.Width() - clientRect.Width()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L170) **binary_expression** `windowRect.Height() - clientRect.Height()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L170) **call_expression** `clientRect.Height()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L170) **call_expression** `windowRect.Height()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L170) **init_declarator** `yDiff = windowRect.Height() - clientRect.Height()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L172) **assignment_expression** `newClientRect.left = newClientRect.top = 0`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L172) **assignment_expression** `newClientRect.top = 0`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L173) **assignment_expression** `newClientRect.right = LONG(clientRect.right * fWidth)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L173) **binary_expression** `clientRect.right * fWidth`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L173) **call_expression** `LONG(clientRect.right * fWidth)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L174) **assignment_expression** `newClientRect.bottom = LONG(clientRect.bottom * fHeigth)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L174) **binary_expression** `clientRect.bottom * fHeigth`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L174) **call_expression** `LONG(clientRect.bottom * fHeigth)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L176) **binary_expression** `nFlag == CDF_TOPLEFT`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L176) **if_statement** `if (nFlag == CDF_TOPLEFT)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L178) **assignment_expression** `newWindowRect.left = windowRect.left`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L179) **assignment_expression** `newWindowRect.top = windowRect.top`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L180) **assignment_expression** `newWindowRect.right = windowRect.left + newClientRect.right + xDiff`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L180) **binary_expression** `windowRect.left + newClientRect.right`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L180) **binary_expression** `windowRect.left + newClientRect.right + xDiff`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L181) **assignment_expression** `newWindowRect.bottom = windowRect.top + newClientRect.bottom + yDiff`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L181) **binary_expression** `windowRect.top + newClientRect.bottom`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L181) **binary_expression** `windowRect.top + newClientRect.bottom + yDiff`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L182) **binary_expression** `nFlag == CDF_CENTER`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L182) **if_statement** `if (nFlag == CDF_CENTER)`
- [L183–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L183-L184) **assignment_expression** `newWindowRect.left = windowRect.left - (newClientRect.right - clientRect.right)/2`
- [L183–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L183-L184) **binary_expression** `windowRect.left - (newClientRect.right - clientRect.right)/2`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L184) **binary_expression** `(newClientRect.right - clientRect.right)/2`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L184) **binary_expression** `newClientRect.right - clientRect.right`
- [L185–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L185-L186) **assignment_expression** `newWindowRect.top = windowRect.top - (newClientRect.bottom - clientRect.bottom)/2`
- [L185–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L185-L186) **binary_expression** `windowRect.top - (newClientRect.bottom - clientRect.bottom)/2`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L186) **binary_expression** `(newClientRect.bottom - clientRect.bottom)/2`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L186) **binary_expression** `newClientRect.bottom - clientRect.bottom`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L187) **assignment_expression** `newWindowRect.right = newWindowRect.left + newClientRect.right + xDiff`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L187) **binary_expression** `newWindowRect.left + newClientRect.right`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L187) **binary_expression** `newWindowRect.left + newClientRect.right + xDiff`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L188) **assignment_expression** `newWindowRect.bottom = newWindowRect.top + newClientRect.bottom + yDiff`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L188) **binary_expression** `newWindowRect.top + newClientRect.bottom`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L188) **binary_expression** `newWindowRect.top + newClientRect.bottom + yDiff`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L190) **call_expression** `pWnd->MoveWindow(newWindowRect)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L193) **call_expression** `pWnd->SetFont(pFont)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L195) **call_expression** `pWnd->GetWindow(GW_CHILD)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L195) **init_declarator** `* pChildWnd = pWnd->GetWindow(GW_CHILD)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L196) **while_statement** `while (pChildWnd)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L198) **call_expression** `pChildWnd->SetFont(pFont)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L199) **call_expression** `pChildWnd->GetWindowRect(windowRect)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L202) **call_expression** `::GetClassName(pChildWnd->m_hWnd, strClass.GetBufferSetLength(32), 31)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L202) **call_expression** `strClass.GetBufferSetLength(32)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L203) **call_expression** `strClass.MakeUpper()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L204) **binary_expression** `strClass==_T("<string>")`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L204) **call_expression** `_T("<string>")`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L204) **if_statement** `if(strClass==_T("<string>"))`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L207) **binary_expression** `(LPARAM) &rect`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L207) **call_expression** `pChildWnd->SendMessage(CB_GETDROPPEDCONTROLRECT,0,(LPARAM) &rect)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L208) **assignment_expression** `windowRect.right = rect.right`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L209) **assignment_expression** `windowRect.bottom = rect.bottom`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L212) **call_expression** `pWnd->ScreenToClient(windowRect)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L213) **assignment_expression** `windowRect.left = LONG(windowRect.left * fWidth)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L213) **binary_expression** `windowRect.left * fWidth`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L213) **call_expression** `LONG(windowRect.left * fWidth)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L214) **assignment_expression** `windowRect.right = LONG(windowRect.right * fWidth)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L214) **binary_expression** `windowRect.right * fWidth`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L214) **call_expression** `LONG(windowRect.right * fWidth)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L215) **assignment_expression** `windowRect.top = LONG(windowRect.top * fHeigth)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L215) **binary_expression** `windowRect.top * fHeigth`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L215) **call_expression** `LONG(windowRect.top * fHeigth)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L216) **assignment_expression** `windowRect.bottom = LONG(windowRect.bottom *fHeigth)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L216) **binary_expression** `windowRect.bottom *fHeigth`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L216) **call_expression** `LONG(windowRect.bottom *fHeigth)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L217) **call_expression** `pChildWnd->MoveWindow(windowRect)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L218) **assignment_expression** `pChildWnd = pChildWnd->GetWindow(GW_HWNDNEXT)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L218) **call_expression** `pChildWnd->GetWindow(GW_HWNDNEXT)`

### CsheetWithTab::ActiveQuestTreePage — [L222–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L222-L226)

`void CsheetWithTab::ActiveQuestTreePage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L224) **call_expression** `m_PageQuestTree.UpdateName()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L225) **call_expression** `SetActivePage ( QUEST_TREE_PAGE )`

### CsheetWithTab::ActiveQuestBasicPage — [L228–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L228-L232)

`void CsheetWithTab::ActiveQuestBasicPage ( int CurPage, PQUESTNODE pQuestNode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L230) **call_expression** `m_PageQuestBasic.QuestSet( pQuestNode )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L231) **call_expression** `SetActivePage ( QUEST_BASIC_PAGE )`

### CsheetWithTab::ActiveQuestStepPage — [L234–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L234-L238)

`void CsheetWithTab::ActiveQuestStepPage ( int CurPage, PQUESTNODE pQuestNode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L236) **call_expression** `m_PageQuestStep.QuestSet( pQuestNode )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L237) **call_expression** `SetActivePage ( QUEST_STEP_PAGE )`

### CsheetWithTab::UpdateQuestTreePage — [L240–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L240-L244)

`void CsheetWithTab::UpdateQuestTreePage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L242) **call_expression** `SetActivePage ( QUEST_TREE_PAGE )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L243) **call_expression** `m_PageQuestTree.UpdateTree()`

### CsheetWithTab::ClassConvert — [L246–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L246-L277)

`void CsheetWithTab::ClassConvert ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L250) **call_expression** `GLQuestMan::GetInstance()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L250) **call_expression** `GLQuestMan::GetInstance().GetMap()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L250) **init_declarator** `& m_mapQuestMap = GLQuestMan::GetInstance().GetMap()`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L253) **init_declarator** `dwQuestID = 0`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L254) **init_declarator** `pQuestNode = NULL`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L258) **assignment_expression** `dwNum =m_mapQuestMap.size()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L258) **call_expression** `m_mapQuestMap.size()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L259) **call_expression** `strItem.Format ("<string>",dwNum)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L261) **binary_expression** `MessageBox (strItem,"<string>",MB_YESNO) == IDYES`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L261) **call_expression** `MessageBox (strItem,"<string>",MB_YESNO)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L261) **if_statement** `if ( MessageBox (strItem,"<string>",MB_YESNO) == IDYES )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L263) **call_expression** `m_PageQuestTree.CleanAllQuest()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L264) **assignment_expression** `iter_pos = m_mapQuestMap.begin()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L264) **binary_expression** `iter_pos != m_mapQuestMap.end()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L264) **call_expression** `m_mapQuestMap.begin()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L264) **call_expression** `m_mapQuestMap.end()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L264) **for_statement** `for ( iter_pos = m_mapQuestMap.begin(); iter_pos != m_mapQuestMap.end(); iter_pos++ )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L264) **update_expression** `iter_pos++`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L266) **assignment_expression** `dwQuestID = (DWORD) iter_pos->first`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L266) **cast_expression** `(DWORD) iter_pos->first`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L267) **assignment_expression** `pQuestNode = (PQUESTNODE) &iter_pos->second`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L267) **binary_expression** `(PQUESTNODE) &iter_pos->second`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L269) **if_statement** `if ( pQuestNode )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L271) **assignment_expression** `pQuestNode->pQUEST->m_sSTARTOPT.dwCLASS = GLCC_ALL_8CLASS`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L272) **call_expression** `iter_pos->second.pQUEST->SAVE( iter_pos->second.strFILE.c_str() )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L272) **call_expression** `iter_pos->second.strFILE.c_str()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L275) **call_expression** `m_PageQuestTree.UpdateTree()`

## Global, member initializer and inline expression evidence
- [L15–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L15-L20) **init_declarator** `g_strEditSheet[EDITSHEET] = { "<string>", "<string>", "<string>", }`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L25) **call_expression** `IMPLEMENT_DYNAMIC(CsheetWithTab, CPropertySheet)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L58) **init_declarator** `module_piButtons[] = { IDOK, IDCANCEL, ID_APPLY_NOW, IDHELP }`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L115) **call_expression** `BEGIN_MESSAGE_MAP(CsheetWithTab, CPropertySheet)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L117) **call_expression** `ON_WM_CTLCOLOR_REFLECT()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L119) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L70), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L127)
- [`AddPage`](../../symbols/6d.md#sym-6dc2b7b50b25a89f0b3fbcd2d3a0b99095bae1ff): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L47)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L115)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L65)
- [`CleanAllQuest`](../../symbols/99.md#sym-99c779f8175c8353a731dd845b435573c3402509): [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L263)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L50)
- [`Default`](../../symbols/80.md#sym-808d7dca8a74d84af27a2d6602c3d786de45fe1e): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L82)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L119)
- [`EnableWindow`](../../symbols/55.md#sym-550c96802aa821d7166db79f525ffe6435e6ce7a): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L87), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L105)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L259)
- [`GetBkColor`](../../symbols/6d.md#sym-6d5ecb8303e90d32ef38185de093a00bad3102c5): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L129)
- [`GetBufferSetLength`](../../symbols/01.md#sym-014d2ae3d5bf91f493de61c368761720a35d2b28): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L202)
- [`GetClassName`](../../symbols/74.md#sym-74003dfe324a65123bcac6b5396f35fedc050a72): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L202)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L163)
- [`GetDC`](../../symbols/ec.md#sym-ec6b18272d100c2c9393e38b888d139e0d1f66a6): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L128), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L153)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L69), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L101)
- [`GetFont`](../../symbols/f7.md#sym-f72117eec344dfccd4347350f62ee308b21c1630): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L154)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L250)
- [`GetMap`](../../symbols/45.md#sym-45f5c0369e168abccb2c1a9be0f968eb93edcd93): [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L250)
- [`GetParent`](../../symbols/7f.md#sym-7f3ad117787a4da60ab94bbb28a9a48439a095cf): [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L126)
- [`GetTextMetrics`](../../symbols/1b.md#sym-1b63a7610b52bf579f71586534534eaa3ad177c8): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L155), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L157)
- [`GetWindow`](../../symbols/b9.md#sym-b9961f001c6f208d90dc77f836e56d55a4180220): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L195), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L218)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L71), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L162), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L199)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L170)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L25)
- [`IsKindOf`](../../symbols/b2.md#sym-b2de38b3d874d85691aa6e4b10ccbe66b0b4d4ef): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L127)
- [`LONG`](../../symbols/a4.md#sym-a4ab30ac59152c7cdac425098a0e91bddb57dee0): [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L173), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L174), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L213), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L214), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L215), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L216)
- [`MakeUpper`](../../symbols/da.md#sym-daa99140d6cd547acdf8f6b424e041e10e1517e7): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L203)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L261)
- [`ModifyStyle`](../../symbols/2b.md#sym-2bfd231da7596d5b2206e412d3e696216e003b01): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L95)
- [`MoveWindow`](../../symbols/02.md#sym-020f8c0805540df8241b41730dfec4326d9b8287): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L81), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L109), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L190), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L217)
- [`ON_WM_CTLCOLOR_REFLECT`](../../symbols/35.md#sym-35bbb042051c392939494ab5db30f3c843358d36): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L117)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L112)
- [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L146)
- [`QuestSet`](../../symbols/98.md#sym-9823b983d810dffac2cee16e4eba9df3a47b1fd6): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L230), [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L236)
- [`RUNTIME_CLASS`](../../symbols/17.md#sym-17f9b5a85f8d0e8c79c3ef4fd46d16194aea7129): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L127)
- [`ReleaseDC`](../../symbols/3b.md#sym-3b9755e62695388a7284cbc7a067ae3a3f1b23d0): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L130), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L159)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L55)
- [`SAVE`](../../symbols/50.md#sym-508156a39b09ccfe61cc81d984e9317e5e0d8eec): [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L272)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L72), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L212)
- [`SelectObject`](../../symbols/a1.md#sym-a1febeacddc26412a79f1f9ea7f225f5cf2835f9): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L154), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L156), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L158)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L92), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L207)
- [`SetActivePage`](../../symbols/06.md#sym-063f726aeb7b310d1d553122ac31e5ecd8b87a9c): [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L225), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L231), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L237), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L242)
- [`SetFont`](../../symbols/92.md#sym-921c290870af9cccac4deb320de7b1112806efc5): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L193), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L198)
- [`SetSheetTab`](../../symbols/56.md#sym-56b5ead29609943cc08c7910583f21742a2e32e3): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L43), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L44)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L86), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L104)
- [`UpdateName`](../../symbols/53.md#sym-539e7b26b20e4394d26a5c2f93a931dbc6ec96a4): [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L224)
- [`UpdateTree`](../../symbols/e1.md#sym-e10b71f2efba2ca8d3455a67449a27f886d1195d): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L243), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L275)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L74), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L76), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L81), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L169)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L204)
- [`begin`](../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L264)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L272)
- [`end`](../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L264)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L258)

## Lexical fallback (review macro or parser coverage)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L27) `CsheetWithTab::CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L121) `HBRUSH CsheetWithTab::CtlColor(CDC* pDc, UINT uCtlColor)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L123) `CWnd* pwndParent;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L124) `CDC* pdcParent;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L135) `BOOL CsheetWithTab::PreTranslateMessage(MSG* pMsg)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.cpp#L149) `void CsheetWithTab::ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag)`
