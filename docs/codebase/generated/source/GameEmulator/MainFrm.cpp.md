# RanSource/GameEmulator/MainFrm.cpp

Source: [RanSource/GameEmulator/MainFrm.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp)

- Encoding: `utf-8-sig`; lines: 94
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/GameEmulator/GameEmulator.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulator.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L6) `GameEmulator.h` — relative-exact: [RanSource/GameEmulator/GameEmulator.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulator.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L7) `MainFrm.h` — relative-exact: [RanSource/GameEmulator/MainFrm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L11-L12) **preproc_def** `#define new DEBUG_NEW`
- [L22–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L22-L28) **declaration** `static UINT indicators[] = { ID_SEPARATOR, // status line indicator ID_INDICATOR_CAPS, ID_INDICATOR_NUM, ID_INDICATOR_SCRL, };`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L10) `#ifdef _DEBUG`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L11) `#define new DEBUG_NEW`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L12) `#endif`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L81) `#ifdef _DEBUG`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L91) `#endif`

## Function list
- [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L32-L35) `CMainFrame::CMainFrame()` → [`CMainFrame`](../../symbols/2f.md#sym-2f2c89b1f62d67315e8410464e098e974e49c2a2)
- [L37–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L37-L39) `CMainFrame::~CMainFrame()` → [`~CMainFrame`](../../symbols/04.md#sym-04f8ac43ca571bcd9882a838a4c8f17655c73069)
- [L41–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L41-L67) `int CMainFrame::OnCreate(LPCREATESTRUCT lpCreateStruct)` → [`OnCreate`](../../symbols/ad.md#sym-ade6c2484f5a2eeeaea5406fc65de147dc40ebb2)
- [L69–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L69-L77) `BOOL CMainFrame::PreCreateWindow(CREATESTRUCT& cs)` → [`PreCreateWindow`](../../symbols/af.md#sym-af5b4cafabdbdf1b9a95d40325a6ba81518b48fe)
- [L82–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L82-L85) `void CMainFrame::AssertValid() const` → [`AssertValid`](../../symbols/4f.md#sym-4f8da0361558ffe173e99f2accc413c8bb5a732f)
- [L87–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L87-L90) `void CMainFrame::Dump(CDumpContext& dc) const` → [`Dump`](../../symbols/d8.md#sym-d8d218c02974bb1de20e1d664e3a90526498d120)

### CMainFrame::CMainFrame — [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L32-L35)

`CMainFrame::CMainFrame()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CMainFrame::~CMainFrame — [L37–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L37-L39)

`CMainFrame::~CMainFrame()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CMainFrame::OnCreate — [L41–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L41-L67)

`int CMainFrame::OnCreate(LPCREATESTRUCT lpCreateStruct)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L43) **binary_expression** `CFrameWnd::OnCreate(lpCreateStruct) == -1`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L43) **call_expression** `CFrameWnd::OnCreate(lpCreateStruct)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L43) **if_statement** `if (CFrameWnd::OnCreate(lpCreateStruct) == -1)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L44) **return_statement** `return -1;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L46) **binary_expression** `WS_CHILD \| WS_VISIBLE`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L46) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L46) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L46) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L46) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L46) **binary_expression** `WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L46) **call_expression** `m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L46) **if_statement** `if (!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC) \|\| !m_wndToolBar.LoadToolBar(IDR_MAINFRAME))`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L46) **unary_expression** `!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC)`
- [L46–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L46-L47) **binary_expression** `!m_wndToolBar.CreateEx(this, TBSTYLE_FLAT, WS_CHILD \| WS_VISIBLE \| CBRS_TOP \| CBRS_GRIPPER \| CBRS_TOOLTIPS \| CBRS_FLYBY \| CBRS_SIZE_DYNAMIC) \|\| !m_wndToolBar.LoadToolBar(IDR_MAINFRAME)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L47) **call_expression** `m_wndToolBar.LoadToolBar(IDR_MAINFRAME)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L47) **unary_expression** `!m_wndToolBar.LoadToolBar(IDR_MAINFRAME)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L49) **call_expression** `TRACE0("<string>")`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L50) **return_statement** `return -1;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L53) **call_expression** `m_wndStatusBar.Create(this)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L53) **if_statement** `if (!m_wndStatusBar.Create(this))`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L53) **unary_expression** `!m_wndStatusBar.Create(this)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L55) **call_expression** `TRACE0("<string>")`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L56) **return_statement** `return -1;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L58) **binary_expression** `sizeof(indicators)/sizeof(UINT)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L58) **call_expression** `m_wndStatusBar.SetIndicators(indicators, sizeof(indicators)/sizeof(UINT))`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L58) **sizeof_expression** `sizeof(UINT)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L58) **sizeof_expression** `sizeof(indicators)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L66) **return_statement** `return 0;`

### CMainFrame::PreCreateWindow — [L69–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L69-L77)

`BOOL CMainFrame::PreCreateWindow(CREATESTRUCT& cs)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L71) **call_expression** `CFrameWnd::PreCreateWindow(cs)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L71) **if_statement** `if( !CFrameWnd::PreCreateWindow(cs) )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L71) **unary_expression** `!CFrameWnd::PreCreateWindow(cs)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L72) **return_statement** `return FALSE;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L76) **return_statement** `return TRUE;`

### CMainFrame::AssertValid — [L82–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L82-L85)

`void CMainFrame::AssertValid() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L84) **call_expression** `CFrameWnd::AssertValid()`

### CMainFrame::Dump — [L87–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L87-L90)

`void CMainFrame::Dump(CDumpContext& dc) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L89) **call_expression** `CFrameWnd::Dump(dc)`

## Global, member initializer and inline expression evidence
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L16) **call_expression** `IMPLEMENT_DYNCREATE(CMainFrame, CFrameWnd)`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L18) **call_expression** `BEGIN_MESSAGE_MAP(CMainFrame, CFrameWnd)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L19) **call_expression** `ON_WM_CREATE()`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L20) **call_expression** `END_MESSAGE_MAP()`
- [L22–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L22-L28) **init_declarator** `indicators[] = { ID_SEPARATOR, // status line indicator ID_INDICATOR_CAPS, ID_INDICATOR_NUM, ID_INDICATOR_SCRL, }`

## Call-name cross-reference candidates
- [`AssertValid`](../../symbols/4f.md#sym-4f8da0361558ffe173e99f2accc413c8bb5a732f): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L84)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L18)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L53)
- [`CreateEx`](../../symbols/8b.md#sym-8b4deb5925b01efde673580e7aeab91c1b7e2ae8): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L46)
- [`Dump`](../../symbols/d8.md#sym-d8d218c02974bb1de20e1d664e3a90526498d120): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L89)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L20)
- [`IMPLEMENT_DYNCREATE`](../../symbols/84.md#sym-84e042df9ce13fe2986194bc04575c885c2e6d36): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L16)
- [`LoadToolBar`](../../symbols/64.md#sym-64a76731a8364652323321561c553eccf287d90f): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L47)
- [`ON_WM_CREATE`](../../symbols/13.md#sym-138a1299ee1f03dbc4cb0698068525df6e78f548): [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L19)
- [`OnCreate`](../../symbols/ad.md#sym-ade6c2484f5a2eeeaea5406fc65de147dc40ebb2): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L43)
- [`PreCreateWindow`](../../symbols/af.md#sym-af5b4cafabdbdf1b9a95d40325a6ba81518b48fe): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L71)
- [`SetIndicators`](../../symbols/46.md#sym-46f6f80451f6bad94e0ad664e289b62bd1cd65ba): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L58)
- [`TRACE0`](../../symbols/19.md#sym-19a5ae30757f96c766865b8c6576c69d1832412d): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L49), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/MainFrm.cpp#L55)
