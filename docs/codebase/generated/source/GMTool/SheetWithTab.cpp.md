# RanSource/GMTool/SheetWithTab.cpp

Source: [RanSource/GMTool/SheetWithTab.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp)

- Encoding: `utf-8-sig`; lines: 247
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L2) `resource.h` — relative-exact: [RanSource/GMTool/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/resource.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L3) `SheetWithTab.h` — relative-exact: [RanSource/GMTool/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L60) **declaration** `static int module_piButtons[] = { IDOK, IDCANCEL, ID_APPLY_NOW, IDHELP };`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L7) `#endif`

## Function list
- [L14–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L14-L53) `CsheetWithTab::CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd) : CPropertySheet("<string>", pParentWnd), m_bNoTabs(FALSE), m_pWndParent(NULL), m_iDistanceFromTop(0), m_PageMain ( logfont ), m_PageUser ( logfont ), m_PageChar ( logfont ), m_PageEquipmentLock( logfont ), /*equipment lock, Juver, 2018/01/14 */ m_PagePet ( logfont ), m_PageVehicle ( logfont ), m_PageItemShop ( logfont ), m_pFont ( NULL )` → [`CsheetWithTab`](../../symbols/09.md#sym-09d979eea7ff16e5f49e35078e8995689a854649)
- [L55–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L55-L58) `CsheetWithTab::~CsheetWithTab()` → [`~CsheetWithTab`](../../symbols/98.md#sym-9874710363e6c25b0518b466803986c965f7009c)
- [L62–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L62-L115) `BOOL CsheetWithTab::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L123–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L123-L135) `HBRUSH CsheetWithTab::CtlColor(CDC* pDc, UINT uCtlColor)` → [`CtlColor`](../../symbols/aa.md#sym-aa4fa136c9f5f35188ac053860bf167650368a20)
- [L137–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L137-L149) `BOOL CsheetWithTab::PreTranslateMessage(MSG* pMsg)` → [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746)
- [L151–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L151-L222) `void CsheetWithTab::ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag)` → [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046)
- [L224–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L224-L234) `void CsheetWithTab::InitPages()` → [`InitPages`](../../symbols/23.md#sym-23088dfa4bbcc9eef9105b99592e6ded5ee38ad9)
- [L236–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L236-L247) `BOOL CsheetWithTab::IsDialogAllFree()` → [`IsDialogAllFree`](../../symbols/71.md#sym-71aaa9ca8f60cba73c156480ca78a219908a00a6)

### CsheetWithTab::CsheetWithTab — [L14–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L14-L53)

`CsheetWithTab::CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd) : CPropertySheet("<string>", pParentWnd), m_bNoTabs(FALSE), m_pWndParent(NULL), m_iDistanceFromTop(0), m_PageMain ( logfont ), m_PageUser ( logfont ), m_PageChar ( logfont ), m_PageEquipmentLock( logfont ), /*equipment lock, Juver, 2018/01/14 */ m_PagePet ( logfont ), m_PageVehicle ( logfont ), m_PageItemShop ( logfont ), m_pFont ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L30) **assignment_expression** `m_pWndParent = pParentWnd`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L31) **assignment_expression** `m_Rect = rect`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L33) **assignment_expression** `m_bStacked = FALSE`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L35) **call_expression** `m_PageMain.SetSheetTab ( this )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L36) **call_expression** `m_PageUser.SetSheetTab ( this )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L37) **call_expression** `m_PageChar.SetSheetTab ( this )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L38) **call_expression** `m_PageEquipmentLock.SetSheetTab ( this )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L39) **call_expression** `m_PagePet.SetSheetTab ( this )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L40) **call_expression** `m_PageVehicle.SetSheetTab ( this )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L41) **call_expression** `m_PageItemShop.SetSheetTab ( this )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L43) **call_expression** `AddPage ( &m_PageMain )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L44) **call_expression** `AddPage ( &m_PageUser )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L45) **call_expression** `AddPage ( &m_PageChar )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L46) **call_expression** `AddPage ( &m_PageEquipmentLock )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L47) **call_expression** `AddPage ( &m_PagePet )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L48) **call_expression** `AddPage ( &m_PageVehicle )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L49) **call_expression** `AddPage ( &m_PageItemShop )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L51) **assignment_expression** `m_pFont = new CFont()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L51) **new_expression** `new CFont()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L52) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CsheetWithTab::~CsheetWithTab — [L55–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L55-L58)

`CsheetWithTab::~CsheetWithTab()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L57) **call_expression** `SAFE_DELETE( m_pFont )`

### CsheetWithTab::OnInitDialog — [L62–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L62-L115)

`BOOL CsheetWithTab::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L67) **call_expression** `ChangeDialogFont( this, m_pFont, CDF_NONE )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L69) **if_statement** `if( m_Rect.right )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L71) **assignment_expression** `hTabWnd = (HWND)::GetDlgItem(m_hWnd, AFX_IDC_TAB_CONTROL)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L71) **call_expression** `::GetDlgItem(m_hWnd, AFX_IDC_TAB_CONTROL)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L71) **cast_expression** `(HWND)::GetDlgItem(m_hWnd, AFX_IDC_TAB_CONTROL)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L72) **binary_expression** `hTabWnd != NULL`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L72) **call_expression** `ASSERT(hTabWnd != NULL)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L73) **call_expression** `::GetWindowRect(hTabWnd, &rectTabCtrl)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L74) **call_expression** `ScreenToClient(rectTabCtrl)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L76) **binary_expression** `!m_bNoTabs && rectTabCtrl.right > (m_Rect.Width() - 3)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L76) **binary_expression** `m_Rect.Width() - 3`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L76) **binary_expression** `rectTabCtrl.right > (m_Rect.Width() - 3)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L76) **call_expression** `m_Rect.Width()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L76) **if_statement** `if( !m_bNoTabs && rectTabCtrl.right > (m_Rect.Width() - 3) )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L76) **unary_expression** `!m_bNoTabs`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L78) **assignment_expression** `rectTabCtrl.right = m_Rect.Width() - 3`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L78) **binary_expression** `m_Rect.Width() - 3`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L78) **call_expression** `m_Rect.Width()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L81) **assignment_expression** `rectTabCtrl.bottom = 32`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L83) **call_expression** `::MoveWindow( hTabWnd, 0, m_iDistanceFromTop, rectTabCtrl.Width(), rectTabCtrl.bottom, TRUE )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L83) **call_expression** `rectTabCtrl.Width()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L84) **call_expression** `Default()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L84) **cast_expression** `(BOOL)Default()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L84) **init_declarator** `bResult = (BOOL)Default()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L86) **if_statement** `if( m_bNoTabs )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L88) **call_expression** `::ShowWindow(hTabWnd, SW_HIDE)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L89) **call_expression** `::EnableWindow(hTabWnd, FALSE)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L92) **if_statement** `if (!m_bStacked)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L92) **unary_expression** `!m_bStacked`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L94) **assignment_expression** `hTabWnd = (HWND)SendMessage(PSM_GETTABCONTROL)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L94) **call_expression** `SendMessage(PSM_GETTABCONTROL)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L94) **cast_expression** `(HWND)SendMessage(PSM_GETTABCONTROL)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L95) **binary_expression** `hTabWnd != NULL`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L95) **if_statement** `if (hTabWnd != NULL)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L97) **call_expression** `CWnd::ModifyStyle(hTabWnd, TCS_MULTILINE, TCS_SINGLELINE, 0)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L101) **binary_expression** `i < 4`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L101) **for_statement** `for (int i = 0; i < 4; i++)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L101) **init_declarator** `i = 0`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L101) **update_expression** `i++`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L103) **call_expression** `::GetDlgItem(m_hWnd, module_piButtons[i])`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L103) **init_declarator** `hWnd = ::GetDlgItem(m_hWnd, module_piButtons[i])`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L104) **binary_expression** `hWnd != NULL`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L104) **if_statement** `if (hWnd != NULL)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L106) **call_expression** `::ShowWindow(hWnd, SW_HIDE)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L107) **call_expression** `::EnableWindow(hWnd, FALSE)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L111) **call_expression** `MoveWindow( m_Rect.left, m_Rect.top, m_Rect.right, m_Rect.bottom /*- cyDiff*/ )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L112) **return_statement** `return bResult;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L114) **call_expression** `CPropertySheet::OnInitDialog()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L114) **return_statement** `return CPropertySheet::OnInitDialog();`

### CsheetWithTab::CtlColor — [L123–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L123-L135)

`HBRUSH CsheetWithTab::CtlColor(CDC* pDc, UINT uCtlColor)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L128) **assignment_expression** `pwndParent = GetParent()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L128) **call_expression** `GetParent()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L129) **call_expression** `ASSERT( pwndParent->IsKindOf( RUNTIME_CLASS( CWnd ) ) )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L129) **call_expression** `RUNTIME_CLASS( CWnd )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L129) **call_expression** `pwndParent->IsKindOf( RUNTIME_CLASS( CWnd ) )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L130) **assignment_expression** `pdcParent = pwndParent->GetDC()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L130) **call_expression** `pwndParent->GetDC()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L131) **assignment_expression** `color = pdcParent->GetBkColor()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L131) **call_expression** `pdcParent->GetBkColor()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L132) **call_expression** `pwndParent->ReleaseDC( pdcParent )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L134) **cast_expression** `(HBRUSH)brush`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L134) **return_statement** `return (HBRUSH)brush;`

### CsheetWithTab::PreTranslateMessage — [L137–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L137-L149)

`BOOL CsheetWithTab::PreTranslateMessage(MSG* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L139) **switch_statement** `switch ( pMsg->message )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L141) **case_statement** `case WM_KEYDOWN`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L143) **binary_expression** `pMsg->wParam == VK_ESCAPE`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L143) **if_statement** `if ( pMsg->wParam == VK_ESCAPE )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L146) **break_statement** `break;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L148) **call_expression** `CPropertySheet::PreTranslateMessage(pMsg)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L148) **return_statement** `return CPropertySheet::PreTranslateMessage(pMsg);`

### CsheetWithTab::ChangeDialogFont — [L151–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L151-L222)

`void CsheetWithTab::ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L155) **call_expression** `pWnd->GetDC()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L155) **init_declarator** `* pDC = pWnd->GetDC()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L156) **call_expression** `pDC->SelectObject(pWnd->GetFont())`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L156) **call_expression** `pWnd->GetFont()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L156) **init_declarator** `* pSavedFont = pDC->SelectObject(pWnd->GetFont())`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L157) **call_expression** `pDC->GetTextMetrics(&tmOld)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L158) **call_expression** `pDC->SelectObject(pFont)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L159) **call_expression** `pDC->GetTextMetrics(&tmNew)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L160) **call_expression** `pDC->SelectObject(pSavedFont)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L161) **call_expression** `pWnd->ReleaseDC(pDC)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L164) **call_expression** `pWnd->GetWindowRect(windowRect)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L165) **call_expression** `pWnd->GetClientRect(clientRect)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L166) **binary_expression** `(double)(m_Rect.bottom-m_Rect.top) / clientRect.bottom`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L166) **binary_expression** `m_Rect.bottom-m_Rect.top`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L166) **cast_expression** `(double)(m_Rect.bottom-m_Rect.top)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L166) **init_declarator** `fHeigth = (double)(m_Rect.bottom-m_Rect.top) / clientRect.bottom`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L167) **binary_expression** `(double) (m_Rect.right-m_Rect.left) / clientRect.right`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L167) **binary_expression** `m_Rect.right-m_Rect.left`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L167) **cast_expression** `(double) (m_Rect.right-m_Rect.left)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L167) **init_declarator** `fWidth = (double) (m_Rect.right-m_Rect.left) / clientRect.right`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L169) **binary_expression** `nFlag != CDF_NONE`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L169) **if_statement** `if (nFlag != CDF_NONE)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L171) **binary_expression** `windowRect.Width() - clientRect.Width()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L171) **call_expression** `clientRect.Width()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L171) **call_expression** `windowRect.Width()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L171) **init_declarator** `xDiff = windowRect.Width() - clientRect.Width()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L172) **binary_expression** `windowRect.Height() - clientRect.Height()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L172) **call_expression** `clientRect.Height()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L172) **call_expression** `windowRect.Height()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L172) **init_declarator** `yDiff = windowRect.Height() - clientRect.Height()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L174) **assignment_expression** `newClientRect.left = newClientRect.top = 0`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L174) **assignment_expression** `newClientRect.top = 0`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L175) **assignment_expression** `newClientRect.right = LONG(clientRect.right * fWidth)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L175) **binary_expression** `clientRect.right * fWidth`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L175) **call_expression** `LONG(clientRect.right * fWidth)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L176) **assignment_expression** `newClientRect.bottom = LONG(clientRect.bottom * fHeigth)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L176) **binary_expression** `clientRect.bottom * fHeigth`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L176) **call_expression** `LONG(clientRect.bottom * fHeigth)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L178) **binary_expression** `nFlag == CDF_TOPLEFT`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L178) **if_statement** `if (nFlag == CDF_TOPLEFT)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L180) **assignment_expression** `newWindowRect.left = windowRect.left`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L181) **assignment_expression** `newWindowRect.top = windowRect.top`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L182) **assignment_expression** `newWindowRect.right = windowRect.left + newClientRect.right + xDiff`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L182) **binary_expression** `windowRect.left + newClientRect.right`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L182) **binary_expression** `windowRect.left + newClientRect.right + xDiff`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L183) **assignment_expression** `newWindowRect.bottom = windowRect.top + newClientRect.bottom + yDiff`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L183) **binary_expression** `windowRect.top + newClientRect.bottom`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L183) **binary_expression** `windowRect.top + newClientRect.bottom + yDiff`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L184) **binary_expression** `nFlag == CDF_CENTER`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L184) **if_statement** `if (nFlag == CDF_CENTER)`
- [L185–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L185-L186) **assignment_expression** `newWindowRect.left = windowRect.left - (newClientRect.right - clientRect.right)/2`
- [L185–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L185-L186) **binary_expression** `windowRect.left - (newClientRect.right - clientRect.right)/2`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L186) **binary_expression** `(newClientRect.right - clientRect.right)/2`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L186) **binary_expression** `newClientRect.right - clientRect.right`
- [L187–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L187-L188) **assignment_expression** `newWindowRect.top = windowRect.top - (newClientRect.bottom - clientRect.bottom)/2`
- [L187–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L187-L188) **binary_expression** `windowRect.top - (newClientRect.bottom - clientRect.bottom)/2`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L188) **binary_expression** `(newClientRect.bottom - clientRect.bottom)/2`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L188) **binary_expression** `newClientRect.bottom - clientRect.bottom`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L189) **assignment_expression** `newWindowRect.right = newWindowRect.left + newClientRect.right + xDiff`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L189) **binary_expression** `newWindowRect.left + newClientRect.right`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L189) **binary_expression** `newWindowRect.left + newClientRect.right + xDiff`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L190) **assignment_expression** `newWindowRect.bottom = newWindowRect.top + newClientRect.bottom + yDiff`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L190) **binary_expression** `newWindowRect.top + newClientRect.bottom`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L190) **binary_expression** `newWindowRect.top + newClientRect.bottom + yDiff`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L192) **call_expression** `pWnd->MoveWindow(newWindowRect)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L195) **call_expression** `pWnd->SetFont(pFont)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L197) **call_expression** `pWnd->GetWindow(GW_CHILD)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L197) **init_declarator** `* pChildWnd = pWnd->GetWindow(GW_CHILD)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L198) **while_statement** `while (pChildWnd)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L200) **call_expression** `pChildWnd->SetFont(pFont)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L201) **call_expression** `pChildWnd->GetWindowRect(windowRect)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L204) **call_expression** `::GetClassName(pChildWnd->m_hWnd, strClass.GetBufferSetLength(32), 31)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L204) **call_expression** `strClass.GetBufferSetLength(32)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L205) **call_expression** `strClass.MakeUpper()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L206) **binary_expression** `strClass==_T("<string>")`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L206) **call_expression** `_T("<string>")`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L206) **if_statement** `if(strClass==_T("<string>"))`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L209) **binary_expression** `(LPARAM) &rect`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L209) **call_expression** `pChildWnd->SendMessage(CB_GETDROPPEDCONTROLRECT,0,(LPARAM) &rect)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L210) **assignment_expression** `windowRect.right = rect.right`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L211) **assignment_expression** `windowRect.bottom = rect.bottom`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L214) **call_expression** `pWnd->ScreenToClient(windowRect)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L215) **assignment_expression** `windowRect.left = LONG(windowRect.left * fWidth)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L215) **binary_expression** `windowRect.left * fWidth`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L215) **call_expression** `LONG(windowRect.left * fWidth)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L216) **assignment_expression** `windowRect.right = LONG(windowRect.right * fWidth)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L216) **binary_expression** `windowRect.right * fWidth`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L216) **call_expression** `LONG(windowRect.right * fWidth)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L217) **assignment_expression** `windowRect.top = LONG(windowRect.top * fHeigth)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L217) **binary_expression** `windowRect.top * fHeigth`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L217) **call_expression** `LONG(windowRect.top * fHeigth)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L218) **assignment_expression** `windowRect.bottom = LONG(windowRect.bottom *fHeigth)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L218) **binary_expression** `windowRect.bottom *fHeigth`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L218) **call_expression** `LONG(windowRect.bottom *fHeigth)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L219) **call_expression** `pChildWnd->MoveWindow(windowRect)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L220) **assignment_expression** `pChildWnd = pChildWnd->GetWindow(GW_HWNDNEXT)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L220) **call_expression** `pChildWnd->GetWindow(GW_HWNDNEXT)`

### CsheetWithTab::InitPages — [L224–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L224-L234)

`void CsheetWithTab::InitPages()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L226) **call_expression** `GetPageCount()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L226) **init_declarator** `nPAGE = GetPageCount()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L227) **binary_expression** `i<nPAGE`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L227) **for_statement** `for( int i=0; i<nPAGE; ++i )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L227) **init_declarator** `i=0`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L227) **update_expression** `++i`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L229) **call_expression** `SetActivePage( i )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L232) **binary_expression** `nPAGE > 0`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L232) **if_statement** `if ( nPAGE > 0 )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L233) **call_expression** `SetActivePage( 0 )`

### CsheetWithTab::IsDialogAllFree — [L236–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L236-L247)

`BOOL CsheetWithTab::IsDialogAllFree()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L238) **init_declarator** `nDialogNum = 0`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L240) **assignment_expression** `nDialogNum += m_PageUser.DialogGetTotalActive()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L240) **call_expression** `m_PageUser.DialogGetTotalActive()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L241) **assignment_expression** `nDialogNum += m_PageChar.DialogGetTotalActive()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L241) **call_expression** `m_PageChar.DialogGetTotalActive()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L242) **assignment_expression** `nDialogNum += m_PageEquipmentLock.DialogGetTotalActive()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L242) **call_expression** `m_PageEquipmentLock.DialogGetTotalActive()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L243) **assignment_expression** `nDialogNum += m_PagePet.DialogGetTotalActive()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L243) **call_expression** `m_PagePet.DialogGetTotalActive()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L244) **assignment_expression** `nDialogNum += m_PageVehicle.DialogGetTotalActive()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L244) **call_expression** `m_PageVehicle.DialogGetTotalActive()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L246) **binary_expression** `nDialogNum == 0`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L246) **call_expression** `BOOL( nDialogNum == 0 )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L246) **return_statement** `return BOOL( nDialogNum == 0 );`

## Global, member initializer and inline expression evidence
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L12) **call_expression** `IMPLEMENT_DYNAMIC(CsheetWithTab, CPropertySheet)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L60) **init_declarator** `module_piButtons[] = { IDOK, IDCANCEL, ID_APPLY_NOW, IDHELP }`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L117) **call_expression** `BEGIN_MESSAGE_MAP(CsheetWithTab, CPropertySheet)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L119) **call_expression** `ON_WM_CTLCOLOR_REFLECT()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L121) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L72), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L129)
- [`AddPage`](../../symbols/6d.md#sym-6dc2b7b50b25a89f0b3fbcd2d3a0b99095bae1ff): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L43), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L47), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L49)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L117)
- [`BOOL`](../../symbols/29.md#sym-292c7af4fff95bcd09dba6dcdd4b5f6d636b95c8): [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L246)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L67)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L52)
- [`Default`](../../symbols/80.md#sym-808d7dca8a74d84af27a2d6602c3d786de45fe1e): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L84)
- [`DialogGetTotalActive`](../../symbols/f2.md#sym-f2c9ce3d14bfa2420cd6d4e4197b3609cb839cb8): [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L240), [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L241), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L242), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L243), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L244)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L121)
- [`EnableWindow`](../../symbols/55.md#sym-550c96802aa821d7166db79f525ffe6435e6ce7a): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L89), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L107)
- [`GetBkColor`](../../symbols/6d.md#sym-6d5ecb8303e90d32ef38185de093a00bad3102c5): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L131)
- [`GetBufferSetLength`](../../symbols/01.md#sym-014d2ae3d5bf91f493de61c368761720a35d2b28): [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L204)
- [`GetClassName`](../../symbols/74.md#sym-74003dfe324a65123bcac6b5396f35fedc050a72): [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L204)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L165)
- [`GetDC`](../../symbols/ec.md#sym-ec6b18272d100c2c9393e38b888d139e0d1f66a6): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L130), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L155)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L71), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L103)
- [`GetFont`](../../symbols/f7.md#sym-f72117eec344dfccd4347350f62ee308b21c1630): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L156)
- [`GetPageCount`](../../symbols/f9.md#sym-f9dee26b36abf626d989ff12bb0ea5a0f9bc5b51): [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L226)
- [`GetParent`](../../symbols/7f.md#sym-7f3ad117787a4da60ab94bbb28a9a48439a095cf): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L128)
- [`GetTextMetrics`](../../symbols/1b.md#sym-1b63a7610b52bf579f71586534534eaa3ad177c8): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L157), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L159)
- [`GetWindow`](../../symbols/b9.md#sym-b9961f001c6f208d90dc77f836e56d55a4180220): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L197), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L220)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L73), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L164), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L201)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L172)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L12)
- [`IsKindOf`](../../symbols/b2.md#sym-b2de38b3d874d85691aa6e4b10ccbe66b0b4d4ef): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L129)
- [`LONG`](../../symbols/a4.md#sym-a4ab30ac59152c7cdac425098a0e91bddb57dee0): [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L175), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L176), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L215), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L216), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L217), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L218)
- [`MakeUpper`](../../symbols/da.md#sym-daa99140d6cd547acdf8f6b424e041e10e1517e7): [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L205)
- [`ModifyStyle`](../../symbols/2b.md#sym-2bfd231da7596d5b2206e412d3e696216e003b01): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L97)
- [`MoveWindow`](../../symbols/02.md#sym-020f8c0805540df8241b41730dfec4326d9b8287): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L83), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L111), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L192), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L219)
- [`ON_WM_CTLCOLOR_REFLECT`](../../symbols/35.md#sym-35bbb042051c392939494ab5db30f3c843358d36): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L119)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L114)
- [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L148)
- [`RUNTIME_CLASS`](../../symbols/17.md#sym-17f9b5a85f8d0e8c79c3ef4fd46d16194aea7129): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L129)
- [`ReleaseDC`](../../symbols/3b.md#sym-3b9755e62695388a7284cbc7a067ae3a3f1b23d0): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L132), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L161)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L57)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L74), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L214)
- [`SelectObject`](../../symbols/a1.md#sym-a1febeacddc26412a79f1f9ea7f225f5cf2835f9): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L156), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L158), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L160)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L94), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L209)
- [`SetActivePage`](../../symbols/06.md#sym-063f726aeb7b310d1d553122ac31e5ecd8b87a9c): [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L229), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L233)
- [`SetFont`](../../symbols/92.md#sym-921c290870af9cccac4deb320de7b1112806efc5): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L195), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L200)
- [`SetSheetTab`](../../symbols/56.md#sym-56b5ead29609943cc08c7910583f21742a2e32e3): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L35), [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L36), [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L37), [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L38), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L41)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L88), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L106)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L76), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L78), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L83), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L171)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L206)

## Lexical fallback (review macro or parser coverage)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L14) `CsheetWithTab::CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L123) `HBRUSH CsheetWithTab::CtlColor(CDC* pDc, UINT uCtlColor)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L125) `CWnd* pwndParent;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L126) `CDC* pdcParent;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L137) `BOOL CsheetWithTab::PreTranslateMessage(MSG* pMsg)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp#L151) `void CsheetWithTab::ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag)`
