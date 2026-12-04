# RanSource/EditorText/ipframe.cpp

Source: [RanSource/EditorText/ipframe.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp)

- Encoding: `utf-8-sig`; lines: 106
- Parsed function definitions: 6; syntax errors: 1
- Project membership: [RanSource/EditorText/EditorText.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L14) `EditorText.h` — relative-exact: [RanSource/EditorText/EditorText.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L15) `ipframe.h` — relative-exact: [RanSource/EditorText/ipframe.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h)

## Types, fields, declarations, enumerators and macros
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L18-L19) **preproc_def** `#define new DEBUG_NEW`
- [L36–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L36-L44) **declaration** `static UINT BASED_CODE buttons[] = { // same order as in the bitmap "<string>" ID_EDIT_CUT, ID_EDIT_COPY, ID_EDIT_PASTE, ID_SEPARATOR, ID_APP_ABOUT, };`

## Conditional compilation and directives
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L17) `#ifdef _DEBUG`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L18) `#define new DEBUG_NEW`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L19) `#endif`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L92) `#ifdef _DEBUG`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L103) `#endif`

## Function list
- [L49–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L49-L51) `CInPlaceFrame::CInPlaceFrame()` → [`CInPlaceFrame`](../../symbols/64.md#sym-6403e8d78757c59b1f9ebd6be97b022bdc2f0911)
- [L53–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L53-L55) `CInPlaceFrame::~CInPlaceFrame()` → [`~CInPlaceFrame`](../../symbols/08.md#sym-08962e73a945699cb7e3a5fa6bd415979ce104e8)
- [L57–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L57-L68) `int CInPlaceFrame::OnCreate(LPCREATESTRUCT lpCreateStruct)` → [`OnCreate`](../../symbols/ad.md#sym-ade6c2484f5a2eeeaea5406fc65de147dc40ebb2)
- [L72–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L72-L87) `BOOL CInPlaceFrame::OnCreateControlBars(CWnd* pWndFrame, CWnd* /*pWndDoc*/)` → [`OnCreateControlBars`](../../symbols/62.md#sym-6247375ceb5b14e970b9df42ebc599d5fabac460)
- [L93–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L93-L96) `void CInPlaceFrame::AssertValid() const` → [`AssertValid`](../../symbols/4f.md#sym-4f8da0361558ffe173e99f2accc413c8bb5a732f)
- [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L98-L101) `void CInPlaceFrame::Dump(CDumpContext& dc) const` → [`Dump`](../../symbols/d8.md#sym-d8d218c02974bb1de20e1d664e3a90526498d120)

### CInPlaceFrame::CInPlaceFrame — [L49–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L49-L51)

`CInPlaceFrame::CInPlaceFrame()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CInPlaceFrame::~CInPlaceFrame — [L53–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L53-L55)

`CInPlaceFrame::~CInPlaceFrame()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CInPlaceFrame::OnCreate — [L57–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L57-L68)

`int CInPlaceFrame::OnCreate(LPCREATESTRUCT lpCreateStruct)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L59) **binary_expression** `COleIPFrameWnd::OnCreate(lpCreateStruct) == -1`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L59) **call_expression** `COleIPFrameWnd::OnCreate(lpCreateStruct)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L59) **if_statement** `if (COleIPFrameWnd::OnCreate(lpCreateStruct) == -1)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L60) **return_statement** `return -1;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L62) **call_expression** `m_wndResizeBar.Create(this)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L62) **if_statement** `if (!m_wndResizeBar.Create(this))`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L62) **unary_expression** `!m_wndResizeBar.Create(this)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L64) **call_expression** `TRACE0("<string>")`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L65) **return_statement** `return -1;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L67) **return_statement** `return 0;`

### CInPlaceFrame::OnCreateControlBars — [L72–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L72-L87)

`BOOL CInPlaceFrame::OnCreateControlBars(CWnd* pWndFrame, CWnd* /*pWndDoc*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L75) **call_expression** `m_wndToolBar.Create(pWndFrame)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L75) **if_statement** `if (!m_wndToolBar.Create(pWndFrame) \|\| !m_wndToolBar.LoadBitmap(IDR_TEXTTYPE_INPLACE) \|\| !m_wndToolBar.SetButtons(buttons, sizeof(buttons)/sizeof(UINT)))`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L75) **unary_expression** `!m_wndToolBar.Create(pWndFrame)`
- [L75–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L75-L76) **binary_expression** `!m_wndToolBar.Create(pWndFrame) \|\| !m_wndToolBar.LoadBitmap(IDR_TEXTTYPE_INPLACE)`
- [L75–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L75-L78) **binary_expression** `!m_wndToolBar.Create(pWndFrame) \|\| !m_wndToolBar.LoadBitmap(IDR_TEXTTYPE_INPLACE) \|\| !m_wndToolBar.SetButtons(buttons, sizeof(buttons)/sizeof(UINT))`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L76) **call_expression** `m_wndToolBar.LoadBitmap(IDR_TEXTTYPE_INPLACE)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L76) **unary_expression** `!m_wndToolBar.LoadBitmap(IDR_TEXTTYPE_INPLACE)`
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L77-L78) **call_expression** `m_wndToolBar.SetButtons(buttons, sizeof(buttons)/sizeof(UINT))`
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L77-L78) **unary_expression** `!m_wndToolBar.SetButtons(buttons, sizeof(buttons)/sizeof(UINT))`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L78) **binary_expression** `sizeof(buttons)/sizeof(UINT)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L78) **sizeof_expression** `sizeof(UINT)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L78) **sizeof_expression** `sizeof(buttons)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L80) **call_expression** `TRACE0("<string>")`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L81) **return_statement** `return FALSE;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L85) **call_expression** `m_wndToolBar.SetOwner(this)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L86) **return_statement** `return TRUE;`

### CInPlaceFrame::AssertValid — [L93–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L93-L96)

`void CInPlaceFrame::AssertValid() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L95) **call_expression** `COleIPFrameWnd::AssertValid()`

### CInPlaceFrame::Dump — [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L98-L101)

`void CInPlaceFrame::Dump(CDumpContext& dc) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L100) **call_expression** `COleIPFrameWnd::Dump(dc)`

## Global, member initializer and inline expression evidence
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L24) **call_expression** `IMPLEMENT_DYNCREATE(CInPlaceFrame, COleIPFrameWnd)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L26) **call_expression** `BEGIN_MESSAGE_MAP(CInPlaceFrame, COleIPFrameWnd)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L28) **call_expression** `ON_WM_CREATE()`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L30) **call_expression** `END_MESSAGE_MAP()`
- [L36–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L36-L44) **init_declarator** `buttons[] = { // same order as in the bitmap "<string>" ID_EDIT_CUT, ID_EDIT_COPY, ID_EDIT_PASTE, ID_SEPARATOR, ID_APP_ABOUT, }`

## Call-name cross-reference candidates
- [`AssertValid`](../../symbols/4f.md#sym-4f8da0361558ffe173e99f2accc413c8bb5a732f): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L95)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L26)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L62), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L75)
- [`Dump`](../../symbols/d8.md#sym-d8d218c02974bb1de20e1d664e3a90526498d120): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L100)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L30)
- [`IMPLEMENT_DYNCREATE`](../../symbols/84.md#sym-84e042df9ce13fe2986194bc04575c885c2e6d36): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L24)
- [`LoadBitmap`](../../symbols/46.md#sym-465434108542a1d0327e1a37490e66ce48e664a8): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L76)
- [`ON_WM_CREATE`](../../symbols/13.md#sym-138a1299ee1f03dbc4cb0698068525df6e78f548): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L28)
- [`OnCreate`](../../symbols/ad.md#sym-ade6c2484f5a2eeeaea5406fc65de147dc40ebb2): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L59)
- [`SetButtons`](../../symbols/2f.md#sym-2f0c7adaf1b04df79929fcc833cca9ebe1d78533): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L77)
- [`SetOwner`](../../symbols/12.md#sym-12ca1ca85e825f749d092faee9a5ffa24af5dbed): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L85)
- [`TRACE0`](../../symbols/19.md#sym-19a5ae30757f96c766865b8c6576c69d1832412d): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L64), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L80)

## Lexical fallback (review macro or parser coverage)
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L72) `BOOL CInPlaceFrame::OnCreateControlBars(CWnd* pWndFrame, CWnd* )`

## Parser issue locations
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp#L36) ERROR
