# RanSource/EditorSkinChar/SheetWithTab.cpp

Source: [RanSource/EditorSkinChar/SheetWithTab.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp)

- Encoding: `utf-8-sig`; lines: 253
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/EditorSkinChar/EditorSkill.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkill.vcxproj), [RanSource/EditorSkinChar/EditorSkinChar.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L2) `vector` — external/unresolved
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L3) `resource.h` — relative-exact: [RanSource/EditorSkinChar/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/resource.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L4) `SheetWithTab.h` — relative-exact: [RanSource/EditorSkinChar/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L5) `EditorSkinCharView.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinCharView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.h)

## Types, fields, declarations, enumerators and macros
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L8-L9) **preproc_def** `#define new DEBUG_NEW`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L66) **declaration** `static int module_piButtons[] = { IDOK, IDCANCEL, ID_APPLY_NOW, IDHELP };`

## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L7) `#ifdef _DEBUG`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L8) `#define new DEBUG_NEW`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L9) `#endif`

## Function list
- [L17–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L17-L59) `CsheetWithTab::CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd) : CPropertySheet("<string>", pParentWnd), m_bNoTabs(FALSE), m_pWndParent(NULL), m_iDistanceFromTop(0), m_PageCHF ( logfont ), /*ABL system, Juver, 2017/05/30 */ m_PageABF ( logfont ), m_PageABL ( logfont ), /*vehicle system, Juver, 2017/08/04 */ m_PageVCF ( logfont ), m_pFont ( NULL )` → [`CsheetWithTab`](../../symbols/09.md#sym-09d979eea7ff16e5f49e35078e8995689a854649)
- [L61–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L61-L64) `CsheetWithTab::~CsheetWithTab()` → [`~CsheetWithTab`](../../symbols/98.md#sym-9874710363e6c25b0518b466803986c965f7009c)
- [L68–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L68-L121) `BOOL CsheetWithTab::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L129–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L129-L141) `HBRUSH CsheetWithTab::CtlColor(CDC* pDc, UINT uCtlColor)` → [`CtlColor`](../../symbols/aa.md#sym-aa4fa136c9f5f35188ac053860bf167650368a20)
- [L143–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L143-L155) `BOOL CsheetWithTab::PreTranslateMessage(MSG* pMsg)` → [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746)
- [L157–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L157-L228) `void CsheetWithTab::ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag)` → [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046)
- [L230–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L230-L240) `void CsheetWithTab::InitPages()` → [`InitPages`](../../symbols/23.md#sym-23088dfa4bbcc9eef9105b99592e6ded5ee38ad9)
- [L242–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L242-L252) `void CsheetWithTab::ResetEditor()` → [`ResetEditor`](../../symbols/1e.md#sym-1ee4fba86bf4215d8f51b2cb97dd3fb4ab288c9d)

### CsheetWithTab::CsheetWithTab — [L17–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L17-L59)

`CsheetWithTab::CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd) : CPropertySheet("<string>", pParentWnd), m_bNoTabs(FALSE), m_pWndParent(NULL), m_iDistanceFromTop(0), m_PageCHF ( logfont ), /*ABL system, Juver, 2017/05/30 */ m_PageABF ( logfont ), m_PageABL ( logfont ), /*vehicle system, Juver, 2017/08/04 */ m_PageVCF ( logfont ), m_pFont ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L34) **assignment_expression** `m_pWndParent = pParentWnd`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L35) **assignment_expression** `m_Rect = rect`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L36) **assignment_expression** `m_bNoTabs = FALSE`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L37) **assignment_expression** `m_bStacked = FALSE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L39) **call_expression** `m_PageCHF.SetSheetTab ( this )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L42) **call_expression** `m_PageABF.SetSheetTab ( this )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L43) **call_expression** `m_PageABL.SetSheetTab ( this )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L46) **call_expression** `m_PageVCF.SetSheetTab ( this )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L48) **call_expression** `AddPage ( &m_PageCHF )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L51) **call_expression** `AddPage ( &m_PageABF )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L52) **call_expression** `AddPage ( &m_PageABL )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L55) **call_expression** `AddPage ( &m_PageVCF )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L57) **assignment_expression** `m_pFont = new CFont()`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L57) **new_expression** `new CFont()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L58) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CsheetWithTab::~CsheetWithTab — [L61–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L61-L64)

`CsheetWithTab::~CsheetWithTab()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L63) **call_expression** `SAFE_DELETE( m_pFont )`

### CsheetWithTab::OnInitDialog — [L68–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L68-L121)

`BOOL CsheetWithTab::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L73) **call_expression** `ChangeDialogFont( this, m_pFont, CDF_NONE )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L75) **if_statement** `if( m_Rect.right )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L77) **assignment_expression** `hTabWnd = (HWND)::GetDlgItem(m_hWnd, AFX_IDC_TAB_CONTROL)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L77) **call_expression** `::GetDlgItem(m_hWnd, AFX_IDC_TAB_CONTROL)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L77) **cast_expression** `(HWND)::GetDlgItem(m_hWnd, AFX_IDC_TAB_CONTROL)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L78) **binary_expression** `hTabWnd != NULL`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L78) **call_expression** `ASSERT(hTabWnd != NULL)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L79) **call_expression** `::GetWindowRect(hTabWnd, &rectTabCtrl)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L80) **call_expression** `ScreenToClient(rectTabCtrl)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L82) **binary_expression** `!m_bNoTabs && rectTabCtrl.right > (m_Rect.Width() - 3)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L82) **binary_expression** `m_Rect.Width() - 3`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L82) **binary_expression** `rectTabCtrl.right > (m_Rect.Width() - 3)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L82) **call_expression** `m_Rect.Width()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L82) **if_statement** `if( !m_bNoTabs && rectTabCtrl.right > (m_Rect.Width() - 3) )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L82) **unary_expression** `!m_bNoTabs`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L84) **assignment_expression** `rectTabCtrl.right = m_Rect.Width() - 3`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L84) **binary_expression** `m_Rect.Width() - 3`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L84) **call_expression** `m_Rect.Width()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L87) **assignment_expression** `rectTabCtrl.bottom = 32`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L89) **call_expression** `::MoveWindow( hTabWnd, 0, m_iDistanceFromTop, rectTabCtrl.Width(), rectTabCtrl.bottom, TRUE )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L89) **call_expression** `rectTabCtrl.Width()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L90) **call_expression** `Default()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L90) **cast_expression** `(BOOL)Default()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L90) **init_declarator** `bResult = (BOOL)Default()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L92) **if_statement** `if( m_bNoTabs )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L94) **call_expression** `::ShowWindow(hTabWnd, SW_HIDE)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L95) **call_expression** `::EnableWindow(hTabWnd, FALSE)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L98) **if_statement** `if (!m_bStacked)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L98) **unary_expression** `!m_bStacked`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L100) **assignment_expression** `hTabWnd = (HWND)SendMessage(PSM_GETTABCONTROL)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L100) **call_expression** `SendMessage(PSM_GETTABCONTROL)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L100) **cast_expression** `(HWND)SendMessage(PSM_GETTABCONTROL)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L101) **binary_expression** `hTabWnd != NULL`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L101) **if_statement** `if (hTabWnd != NULL)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L103) **call_expression** `CWnd::ModifyStyle(hTabWnd, TCS_MULTILINE, TCS_SINGLELINE, 0)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L107) **binary_expression** `i < 4`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L107) **for_statement** `for (int i = 0; i < 4; i++)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L107) **init_declarator** `i = 0`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L107) **update_expression** `i++`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L109) **call_expression** `::GetDlgItem(m_hWnd, module_piButtons[i])`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L109) **init_declarator** `hWnd = ::GetDlgItem(m_hWnd, module_piButtons[i])`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L110) **binary_expression** `hWnd != NULL`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L110) **if_statement** `if (hWnd != NULL)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L112) **call_expression** `::ShowWindow(hWnd, SW_HIDE)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L113) **call_expression** `::EnableWindow(hWnd, FALSE)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L117) **call_expression** `MoveWindow( m_Rect.left, m_Rect.top, m_Rect.right, m_Rect.bottom /*- cyDiff*/ )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L118) **return_statement** `return bResult;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L120) **call_expression** `CPropertySheet::OnInitDialog()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L120) **return_statement** `return CPropertySheet::OnInitDialog();`

### CsheetWithTab::CtlColor — [L129–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L129-L141)

`HBRUSH CsheetWithTab::CtlColor(CDC* pDc, UINT uCtlColor)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L134) **assignment_expression** `pwndParent = GetParent()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L134) **call_expression** `GetParent()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L135) **call_expression** `ASSERT( pwndParent->IsKindOf( RUNTIME_CLASS( CWnd ) ) )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L135) **call_expression** `RUNTIME_CLASS( CWnd )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L135) **call_expression** `pwndParent->IsKindOf( RUNTIME_CLASS( CWnd ) )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L136) **assignment_expression** `pdcParent = pwndParent->GetDC()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L136) **call_expression** `pwndParent->GetDC()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L137) **assignment_expression** `color = pdcParent->GetBkColor()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L137) **call_expression** `pdcParent->GetBkColor()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L138) **call_expression** `pwndParent->ReleaseDC( pdcParent )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L140) **cast_expression** `(HBRUSH)brush`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L140) **return_statement** `return (HBRUSH)brush;`

### CsheetWithTab::PreTranslateMessage — [L143–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L143-L155)

`BOOL CsheetWithTab::PreTranslateMessage(MSG* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L145) **switch_statement** `switch ( pMsg->message )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L147) **case_statement** `case WM_KEYDOWN`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L149) **binary_expression** `pMsg->wParam == VK_ESCAPE`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L149) **if_statement** `if ( pMsg->wParam == VK_ESCAPE )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L152) **break_statement** `break;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L154) **call_expression** `CPropertySheet::PreTranslateMessage(pMsg)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L154) **return_statement** `return CPropertySheet::PreTranslateMessage(pMsg);`

### CsheetWithTab::ChangeDialogFont — [L157–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L157-L228)

`void CsheetWithTab::ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L161) **call_expression** `pWnd->GetDC()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L161) **init_declarator** `* pDC = pWnd->GetDC()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L162) **call_expression** `pDC->SelectObject(pWnd->GetFont())`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L162) **call_expression** `pWnd->GetFont()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L162) **init_declarator** `* pSavedFont = pDC->SelectObject(pWnd->GetFont())`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L163) **call_expression** `pDC->GetTextMetrics(&tmOld)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L164) **call_expression** `pDC->SelectObject(pFont)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L165) **call_expression** `pDC->GetTextMetrics(&tmNew)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L166) **call_expression** `pDC->SelectObject(pSavedFont)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L167) **call_expression** `pWnd->ReleaseDC(pDC)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L170) **call_expression** `pWnd->GetWindowRect(windowRect)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L171) **call_expression** `pWnd->GetClientRect(clientRect)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L172) **binary_expression** `(double)(m_Rect.bottom-m_Rect.top) / clientRect.bottom`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L172) **binary_expression** `m_Rect.bottom-m_Rect.top`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L172) **cast_expression** `(double)(m_Rect.bottom-m_Rect.top)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L172) **init_declarator** `fHeigth = (double)(m_Rect.bottom-m_Rect.top) / clientRect.bottom`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L173) **binary_expression** `(double) (m_Rect.right-m_Rect.left) / clientRect.right`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L173) **binary_expression** `m_Rect.right-m_Rect.left`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L173) **cast_expression** `(double) (m_Rect.right-m_Rect.left)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L173) **init_declarator** `fWidth = (double) (m_Rect.right-m_Rect.left) / clientRect.right`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L175) **binary_expression** `nFlag != CDF_NONE`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L175) **if_statement** `if (nFlag != CDF_NONE)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L177) **binary_expression** `windowRect.Width() - clientRect.Width()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L177) **call_expression** `clientRect.Width()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L177) **call_expression** `windowRect.Width()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L177) **init_declarator** `xDiff = windowRect.Width() - clientRect.Width()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L178) **binary_expression** `windowRect.Height() - clientRect.Height()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L178) **call_expression** `clientRect.Height()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L178) **call_expression** `windowRect.Height()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L178) **init_declarator** `yDiff = windowRect.Height() - clientRect.Height()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L180) **assignment_expression** `newClientRect.left = newClientRect.top = 0`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L180) **assignment_expression** `newClientRect.top = 0`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L181) **assignment_expression** `newClientRect.right = LONG(clientRect.right * fWidth)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L181) **binary_expression** `clientRect.right * fWidth`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L181) **call_expression** `LONG(clientRect.right * fWidth)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L182) **assignment_expression** `newClientRect.bottom = LONG(clientRect.bottom * fHeigth)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L182) **binary_expression** `clientRect.bottom * fHeigth`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L182) **call_expression** `LONG(clientRect.bottom * fHeigth)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L184) **binary_expression** `nFlag == CDF_TOPLEFT`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L184) **if_statement** `if (nFlag == CDF_TOPLEFT)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L186) **assignment_expression** `newWindowRect.left = windowRect.left`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L187) **assignment_expression** `newWindowRect.top = windowRect.top`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L188) **assignment_expression** `newWindowRect.right = windowRect.left + newClientRect.right + xDiff`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L188) **binary_expression** `windowRect.left + newClientRect.right`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L188) **binary_expression** `windowRect.left + newClientRect.right + xDiff`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L189) **assignment_expression** `newWindowRect.bottom = windowRect.top + newClientRect.bottom + yDiff`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L189) **binary_expression** `windowRect.top + newClientRect.bottom`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L189) **binary_expression** `windowRect.top + newClientRect.bottom + yDiff`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L190) **binary_expression** `nFlag == CDF_CENTER`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L190) **if_statement** `if (nFlag == CDF_CENTER)`
- [L191–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L191-L192) **assignment_expression** `newWindowRect.left = windowRect.left - (newClientRect.right - clientRect.right)/2`
- [L191–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L191-L192) **binary_expression** `windowRect.left - (newClientRect.right - clientRect.right)/2`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L192) **binary_expression** `(newClientRect.right - clientRect.right)/2`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L192) **binary_expression** `newClientRect.right - clientRect.right`
- [L193–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L193-L194) **assignment_expression** `newWindowRect.top = windowRect.top - (newClientRect.bottom - clientRect.bottom)/2`
- [L193–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L193-L194) **binary_expression** `windowRect.top - (newClientRect.bottom - clientRect.bottom)/2`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L194) **binary_expression** `(newClientRect.bottom - clientRect.bottom)/2`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L194) **binary_expression** `newClientRect.bottom - clientRect.bottom`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L195) **assignment_expression** `newWindowRect.right = newWindowRect.left + newClientRect.right + xDiff`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L195) **binary_expression** `newWindowRect.left + newClientRect.right`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L195) **binary_expression** `newWindowRect.left + newClientRect.right + xDiff`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L196) **assignment_expression** `newWindowRect.bottom = newWindowRect.top + newClientRect.bottom + yDiff`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L196) **binary_expression** `newWindowRect.top + newClientRect.bottom`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L196) **binary_expression** `newWindowRect.top + newClientRect.bottom + yDiff`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L198) **call_expression** `pWnd->MoveWindow(newWindowRect)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L201) **call_expression** `pWnd->SetFont(pFont)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L203) **call_expression** `pWnd->GetWindow(GW_CHILD)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L203) **init_declarator** `* pChildWnd = pWnd->GetWindow(GW_CHILD)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L204) **while_statement** `while (pChildWnd)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L206) **call_expression** `pChildWnd->SetFont(pFont)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L207) **call_expression** `pChildWnd->GetWindowRect(windowRect)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L210) **call_expression** `::GetClassName(pChildWnd->m_hWnd, strClass.GetBufferSetLength(32), 31)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L210) **call_expression** `strClass.GetBufferSetLength(32)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L211) **call_expression** `strClass.MakeUpper()`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L212) **binary_expression** `strClass==_T("<string>")`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L212) **call_expression** `_T("<string>")`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L212) **if_statement** `if(strClass==_T("<string>"))`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L215) **binary_expression** `(LPARAM) &rect`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L215) **call_expression** `pChildWnd->SendMessage(CB_GETDROPPEDCONTROLRECT,0,(LPARAM) &rect)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L216) **assignment_expression** `windowRect.right = rect.right`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L217) **assignment_expression** `windowRect.bottom = rect.bottom`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L220) **call_expression** `pWnd->ScreenToClient(windowRect)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L221) **assignment_expression** `windowRect.left = LONG(windowRect.left * fWidth)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L221) **binary_expression** `windowRect.left * fWidth`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L221) **call_expression** `LONG(windowRect.left * fWidth)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L222) **assignment_expression** `windowRect.right = LONG(windowRect.right * fWidth)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L222) **binary_expression** `windowRect.right * fWidth`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L222) **call_expression** `LONG(windowRect.right * fWidth)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L223) **assignment_expression** `windowRect.top = LONG(windowRect.top * fHeigth)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L223) **binary_expression** `windowRect.top * fHeigth`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L223) **call_expression** `LONG(windowRect.top * fHeigth)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L224) **assignment_expression** `windowRect.bottom = LONG(windowRect.bottom *fHeigth)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L224) **binary_expression** `windowRect.bottom *fHeigth`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L224) **call_expression** `LONG(windowRect.bottom *fHeigth)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L225) **call_expression** `pChildWnd->MoveWindow(windowRect)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L226) **assignment_expression** `pChildWnd = pChildWnd->GetWindow(GW_HWNDNEXT)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L226) **call_expression** `pChildWnd->GetWindow(GW_HWNDNEXT)`

### CsheetWithTab::InitPages — [L230–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L230-L240)

`void CsheetWithTab::InitPages()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L232) **call_expression** `GetPageCount()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L232) **init_declarator** `nPAGE = GetPageCount()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L233) **binary_expression** `i < nPAGE`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L233) **for_statement** `for( int i = 0; i < nPAGE; ++ i )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L233) **init_declarator** `i = 0`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L233) **update_expression** `++ i`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L235) **call_expression** `SetActivePage( i )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L238) **binary_expression** `nPAGE > 0`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L238) **if_statement** `if ( nPAGE > 0 )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L239) **call_expression** `SetActivePage( 0 )`

### CsheetWithTab::ResetEditor — [L242–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L242-L252)

`void CsheetWithTab::ResetEditor()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L244) **call_expression** `m_PageCHF.ResetTool()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L247) **call_expression** `m_PageABF.ResetTool()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L248) **call_expression** `m_PageABL.ResetTool()`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L251) **call_expression** `m_PageVCF.ResetTool()`

## Global, member initializer and inline expression evidence
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L15) **call_expression** `IMPLEMENT_DYNAMIC(CsheetWithTab, CPropertySheet)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L66) **init_declarator** `module_piButtons[] = { IDOK, IDCANCEL, ID_APPLY_NOW, IDHELP }`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L123) **call_expression** `BEGIN_MESSAGE_MAP(CsheetWithTab, CPropertySheet)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L125) **call_expression** `ON_WM_CTLCOLOR_REFLECT()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L127) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L78), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L135)
- [`AddPage`](../../symbols/6d.md#sym-6dc2b7b50b25a89f0b3fbcd2d3a0b99095bae1ff): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L48), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L51), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L52), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L55)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L123)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L73)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L58)
- [`Default`](../../symbols/80.md#sym-808d7dca8a74d84af27a2d6602c3d786de45fe1e): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L90)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L127)
- [`EnableWindow`](../../symbols/55.md#sym-550c96802aa821d7166db79f525ffe6435e6ce7a): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L95), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L113)
- [`GetBkColor`](../../symbols/6d.md#sym-6d5ecb8303e90d32ef38185de093a00bad3102c5): [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L137)
- [`GetBufferSetLength`](../../symbols/01.md#sym-014d2ae3d5bf91f493de61c368761720a35d2b28): [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L210)
- [`GetClassName`](../../symbols/74.md#sym-74003dfe324a65123bcac6b5396f35fedc050a72): [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L210)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L171)
- [`GetDC`](../../symbols/ec.md#sym-ec6b18272d100c2c9393e38b888d139e0d1f66a6): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L136), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L161)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L77), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L109)
- [`GetFont`](../../symbols/f7.md#sym-f72117eec344dfccd4347350f62ee308b21c1630): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L162)
- [`GetPageCount`](../../symbols/f9.md#sym-f9dee26b36abf626d989ff12bb0ea5a0f9bc5b51): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L232)
- [`GetParent`](../../symbols/7f.md#sym-7f3ad117787a4da60ab94bbb28a9a48439a095cf): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L134)
- [`GetTextMetrics`](../../symbols/1b.md#sym-1b63a7610b52bf579f71586534534eaa3ad177c8): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L163), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L165)
- [`GetWindow`](../../symbols/b9.md#sym-b9961f001c6f208d90dc77f836e56d55a4180220): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L203), [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L226)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L79), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L170), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L207)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L178)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L15)
- [`IsKindOf`](../../symbols/b2.md#sym-b2de38b3d874d85691aa6e4b10ccbe66b0b4d4ef): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L135)
- [`LONG`](../../symbols/a4.md#sym-a4ab30ac59152c7cdac425098a0e91bddb57dee0): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L181), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L182), [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L221), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L222), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L223), [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L224)
- [`MakeUpper`](../../symbols/da.md#sym-daa99140d6cd547acdf8f6b424e041e10e1517e7): [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L211)
- [`ModifyStyle`](../../symbols/2b.md#sym-2bfd231da7596d5b2206e412d3e696216e003b01): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L103)
- [`MoveWindow`](../../symbols/02.md#sym-020f8c0805540df8241b41730dfec4326d9b8287): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L89), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L117), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L198), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L225)
- [`ON_WM_CTLCOLOR_REFLECT`](../../symbols/35.md#sym-35bbb042051c392939494ab5db30f3c843358d36): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L125)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L120)
- [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L154)
- [`RUNTIME_CLASS`](../../symbols/17.md#sym-17f9b5a85f8d0e8c79c3ef4fd46d16194aea7129): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L135)
- [`ReleaseDC`](../../symbols/3b.md#sym-3b9755e62695388a7284cbc7a067ae3a3f1b23d0): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L138), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L167)
- [`ResetTool`](../../symbols/6d.md#sym-6deea31f7dc46de6de66e11a1cdc7c84d4dd4163): [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L244), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L247), [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L248), [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L251)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L63)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L80), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L220)
- [`SelectObject`](../../symbols/a1.md#sym-a1febeacddc26412a79f1f9ea7f225f5cf2835f9): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L162), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L164), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L166)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L100), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L215)
- [`SetActivePage`](../../symbols/06.md#sym-063f726aeb7b310d1d553122ac31e5ecd8b87a9c): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L235), [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L239)
- [`SetFont`](../../symbols/92.md#sym-921c290870af9cccac4deb320de7b1112806efc5): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L201), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L206)
- [`SetSheetTab`](../../symbols/56.md#sym-56b5ead29609943cc08c7910583f21742a2e32e3): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L39), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L43), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L46)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L94), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L112)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L82), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L84), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L89), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L177)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L212)

## Lexical fallback (review macro or parser coverage)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L17) `CsheetWithTab::CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L129) `HBRUSH CsheetWithTab::CtlColor(CDC* pDc, UINT uCtlColor)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L131) `CWnd* pwndParent;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L132) `CDC* pdcParent;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L143) `BOOL CsheetWithTab::PreTranslateMessage(MSG* pMsg)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.cpp#L157) `void CsheetWithTab::ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag)`
