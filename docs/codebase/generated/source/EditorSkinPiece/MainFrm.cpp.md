# RanSource/EditorSkinPiece/MainFrm.cpp

Source: [RanSource/EditorSkinPiece/MainFrm.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp)

- Encoding: `utf-8-sig`; lines: 102
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L6) `EditorSkinPiece.h` — relative-exact: [RanSource/EditorSkinPiece/EditorSkinPiece.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L7) `MainFrm.h` — relative-exact: [RanSource/EditorSkinPiece/MainFrm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L11-L12) **preproc_def** `#define new DEBUG_NEW`
- [L24–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L24-L30) **declaration** `static UINT indicators[] = { ID_SEPARATOR, // status line indicator ID_INDICATOR_CAPS, ID_INDICATOR_NUM, ID_INDICATOR_SCRL, };`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L10) `#ifdef _DEBUG`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L11) `#define new DEBUG_NEW`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L12) `#endif`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L89) `#ifdef _DEBUG`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L99) `#endif`

## Function list
- [L34–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L34-L37) `CMainFrame::CMainFrame()` → [`CMainFrame`](../../symbols/2f.md#sym-2f2c89b1f62d67315e8410464e098e974e49c2a2)
- [L39–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L39-L41) `CMainFrame::~CMainFrame()` → [`~CMainFrame`](../../symbols/04.md#sym-04f8ac43ca571bcd9882a838a4c8f17655c73069)
- [L43–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L43-L75) `int CMainFrame::OnCreate(LPCREATESTRUCT lpCreateStruct)` → [`OnCreate`](../../symbols/ad.md#sym-ade6c2484f5a2eeeaea5406fc65de147dc40ebb2)
- [L77–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L77-L85) `BOOL CMainFrame::PreCreateWindow(CREATESTRUCT& cs)` → [`PreCreateWindow`](../../symbols/af.md#sym-af5b4cafabdbdf1b9a95d40325a6ba81518b48fe)
- [L90–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L90-L93) `void CMainFrame::AssertValid() const` → [`AssertValid`](../../symbols/4f.md#sym-4f8da0361558ffe173e99f2accc413c8bb5a732f)
- [L95–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L95-L98) `void CMainFrame::Dump(CDumpContext& dc) const` → [`Dump`](../../symbols/d8.md#sym-d8d218c02974bb1de20e1d664e3a90526498d120)

### CMainFrame::CMainFrame — [L34–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L34-L37)

`CMainFrame::CMainFrame()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CMainFrame::~CMainFrame — [L39–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L39-L41)

`CMainFrame::~CMainFrame()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CMainFrame::OnCreate — [L43–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L43-L75)

`int CMainFrame::OnCreate(LPCREATESTRUCT lpCreateStruct)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L45) **binary_expression** `CFrameWnd::OnCreate(lpCreateStruct) == -1`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L45) **call_expression** `CFrameWnd::OnCreate(lpCreateStruct)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L45) **if_statement** `if (CFrameWnd::OnCreate(lpCreateStruct) == -1)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L46) **return_statement** `return -1;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L48) **binary_expression** `WS_CHILD \| WS_VISIBLE`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L48) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L48) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L48) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L48) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L48) **call_expression** `m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L48) **if_statement** `if (!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC) \|\| !m_wndToolBar.LoadToolBar(IDR_MAINFRAME))`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L48) **unary_expression** `!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC)`
- [L48–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L48-L49) **binary_expression** `!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC) \|\| !m_wndToolBar.LoadToolBar(IDR_MAINFRAME)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L49) **call_expression** `m_wndToolBar.LoadToolBar(IDR_MAINFRAME)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L49) **unary_expression** `!m_wndToolBar.LoadToolBar(IDR_MAINFRAME)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L51) **call_expression** `TRACE0("<string>")`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L52) **return_statement** `return -1;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L55) **call_expression** `m_wndStatusBar.Create(this)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L55) **if_statement** `if (!m_wndStatusBar.Create(this))`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L55) **unary_expression** `!m_wndStatusBar.Create(this)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L57) **call_expression** `TRACE0("<string>")`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L58) **return_statement** `return -1;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L60) **binary_expression** `sizeof(indicators)/sizeof(UINT)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L60) **call_expression** `m_wndStatusBar.SetIndicators(indicators, sizeof(indicators)/sizeof(UINT))`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L60) **sizeof_expression** `sizeof(UINT)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L60) **sizeof_expression** `sizeof(indicators)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L62) **binary_expression** `CBRS_RIGHT \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L62) **binary_expression** `CBRS_RIGHT \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L62) **call_expression** `m_wndEditor.Create(this, IDD_DLG_MAIN, CBRS_RIGHT \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY, ID_VIEW_EDITORTOOLBAR )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L62) **if_statement** `if (!m_wndEditor.Create(this, IDD_DLG_MAIN, CBRS_RIGHT \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY, ID_VIEW_EDITORTOOLBAR ))`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L62) **unary_expression** `!m_wndEditor.Create(this, IDD_DLG_MAIN, CBRS_RIGHT \| /*CBRS_GRIPPER \|*/ CBRS_TOOLTIPS \| CBRS_FLYBY, ID_VIEW_EDITORTOOLBAR )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L64) **call_expression** `TRACE0("<string>")`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L65) **return_statement** `return -1;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L74) **return_statement** `return 0;`

### CMainFrame::PreCreateWindow — [L77–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L77-L85)

`BOOL CMainFrame::PreCreateWindow(CREATESTRUCT& cs)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L79) **call_expression** `CFrameWnd::PreCreateWindow(cs)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L79) **if_statement** `if( !CFrameWnd::PreCreateWindow(cs) )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L79) **unary_expression** `!CFrameWnd::PreCreateWindow(cs)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L80) **return_statement** `return FALSE;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L84) **return_statement** `return TRUE;`

### CMainFrame::AssertValid — [L90–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L90-L93)

`void CMainFrame::AssertValid() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L92) **call_expression** `CFrameWnd::AssertValid()`

### CMainFrame::Dump — [L95–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L95-L98)

`void CMainFrame::Dump(CDumpContext& dc) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L97) **call_expression** `CFrameWnd::Dump(dc)`

## Global, member initializer and inline expression evidence
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L16) **call_expression** `IMPLEMENT_DYNCREATE(CMainFrame, CFrameWnd)`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L18) **call_expression** `BEGIN_MESSAGE_MAP(CMainFrame, CFrameWnd)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L19) **call_expression** `ON_WM_CREATE()`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L20) **call_expression** `ON_COMMAND_EX(ID_VIEW_EDITORTOOLBAR, OnBarCheck)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L21) **call_expression** `ON_UPDATE_COMMAND_UI(ID_VIEW_EDITORTOOLBAR, OnUpdateControlBarMenu)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L22) **call_expression** `END_MESSAGE_MAP()`
- [L24–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L24-L30) **init_declarator** `indicators[] = { ID_SEPARATOR, // status line indicator ID_INDICATOR_CAPS, ID_INDICATOR_NUM, ID_INDICATOR_SCRL, }`

## Call-name cross-reference candidates
- [`AssertValid`](../../symbols/4f.md#sym-4f8da0361558ffe173e99f2accc413c8bb5a732f): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L92)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L18)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L55), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L62)
- [`CreateEx`](../../symbols/8b.md#sym-8b4deb5925b01efde673580e7aeab91c1b7e2ae8): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L48)
- [`Dump`](../../symbols/d8.md#sym-d8d218c02974bb1de20e1d664e3a90526498d120): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L97)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L22)
- [`IMPLEMENT_DYNCREATE`](../../symbols/84.md#sym-84e042df9ce13fe2986194bc04575c885c2e6d36): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L16)
- [`LoadToolBar`](../../symbols/64.md#sym-64a76731a8364652323321561c553eccf287d90f): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L49)
- [`ON_COMMAND_EX`](../../symbols/e8.md#sym-e8a43f597e488160363b0821563d72a3261baca9): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L20)
- [`ON_UPDATE_COMMAND_UI`](../../symbols/ee.md#sym-ee91bea0baf2b7137f02e23794bf6ce6473fb635): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L21)
- [`ON_WM_CREATE`](../../symbols/13.md#sym-138a1299ee1f03dbc4cb0698068525df6e78f548): [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L19)
- [`OnCreate`](../../symbols/ad.md#sym-ade6c2484f5a2eeeaea5406fc65de147dc40ebb2): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L45)
- [`PreCreateWindow`](../../symbols/af.md#sym-af5b4cafabdbdf1b9a95d40325a6ba81518b48fe): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L79)
- [`SetIndicators`](../../symbols/46.md#sym-46f6f80451f6bad94e0ad664e289b62bd1cd65ba): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L60)
- [`TRACE0`](../../symbols/19.md#sym-19a5ae30757f96c766865b8c6576c69d1832412d): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L51), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L57), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp#L64)
