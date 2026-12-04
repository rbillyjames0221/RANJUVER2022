# RanSource/EditorNpcAction/SheetWithTab.cpp

Source: [RanSource/EditorNpcAction/SheetWithTab.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp)

- Encoding: `utf-8-sig`; lines: 287
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/EditorNpcAction/EditorNpcAction.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L2) `vector` — external/unresolved
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L3) `resource.h` — relative-casefold: [RanSource/EditorNpcAction/Resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/Resource.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L4) `SheetWithTab.h` — relative-exact: [RanSource/EditorNpcAction/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L5) `EditorNpcAction.h` — relative-exact: [RanSource/EditorNpcAction/EditorNpcAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L7) `EditorNpcActionDlg.h` — relative-exact: [RanSource/EditorNpcAction/EditorNpcActionDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L8) `NpcDialogueSet.h` — basename-candidate: [RanSource/Lib_Client/NpcTalk/NpcDialogueSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogueSet.h)

## Types, fields, declarations, enumerators and macros
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L12-L13) **preproc_def** `#define new DEBUG_NEW`
- [L15–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L15-L18) **declaration** `CString g_strEditSheet[EDITSHEET] = { "<string>", };`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L63) **declaration** `static int module_piButtons[] = { IDOK, IDCANCEL, ID_APPLY_NOW, IDHELP };`

## Conditional compilation and directives
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L11) `#ifdef _DEBUG`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L12) `#define new DEBUG_NEW`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L13) `#endif`

## Function list
- [L25–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L25-L56) `CsheetWithTab::CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd) : CPropertySheet("<string>", pParentWnd), m_bNoTabs(FALSE), m_pWndParent(NULL), m_iDistanceFromTop(0), m_PageTable ( logfont ), m_PageAction ( logfont ), m_PageAnswer ( logfont ), m_PageTalk( logfont ), m_PageCondition( logfont ), m_pFont ( NULL )` → [`CsheetWithTab`](../../symbols/09.md#sym-09d979eea7ff16e5f49e35078e8995689a854649)
- [L58–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L58-L61) `CsheetWithTab::~CsheetWithTab()` → [`~CsheetWithTab`](../../symbols/98.md#sym-9874710363e6c25b0518b466803986c965f7009c)
- [L65–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L65-L118) `BOOL CsheetWithTab::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L126–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L126-L138) `HBRUSH CsheetWithTab::CtlColor(CDC* pDc, UINT uCtlColor)` → [`CtlColor`](../../symbols/aa.md#sym-aa4fa136c9f5f35188ac053860bf167650368a20)
- [L140–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L140-L152) `BOOL CsheetWithTab::PreTranslateMessage(MSG* pMsg)` → [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746)
- [L154–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L154-L225) `void CsheetWithTab::ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag)` → [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046)
- [L227–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L227-L230) `CNpcDialogueSet* CsheetWithTab::GetDialogueSet ()` → [`GetDialogueSet`](../../symbols/a7.md#sym-a7806c95d51a33a7d3a353c0cfd7c03d67086edc)
- [L232–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L232-L239) `void CsheetWithTab::ActiveActionTable ()` → [`ActiveActionTable`](../../symbols/43.md#sym-43e1da8a17bbbc556c8e90244482d5d6cb04e4f4)
- [L241–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L241-L250) `void CsheetWithTab::ActiveActionPage ( CNpcDialogue* pNpcDialogue )` → [`ActiveActionPage`](../../symbols/72.md#sym-7239feed0fdf5a8241bc4eb671a93eed4ebe7f36)
- [L252–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L252-L263) `void CsheetWithTab::ActiveActionAnswer ( CNpcDialogueSet *pNpcDialogueSet, CNpcDialogueCase* pDialogueCase )` → [`ActiveActionAnswer`](../../symbols/1b.md#sym-1bcf08ac571677db35762231c180649ff7403e95)
- [L265–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L265-L275) `void CsheetWithTab::ActiveActionTalk ( int nCallPage, CNpcDialogueSet* pNpcDialogueSet, CNpcTalkControl* pTalkControl, BOOL bModify, SNpcTalk* pTalk )` → [`ActiveActionTalk`](../../symbols/e8.md#sym-e88a7458332c9e1a98cdcc47cdb51c962e5c86c8)
- [L277–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L277-L287) `void CsheetWithTab::ActiveActionCondition ( int nCallPage, SNpcTalkCondition* pConditon )` → [`ActiveActionCondition`](../../symbols/8e.md#sym-8e268d9225c4ced858dba7784fc4b30aed9252a6)

### CsheetWithTab::CsheetWithTab — [L25–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L25-L56)

`CsheetWithTab::CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd) : CPropertySheet("<string>", pParentWnd), m_bNoTabs(FALSE), m_pWndParent(NULL), m_iDistanceFromTop(0), m_PageTable ( logfont ), m_PageAction ( logfont ), m_PageAnswer ( logfont ), m_PageTalk( logfont ), m_PageCondition( logfont ), m_pFont ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L37) **assignment_expression** `m_pWndParent = pParentWnd`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L38) **assignment_expression** `m_Rect = rect`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L39) **assignment_expression** `m_bNoTabs = TRUE`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L40) **assignment_expression** `m_bStacked = FALSE`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L42) **call_expression** `m_PageTable.SetSheetTab ( this )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L43) **call_expression** `m_PageAction.SetSheetTab( this )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L44) **call_expression** `m_PageAnswer.SetSheetTab( this )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L45) **call_expression** `m_PageTalk.SetSheetTab( this )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L46) **call_expression** `m_PageCondition.SetSheetTab( this )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L48) **call_expression** `AddPage( &m_PageTable )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L49) **call_expression** `AddPage( &m_PageAction )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L50) **call_expression** `AddPage( &m_PageAnswer )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L51) **call_expression** `AddPage( &m_PageTalk )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L52) **call_expression** `AddPage( &m_PageCondition )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L54) **assignment_expression** `m_pFont = new CFont()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L54) **new_expression** `new CFont()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L55) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CsheetWithTab::~CsheetWithTab — [L58–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L58-L61)

`CsheetWithTab::~CsheetWithTab()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L60) **call_expression** `SAFE_DELETE( m_pFont )`

### CsheetWithTab::OnInitDialog — [L65–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L65-L118)

`BOOL CsheetWithTab::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L70) **call_expression** `ChangeDialogFont( this, m_pFont, CDF_NONE )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L72) **if_statement** `if( m_Rect.right )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L74) **assignment_expression** `hTabWnd = (HWND)::GetDlgItem(m_hWnd, AFX_IDC_TAB_CONTROL)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L74) **call_expression** `::GetDlgItem(m_hWnd, AFX_IDC_TAB_CONTROL)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L74) **cast_expression** `(HWND)::GetDlgItem(m_hWnd, AFX_IDC_TAB_CONTROL)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L75) **binary_expression** `hTabWnd != NULL`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L75) **call_expression** `ASSERT(hTabWnd != NULL)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L76) **call_expression** `::GetWindowRect(hTabWnd, &rectTabCtrl)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L77) **call_expression** `ScreenToClient(rectTabCtrl)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L79) **binary_expression** `!m_bNoTabs && rectTabCtrl.right > (m_Rect.Width() - 3)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L79) **binary_expression** `m_Rect.Width() - 3`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L79) **binary_expression** `rectTabCtrl.right > (m_Rect.Width() - 3)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L79) **call_expression** `m_Rect.Width()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L79) **if_statement** `if( !m_bNoTabs && rectTabCtrl.right > (m_Rect.Width() - 3) )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L79) **unary_expression** `!m_bNoTabs`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L81) **assignment_expression** `rectTabCtrl.right = m_Rect.Width() - 3`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L81) **binary_expression** `m_Rect.Width() - 3`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L81) **call_expression** `m_Rect.Width()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L84) **assignment_expression** `rectTabCtrl.bottom = 32`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L86) **call_expression** `::MoveWindow( hTabWnd, 0, m_iDistanceFromTop, rectTabCtrl.Width(), rectTabCtrl.bottom, TRUE )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L86) **call_expression** `rectTabCtrl.Width()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L87) **call_expression** `Default()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L87) **cast_expression** `(BOOL)Default()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L87) **init_declarator** `bResult = (BOOL)Default()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L89) **if_statement** `if( m_bNoTabs )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L91) **call_expression** `::ShowWindow(hTabWnd, SW_HIDE)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L92) **call_expression** `::EnableWindow(hTabWnd, FALSE)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L95) **if_statement** `if (!m_bStacked)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L95) **unary_expression** `!m_bStacked`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L97) **assignment_expression** `hTabWnd = (HWND)SendMessage(PSM_GETTABCONTROL)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L97) **call_expression** `SendMessage(PSM_GETTABCONTROL)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L97) **cast_expression** `(HWND)SendMessage(PSM_GETTABCONTROL)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L98) **binary_expression** `hTabWnd != NULL`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L98) **if_statement** `if (hTabWnd != NULL)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L100) **call_expression** `CWnd::ModifyStyle(hTabWnd, TCS_MULTILINE, TCS_SINGLELINE, 0)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L104) **binary_expression** `i < 4`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L104) **for_statement** `for (int i = 0; i < 4; i++)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L104) **init_declarator** `i = 0`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L104) **update_expression** `i++`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L106) **call_expression** `::GetDlgItem(m_hWnd, module_piButtons[i])`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L106) **init_declarator** `hWnd = ::GetDlgItem(m_hWnd, module_piButtons[i])`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L107) **binary_expression** `hWnd != NULL`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L107) **if_statement** `if (hWnd != NULL)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L109) **call_expression** `::ShowWindow(hWnd, SW_HIDE)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L110) **call_expression** `::EnableWindow(hWnd, FALSE)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L114) **call_expression** `MoveWindow( m_Rect.left, m_Rect.top, m_Rect.right, m_Rect.bottom /*- cyDiff*/ )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L115) **return_statement** `return bResult;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L117) **call_expression** `CPropertySheet::OnInitDialog()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L117) **return_statement** `return CPropertySheet::OnInitDialog();`

### CsheetWithTab::CtlColor — [L126–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L126-L138)

`HBRUSH CsheetWithTab::CtlColor(CDC* pDc, UINT uCtlColor)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L131) **assignment_expression** `pwndParent = GetParent()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L131) **call_expression** `GetParent()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L132) **call_expression** `ASSERT( pwndParent->IsKindOf( RUNTIME_CLASS( CWnd ) ) )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L132) **call_expression** `RUNTIME_CLASS( CWnd )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L132) **call_expression** `pwndParent->IsKindOf( RUNTIME_CLASS( CWnd ) )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L133) **assignment_expression** `pdcParent = pwndParent->GetDC()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L133) **call_expression** `pwndParent->GetDC()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L134) **assignment_expression** `color = pdcParent->GetBkColor()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L134) **call_expression** `pdcParent->GetBkColor()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L135) **call_expression** `pwndParent->ReleaseDC( pdcParent )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L137) **cast_expression** `(HBRUSH)brush`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L137) **return_statement** `return (HBRUSH)brush;`

### CsheetWithTab::PreTranslateMessage — [L140–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L140-L152)

`BOOL CsheetWithTab::PreTranslateMessage(MSG* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L142) **switch_statement** `switch ( pMsg->message )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L144) **case_statement** `case WM_KEYDOWN`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L146) **binary_expression** `pMsg->wParam == VK_ESCAPE`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L146) **if_statement** `if ( pMsg->wParam == VK_ESCAPE )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L149) **break_statement** `break;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L151) **call_expression** `CPropertySheet::PreTranslateMessage(pMsg)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L151) **return_statement** `return CPropertySheet::PreTranslateMessage(pMsg);`

### CsheetWithTab::ChangeDialogFont — [L154–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L154-L225)

`void CsheetWithTab::ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L158) **call_expression** `pWnd->GetDC()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L158) **init_declarator** `* pDC = pWnd->GetDC()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L159) **call_expression** `pDC->SelectObject(pWnd->GetFont())`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L159) **call_expression** `pWnd->GetFont()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L159) **init_declarator** `* pSavedFont = pDC->SelectObject(pWnd->GetFont())`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L160) **call_expression** `pDC->GetTextMetrics(&tmOld)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L161) **call_expression** `pDC->SelectObject(pFont)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L162) **call_expression** `pDC->GetTextMetrics(&tmNew)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L163) **call_expression** `pDC->SelectObject(pSavedFont)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L164) **call_expression** `pWnd->ReleaseDC(pDC)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L167) **call_expression** `pWnd->GetWindowRect(windowRect)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L168) **call_expression** `pWnd->GetClientRect(clientRect)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L169) **binary_expression** `(double)(m_Rect.bottom-m_Rect.top) / clientRect.bottom`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L169) **binary_expression** `m_Rect.bottom-m_Rect.top`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L169) **cast_expression** `(double)(m_Rect.bottom-m_Rect.top)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L169) **init_declarator** `fHeigth = (double)(m_Rect.bottom-m_Rect.top) / clientRect.bottom`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L170) **binary_expression** `(double) (m_Rect.right-m_Rect.left) / clientRect.right`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L170) **binary_expression** `m_Rect.right-m_Rect.left`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L170) **cast_expression** `(double) (m_Rect.right-m_Rect.left)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L170) **init_declarator** `fWidth = (double) (m_Rect.right-m_Rect.left) / clientRect.right`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L172) **binary_expression** `nFlag != CDF_NONE`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L172) **if_statement** `if (nFlag != CDF_NONE)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L174) **binary_expression** `windowRect.Width() - clientRect.Width()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L174) **call_expression** `clientRect.Width()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L174) **call_expression** `windowRect.Width()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L174) **init_declarator** `xDiff = windowRect.Width() - clientRect.Width()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L175) **binary_expression** `windowRect.Height() - clientRect.Height()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L175) **call_expression** `clientRect.Height()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L175) **call_expression** `windowRect.Height()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L175) **init_declarator** `yDiff = windowRect.Height() - clientRect.Height()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L177) **assignment_expression** `newClientRect.left = newClientRect.top = 0`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L177) **assignment_expression** `newClientRect.top = 0`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L178) **assignment_expression** `newClientRect.right = LONG(clientRect.right * fWidth)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L178) **binary_expression** `clientRect.right * fWidth`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L178) **call_expression** `LONG(clientRect.right * fWidth)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L179) **assignment_expression** `newClientRect.bottom = LONG(clientRect.bottom * fHeigth)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L179) **binary_expression** `clientRect.bottom * fHeigth`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L179) **call_expression** `LONG(clientRect.bottom * fHeigth)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L181) **binary_expression** `nFlag == CDF_TOPLEFT`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L181) **if_statement** `if (nFlag == CDF_TOPLEFT)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L183) **assignment_expression** `newWindowRect.left = windowRect.left`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L184) **assignment_expression** `newWindowRect.top = windowRect.top`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L185) **assignment_expression** `newWindowRect.right = windowRect.left + newClientRect.right + xDiff`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L185) **binary_expression** `windowRect.left + newClientRect.right`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L185) **binary_expression** `windowRect.left + newClientRect.right + xDiff`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L186) **assignment_expression** `newWindowRect.bottom = windowRect.top + newClientRect.bottom + yDiff`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L186) **binary_expression** `windowRect.top + newClientRect.bottom`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L186) **binary_expression** `windowRect.top + newClientRect.bottom + yDiff`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L187) **binary_expression** `nFlag == CDF_CENTER`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L187) **if_statement** `if (nFlag == CDF_CENTER)`
- [L188–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L188-L189) **assignment_expression** `newWindowRect.left = windowRect.left - (newClientRect.right - clientRect.right)/2`
- [L188–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L188-L189) **binary_expression** `windowRect.left - (newClientRect.right - clientRect.right)/2`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L189) **binary_expression** `(newClientRect.right - clientRect.right)/2`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L189) **binary_expression** `newClientRect.right - clientRect.right`
- [L190–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L190-L191) **assignment_expression** `newWindowRect.top = windowRect.top - (newClientRect.bottom - clientRect.bottom)/2`
- [L190–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L190-L191) **binary_expression** `windowRect.top - (newClientRect.bottom - clientRect.bottom)/2`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L191) **binary_expression** `(newClientRect.bottom - clientRect.bottom)/2`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L191) **binary_expression** `newClientRect.bottom - clientRect.bottom`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L192) **assignment_expression** `newWindowRect.right = newWindowRect.left + newClientRect.right + xDiff`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L192) **binary_expression** `newWindowRect.left + newClientRect.right`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L192) **binary_expression** `newWindowRect.left + newClientRect.right + xDiff`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L193) **assignment_expression** `newWindowRect.bottom = newWindowRect.top + newClientRect.bottom + yDiff`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L193) **binary_expression** `newWindowRect.top + newClientRect.bottom`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L193) **binary_expression** `newWindowRect.top + newClientRect.bottom + yDiff`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L195) **call_expression** `pWnd->MoveWindow(newWindowRect)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L198) **call_expression** `pWnd->SetFont(pFont)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L200) **call_expression** `pWnd->GetWindow(GW_CHILD)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L200) **init_declarator** `* pChildWnd = pWnd->GetWindow(GW_CHILD)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L201) **while_statement** `while (pChildWnd)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L203) **call_expression** `pChildWnd->SetFont(pFont)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L204) **call_expression** `pChildWnd->GetWindowRect(windowRect)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L207) **call_expression** `::GetClassName(pChildWnd->m_hWnd, strClass.GetBufferSetLength(32), 31)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L207) **call_expression** `strClass.GetBufferSetLength(32)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L208) **call_expression** `strClass.MakeUpper()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L209) **binary_expression** `strClass==_T("<string>")`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L209) **call_expression** `_T("<string>")`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L209) **if_statement** `if(strClass==_T("<string>"))`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L212) **binary_expression** `(LPARAM) &rect`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L212) **call_expression** `pChildWnd->SendMessage(CB_GETDROPPEDCONTROLRECT,0,(LPARAM) &rect)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L213) **assignment_expression** `windowRect.right = rect.right`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L214) **assignment_expression** `windowRect.bottom = rect.bottom`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L217) **call_expression** `pWnd->ScreenToClient(windowRect)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L218) **assignment_expression** `windowRect.left = LONG(windowRect.left * fWidth)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L218) **binary_expression** `windowRect.left * fWidth`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L218) **call_expression** `LONG(windowRect.left * fWidth)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L219) **assignment_expression** `windowRect.right = LONG(windowRect.right * fWidth)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L219) **binary_expression** `windowRect.right * fWidth`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L219) **call_expression** `LONG(windowRect.right * fWidth)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L220) **assignment_expression** `windowRect.top = LONG(windowRect.top * fHeigth)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L220) **binary_expression** `windowRect.top * fHeigth`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L220) **call_expression** `LONG(windowRect.top * fHeigth)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L221) **assignment_expression** `windowRect.bottom = LONG(windowRect.bottom *fHeigth)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L221) **binary_expression** `windowRect.bottom *fHeigth`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L221) **call_expression** `LONG(windowRect.bottom *fHeigth)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L222) **call_expression** `pChildWnd->MoveWindow(windowRect)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L223) **assignment_expression** `pChildWnd = pChildWnd->GetWindow(GW_HWNDNEXT)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L223) **call_expression** `pChildWnd->GetWindow(GW_HWNDNEXT)`

### CsheetWithTab::GetDialogueSet — [L227–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L227-L230)

`CNpcDialogueSet* CsheetWithTab::GetDialogueSet ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L229) **call_expression** `m_PageTable.GetDialogueSet ()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L229) **return_statement** `return m_PageTable.GetDialogueSet ();`

### CsheetWithTab::ActiveActionTable — [L232–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L232-L239)

`void CsheetWithTab::ActiveActionTable ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L234) **cast_expression** `(CEditorNpcActionDlg*)m_pWndParent`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L234) **init_declarator** `* pDlg = (CEditorNpcActionDlg*)m_pWndParent`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L235) **call_expression** `pDlg->EnableSaveLoad ( TRUE )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L237) **call_expression** `SetActivePage ( PAGE_TABLE )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L238) **call_expression** `m_PageTable.UpdateItems ()`

### CsheetWithTab::ActiveActionPage — [L241–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L241-L250)

`void CsheetWithTab::ActiveActionPage ( CNpcDialogue* pNpcDialogue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L243) **cast_expression** `(CEditorNpcActionDlg*)m_pWndParent`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L243) **init_declarator** `* pDlg = (CEditorNpcActionDlg*)m_pWndParent`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L244) **call_expression** `pDlg->EnableSaveLoad ( FALSE )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L246) **call_expression** `SetActivePage ( PAGE_ACTION )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L248) **call_expression** `m_PageAction.SetDialogue ( m_PageTable.GetDialogueSet(), pNpcDialogue )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L248) **call_expression** `m_PageTable.GetDialogueSet()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L249) **call_expression** `m_PageAction.UpdateList()`

### CsheetWithTab::ActiveActionAnswer — [L252–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L252-L263)

`void CsheetWithTab::ActiveActionAnswer ( CNpcDialogueSet *pNpcDialogueSet, CNpcDialogueCase* pDialogueCase )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L254) **cast_expression** `(CEditorNpcActionDlg*)m_pWndParent`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L254) **init_declarator** `* pDlg = (CEditorNpcActionDlg*)m_pWndParent`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L255) **call_expression** `pDlg->EnableSaveLoad ( FALSE )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L257) **call_expression** `SetActivePage ( PAGE_ANSWER )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L259) **binary_expression** `pNpcDialogueSet \|\| pDialogueCase`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L259) **if_statement** `if ( pNpcDialogueSet \|\| pDialogueCase )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L260) **call_expression** `m_PageAnswer.SetDialogueCase ( pNpcDialogueSet, pDialogueCase )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L262) **call_expression** `m_PageAnswer.DataShow ()`

### CsheetWithTab::ActiveActionTalk — [L265–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L265-L275)

`void CsheetWithTab::ActiveActionTalk ( int nCallPage, CNpcDialogueSet* pNpcDialogueSet, CNpcTalkControl* pTalkControl, BOOL bModify, SNpcTalk* pTalk )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L267) **cast_expression** `(CEditorNpcActionDlg*)m_pWndParent`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L267) **init_declarator** `* pDlg = (CEditorNpcActionDlg*)m_pWndParent`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L268) **call_expression** `pDlg->EnableSaveLoad ( FALSE )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L270) **call_expression** `SetActivePage ( PAGE_TALK )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L272) **call_expression** `m_PageTalk.SetTalkData ( pNpcDialogueSet, pTalkControl )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L273) **call_expression** `m_PageTalk.SetModifyData ( bModify, pTalk )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L274) **call_expression** `m_PageTalk.DataUpdate()`

### CsheetWithTab::ActiveActionCondition — [L277–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L277-L287)

`void CsheetWithTab::ActiveActionCondition ( int nCallPage, SNpcTalkCondition* pConditon )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L279) **cast_expression** `(CEditorNpcActionDlg*)m_pWndParent`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L279) **init_declarator** `* pDlg = (CEditorNpcActionDlg*)m_pWndParent`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L280) **call_expression** `pDlg->EnableSaveLoad ( FALSE )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L282) **call_expression** `SetActivePage ( PAGE_CONDITION )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L284) **call_expression** `m_PageCondition.SetCallPage ( nCallPage )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L285) **call_expression** `m_PageCondition.SetCondition ( pConditon )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L286) **call_expression** `m_PageCondition.DataUpdate()`

## Global, member initializer and inline expression evidence
- [L15–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L15-L18) **init_declarator** `g_strEditSheet[EDITSHEET] = { "<string>", }`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L23) **call_expression** `IMPLEMENT_DYNAMIC(CsheetWithTab, CPropertySheet)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L63) **init_declarator** `module_piButtons[] = { IDOK, IDCANCEL, ID_APPLY_NOW, IDHELP }`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L120) **call_expression** `BEGIN_MESSAGE_MAP(CsheetWithTab, CPropertySheet)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L122) **call_expression** `ON_WM_CTLCOLOR_REFLECT()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L124) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L75), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L132)
- [`AddPage`](../../symbols/6d.md#sym-6dc2b7b50b25a89f0b3fbcd2d3a0b99095bae1ff): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L49), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L51), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L52)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L120)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L70)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L55)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L262)
- [`DataUpdate`](../../symbols/03.md#sym-0357c1dd231bd98adee579c26b51047a8b745fd7): [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L274), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L286)
- [`Default`](../../symbols/80.md#sym-808d7dca8a74d84af27a2d6602c3d786de45fe1e): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L87)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L124)
- [`EnableSaveLoad`](../../symbols/f1.md#sym-f16d25582e2cbe43e9422813925dc28d6e649737): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L235), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L244), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L255), [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L268), [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L280)
- [`EnableWindow`](../../symbols/55.md#sym-550c96802aa821d7166db79f525ffe6435e6ce7a): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L92), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L110)
- [`GetBkColor`](../../symbols/6d.md#sym-6d5ecb8303e90d32ef38185de093a00bad3102c5): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L134)
- [`GetBufferSetLength`](../../symbols/01.md#sym-014d2ae3d5bf91f493de61c368761720a35d2b28): [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L207)
- [`GetClassName`](../../symbols/74.md#sym-74003dfe324a65123bcac6b5396f35fedc050a72): [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L207)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L168)
- [`GetDC`](../../symbols/ec.md#sym-ec6b18272d100c2c9393e38b888d139e0d1f66a6): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L133), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L158)
- [`GetDialogueSet`](../../symbols/a7.md#sym-a7806c95d51a33a7d3a353c0cfd7c03d67086edc): [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L229), [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L248)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L74), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L106)
- [`GetFont`](../../symbols/f7.md#sym-f72117eec344dfccd4347350f62ee308b21c1630): [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L159)
- [`GetParent`](../../symbols/7f.md#sym-7f3ad117787a4da60ab94bbb28a9a48439a095cf): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L131)
- [`GetTextMetrics`](../../symbols/1b.md#sym-1b63a7610b52bf579f71586534534eaa3ad177c8): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L160), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L162)
- [`GetWindow`](../../symbols/b9.md#sym-b9961f001c6f208d90dc77f836e56d55a4180220): [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L200), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L223)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L76), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L167), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L204)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L175)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L23)
- [`IsKindOf`](../../symbols/b2.md#sym-b2de38b3d874d85691aa6e4b10ccbe66b0b4d4ef): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L132)
- [`LONG`](../../symbols/a4.md#sym-a4ab30ac59152c7cdac425098a0e91bddb57dee0): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L178), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L179), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L218), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L219), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L220), [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L221)
- [`MakeUpper`](../../symbols/da.md#sym-daa99140d6cd547acdf8f6b424e041e10e1517e7): [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L208)
- [`ModifyStyle`](../../symbols/2b.md#sym-2bfd231da7596d5b2206e412d3e696216e003b01): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L100)
- [`MoveWindow`](../../symbols/02.md#sym-020f8c0805540df8241b41730dfec4326d9b8287): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L86), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L114), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L195), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L222)
- [`ON_WM_CTLCOLOR_REFLECT`](../../symbols/35.md#sym-35bbb042051c392939494ab5db30f3c843358d36): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L122)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L117)
- [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L151)
- [`RUNTIME_CLASS`](../../symbols/17.md#sym-17f9b5a85f8d0e8c79c3ef4fd46d16194aea7129): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L132)
- [`ReleaseDC`](../../symbols/3b.md#sym-3b9755e62695388a7284cbc7a067ae3a3f1b23d0): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L135), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L164)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L60)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L77), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L217)
- [`SelectObject`](../../symbols/a1.md#sym-a1febeacddc26412a79f1f9ea7f225f5cf2835f9): [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L159), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L161), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L163)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L97), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L212)
- [`SetActivePage`](../../symbols/06.md#sym-063f726aeb7b310d1d553122ac31e5ecd8b87a9c): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L237), [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L246), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L257), [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L270), [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L282)
- [`SetCallPage`](../../symbols/3d.md#sym-3d78864be64fdd65b833b48b68d89b9bed7a7502): [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L284)
- [`SetCondition`](../../symbols/3e.md#sym-3e86ea4d8745cf93f14e3807ac0328e4af9b4fdd): [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L285)
- [`SetDialogue`](../../symbols/ef.md#sym-ef1cf3a478d279134b1ccf218b8f62e0496da786): [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L248)
- [`SetDialogueCase`](../../symbols/a7.md#sym-a76bc6908a709b82a058f86e6dd5831308c852a2): [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L260)
- [`SetFont`](../../symbols/92.md#sym-921c290870af9cccac4deb320de7b1112806efc5): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L198), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L203)
- [`SetModifyData`](../../symbols/05.md#sym-050a508a4b6851dafc4da50aff38d6a254a3d874): [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L273)
- [`SetSheetTab`](../../symbols/56.md#sym-56b5ead29609943cc08c7910583f21742a2e32e3): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L43), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L46)
- [`SetTalkData`](../../symbols/80.md#sym-80b87bc912bb62556ab99a36a6d5caa4d5e153bb): [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L272)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L91), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L109)
- [`UpdateItems`](../../symbols/3d.md#sym-3dccc638a648cf3c665c764b6ea0b886e7770225): [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L238)
- [`UpdateList`](../../symbols/06.md#sym-0673a8cdb91e4096768661cfaa22aaadcc7bf84e): [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L249)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L79), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L81), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L86), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L174)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L209)

## Lexical fallback (review macro or parser coverage)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L25) `CsheetWithTab::CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L126) `HBRUSH CsheetWithTab::CtlColor(CDC* pDc, UINT uCtlColor)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L128) `CWnd* pwndParent;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L129) `CDC* pdcParent;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L140) `BOOL CsheetWithTab::PreTranslateMessage(MSG* pMsg)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L154) `void CsheetWithTab::ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L227) `CNpcDialogueSet* CsheetWithTab::GetDialogueSet ()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L241) `void CsheetWithTab::ActiveActionPage ( CNpcDialogue* pNpcDialogue )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L252) `void CsheetWithTab::ActiveActionAnswer ( CNpcDialogueSet *pNpcDialogueSet, CNpcDialogueCase* pDialogueCase )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L265) `void CsheetWithTab::ActiveActionTalk ( int nCallPage, CNpcDialogueSet* pNpcDialogueSet, CNpcTalkControl* pTalkControl, BOOL bModify, SNpcTalk* pTalk )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.cpp#L277) `void CsheetWithTab::ActiveActionCondition ( int nCallPage, SNpcTalkCondition* pConditon )`
