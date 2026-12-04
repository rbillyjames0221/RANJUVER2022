# RanSource/EditorLevel/MainFrm.cpp

Source: [RanSource/EditorLevel/MainFrm.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp)

- Encoding: `utf-8-sig`; lines: 104
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/EditorLevel/EditorLevel.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L6) `EditorLevel.h` — relative-exact: [RanSource/EditorLevel/EditorLevel.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L7) `MainFrm.h` — relative-exact: [RanSource/EditorLevel/MainFrm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.h)

## Types, fields, declarations, enumerators and macros
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L12-L13) **preproc_def** `#define new DEBUG_NEW`
- [L25–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L25-L31) **declaration** `static UINT indicators[] = { ID_SEPARATOR, // status line indicator ID_INDICATOR_CAPS, ID_INDICATOR_NUM, ID_INDICATOR_SCRL, };`

## Conditional compilation and directives
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L11) `#ifdef _DEBUG`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L12) `#define new DEBUG_NEW`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L13) `#endif`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L91) `#ifdef _DEBUG`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L101) `#endif`

## Function list
- [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L35-L38) `CMainFrame::CMainFrame()` → [`CMainFrame`](../../symbols/2f.md#sym-2f2c89b1f62d67315e8410464e098e974e49c2a2)
- [L40–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L40-L42) `CMainFrame::~CMainFrame()` → [`~CMainFrame`](../../symbols/04.md#sym-04f8ac43ca571bcd9882a838a4c8f17655c73069)
- [L44–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L44-L77) `int CMainFrame::OnCreate(LPCREATESTRUCT lpCreateStruct)` → [`OnCreate`](../../symbols/ad.md#sym-ade6c2484f5a2eeeaea5406fc65de147dc40ebb2)
- [L79–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L79-L87) `BOOL CMainFrame::PreCreateWindow(CREATESTRUCT& cs)` → [`PreCreateWindow`](../../symbols/af.md#sym-af5b4cafabdbdf1b9a95d40325a6ba81518b48fe)
- [L92–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L92-L95) `void CMainFrame::AssertValid() const` → [`AssertValid`](../../symbols/4f.md#sym-4f8da0361558ffe173e99f2accc413c8bb5a732f)
- [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L97-L100) `void CMainFrame::Dump(CDumpContext& dc) const` → [`Dump`](../../symbols/d8.md#sym-d8d218c02974bb1de20e1d664e3a90526498d120)

### CMainFrame::CMainFrame — [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L35-L38)

`CMainFrame::CMainFrame()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CMainFrame::~CMainFrame — [L40–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L40-L42)

`CMainFrame::~CMainFrame()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CMainFrame::OnCreate — [L44–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L44-L77)

`int CMainFrame::OnCreate(LPCREATESTRUCT lpCreateStruct)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L46) **binary_expression** `CFrameWnd::OnCreate(lpCreateStruct) == -1`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L46) **call_expression** `CFrameWnd::OnCreate(lpCreateStruct)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L46) **if_statement** `if (CFrameWnd::OnCreate(lpCreateStruct) == -1)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L47) **return_statement** `return -1;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L49) **binary_expression** `WS_CHILD \| WS_VISIBLE`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L49) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L49) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L49) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L49) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L49) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L49) **call_expression** `m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L49) **if_statement** `if (!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC) \|\| !m_wndToolBar.LoadToolBar(IDR_MAINFRAME))`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L49) **unary_expression** `!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC)`
- [L49–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L49-L50) **binary_expression** `!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC) \|\| !m_wndToolBar.LoadToolBar(IDR_MAINFRAME)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L50) **call_expression** `m_wndToolBar.LoadToolBar(IDR_MAINFRAME)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L50) **unary_expression** `!m_wndToolBar.LoadToolBar(IDR_MAINFRAME)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L52) **call_expression** `TRACE0("<string>")`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L53) **return_statement** `return -1;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L56) **call_expression** `m_wndStatusBar.Create(this)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L56) **if_statement** `if (!m_wndStatusBar.Create(this))`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L56) **unary_expression** `!m_wndStatusBar.Create(this)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L58) **call_expression** `TRACE0("<string>")`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L59) **return_statement** `return -1;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L61) **binary_expression** `sizeof(indicators)/sizeof(UINT)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L61) **call_expression** `m_wndStatusBar.SetIndicators(indicators, sizeof(indicators)/sizeof(UINT))`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L61) **sizeof_expression** `sizeof(UINT)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L61) **sizeof_expression** `sizeof(indicators)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L63) **binary_expression** `CBRS_RIGHT \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L63) **binary_expression** `CBRS_RIGHT \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L63) **call_expression** `m_wndEditor.Create(this, IDD_DLG_MAIN, CBRS_RIGHT \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY, ID_VIEW_EDITORTOOLBAR )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L63) **if_statement** `if (!m_wndEditor.Create(this, IDD_DLG_MAIN, CBRS_RIGHT \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY, ID_VIEW_EDITORTOOLBAR ))`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L63) **unary_expression** `!m_wndEditor.Create(this, IDD_DLG_MAIN, CBRS_RIGHT \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY, ID_VIEW_EDITORTOOLBAR )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L65) **call_expression** `TRACE0("<string>")`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L66) **return_statement** `return -1;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L76) **return_statement** `return 0;`

### CMainFrame::PreCreateWindow — [L79–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L79-L87)

`BOOL CMainFrame::PreCreateWindow(CREATESTRUCT& cs)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L81) **call_expression** `CFrameWnd::PreCreateWindow(cs)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L81) **if_statement** `if( !CFrameWnd::PreCreateWindow(cs) )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L81) **unary_expression** `!CFrameWnd::PreCreateWindow(cs)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L82) **return_statement** `return FALSE;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L86) **return_statement** `return TRUE;`

### CMainFrame::AssertValid — [L92–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L92-L95)

`void CMainFrame::AssertValid() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L94) **call_expression** `CFrameWnd::AssertValid()`

### CMainFrame::Dump — [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L97-L100)

`void CMainFrame::Dump(CDumpContext& dc) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L99) **call_expression** `CFrameWnd::Dump(dc)`

## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L17) **call_expression** `IMPLEMENT_DYNCREATE(CMainFrame, CFrameWnd)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L19) **call_expression** `BEGIN_MESSAGE_MAP(CMainFrame, CFrameWnd)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L20) **call_expression** `ON_WM_CREATE()`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L21) **call_expression** `ON_COMMAND_EX(ID_VIEW_EDITORTOOLBAR, OnBarCheck)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L22) **call_expression** `ON_UPDATE_COMMAND_UI(ID_VIEW_EDITORTOOLBAR, OnUpdateControlBarMenu)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L23) **call_expression** `END_MESSAGE_MAP()`
- [L25–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L25-L31) **init_declarator** `indicators[] = { ID_SEPARATOR, // status line indicator ID_INDICATOR_CAPS, ID_INDICATOR_NUM, ID_INDICATOR_SCRL, }`

## Call-name cross-reference candidates
- [`AssertValid`](../../symbols/4f.md#sym-4f8da0361558ffe173e99f2accc413c8bb5a732f): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L94)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L19)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L56), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L63)
- [`CreateEx`](../../symbols/8b.md#sym-8b4deb5925b01efde673580e7aeab91c1b7e2ae8): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L49)
- [`Dump`](../../symbols/d8.md#sym-d8d218c02974bb1de20e1d664e3a90526498d120): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L99)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L23)
- [`IMPLEMENT_DYNCREATE`](../../symbols/84.md#sym-84e042df9ce13fe2986194bc04575c885c2e6d36): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L17)
- [`LoadToolBar`](../../symbols/64.md#sym-64a76731a8364652323321561c553eccf287d90f): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L50)
- [`ON_COMMAND_EX`](../../symbols/e8.md#sym-e8a43f597e488160363b0821563d72a3261baca9): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L21)
- [`ON_UPDATE_COMMAND_UI`](../../symbols/ee.md#sym-ee91bea0baf2b7137f02e23794bf6ce6473fb635): [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L22)
- [`ON_WM_CREATE`](../../symbols/13.md#sym-138a1299ee1f03dbc4cb0698068525df6e78f548): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L20)
- [`OnCreate`](../../symbols/ad.md#sym-ade6c2484f5a2eeeaea5406fc65de147dc40ebb2): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L46)
- [`PreCreateWindow`](../../symbols/af.md#sym-af5b4cafabdbdf1b9a95d40325a6ba81518b48fe): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L81)
- [`SetIndicators`](../../symbols/46.md#sym-46f6f80451f6bad94e0ad664e289b62bd1cd65ba): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L61)
- [`TRACE0`](../../symbols/19.md#sym-19a5ae30757f96c766865b8c6576c69d1832412d): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L52), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L58), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp#L65)
