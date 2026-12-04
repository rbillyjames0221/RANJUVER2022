# RanSource/Lib_Helper/BmpButton.cpp

Source: [RanSource/Lib_Helper/BmpButton.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp)

- Encoding: `cp949`; lines: 160
- Parsed function definitions: 11; syntax errors: 0
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L5) `BmpButton.h` — relative-exact: [RanSource/Lib_Helper/BmpButton.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.h)

## Types, fields, declarations, enumerators and macros
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L8-L9) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L7) `#ifdef _DEBUG`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L8) `#define new DEBUG_NEW`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L9) `#endif`

## Function list
- [L14–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L14-L18) `CBmpButton::CBmpButton()` → [`CBmpButton`](../../symbols/d8.md#sym-d82c039874535afba850cb488020328a3e322880)
- [L20–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L20-L22) `CBmpButton::~CBmpButton()` → [`~CBmpButton`](../../symbols/e0.md#sym-e040e5c923a7d7d57cdbf403361efb037f301fd1)
- [L34–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L34-L50) `void CBmpButton::SetBitmap (UINT nIDResourceUp,UINT nIDResourceDn)` → [`SetBitmap`](../../symbols/0e.md#sym-0ee761c372ba61c3f9b0153f9c859ab0f45d1604)
- [L52–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L52-L80) `void CBmpButton::DrawItem(LPDRAWITEMSTRUCT lpDrawItemStruct)` → [`DrawItem`](../../symbols/eb.md#sym-eb345a9a30fe25f862469b553e8b63baa84b7310)
- [L82–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L82-L89) `BOOL CBmpButton::DestroyWindow()` → [`DestroyWindow`](../../symbols/8c.md#sym-8c13ab8d1e1e9cb414fd9695011b4351ec1ad441)
- [L91–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L91-L100) `BOOL CBmpButton::PreTranslateMessage(MSG* pMsg)` → [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746)
- [L102–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L102-L128) `void CBmpButton::OnMouseMove(UINT nFlags, CPoint point)` → [`OnMouseMove`](../../symbols/8e.md#sym-8e355ca5ee4cc8298f634fa33c4d68201af06211)
- [L130–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L130-L137) `void CBmpButton::OnMouseEnter ( void )` → [`OnMouseEnter`](../../symbols/ae.md#sym-aeebd5451cd610fd41b563142b1715878fb6841e)
- [L139–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L139-L146) `void CBmpButton::OnMouseLeave ( void )` → [`OnMouseLeave`](../../symbols/c7.md#sym-c7262ac1109aacdeca01f92a9a0634d89690f3ef)
- [L148–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L148-L154) `void CBmpButton::OnLButtonUp(UINT nFlags, CPoint point)` → [`OnLButtonUp`](../../symbols/fd.md#sym-fdad8c702551068c02ee879bb2de18eb3dd1f267)
- [L156–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L156-L160) `void CBmpButton::SetMouseState ( int nState )` → [`SetMouseState`](../../symbols/d2.md#sym-d29bb29249b79aa079f3d727a89ec3eedb92a03d)

### CBmpButton::CBmpButton — [L14–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L14-L18)

`CBmpButton::CBmpButton()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L16) **assignment_expression** `m_MouseState = eBUTTON_NORMAL`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L17) **assignment_expression** `m_bMouseTracking = FALSE`

### CBmpButton::~CBmpButton — [L20–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L20-L22)

`CBmpButton::~CBmpButton()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CBmpButton::SetBitmap — [L34–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L34-L50)

`void CBmpButton::SetBitmap (UINT nIDResourceUp,UINT nIDResourceDn)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L36) **if_statement** `if(m_bmpUp.m_hObject)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L37) **call_expression** `m_bmpUp.DeleteObject()`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L38) **call_expression** `m_bmpUp.LoadBitmap(nIDResourceUp)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L40) **call_expression** `GetDC()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L40) **call_expression** `m_UpMemDC.CreateCompatibleDC ( GetDC() )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L41) **assignment_expression** `m_pUpOldBitmap = (CBitmap *) m_UpMemDC.SelectObject(&m_bmpUp)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L41) **call_expression** `m_UpMemDC.SelectObject(&m_bmpUp)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L41) **cast_expression** `(CBitmap *) m_UpMemDC.SelectObject(&m_bmpUp)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L44) **if_statement** `if(m_bmpDn.m_hObject)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L45) **call_expression** `m_bmpDn.DeleteObject()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L46) **call_expression** `m_bmpDn.LoadBitmap(nIDResourceDn)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L48) **call_expression** `GetDC()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L48) **call_expression** `m_DnMemDC.CreateCompatibleDC ( GetDC() )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L49) **assignment_expression** `m_pDnOldBitmap = (CBitmap *) m_DnMemDC.SelectObject(&m_bmpDn)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L49) **call_expression** `m_DnMemDC.SelectObject(&m_bmpDn)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L49) **cast_expression** `(CBitmap *) m_DnMemDC.SelectObject(&m_bmpDn)`

### CBmpButton::DrawItem — [L52–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L52-L80)

`void CBmpButton::DrawItem(LPDRAWITEMSTRUCT lpDrawItemStruct)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L55) **binary_expression** `lpDrawItemStruct->CtlType == ODT_BUTTON`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L55) **call_expression** `ASSERT(lpDrawItemStruct->CtlType == ODT_BUTTON)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L58) **binary_expression** `m_MouseState == eBUTTON_HOVER`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L58) **if_statement** `if ( m_MouseState == eBUTTON_HOVER ) // if ( lpDrawItemStruct->itemState & ODS_SELECTED )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L61) **call_expression** `GetDC()`
- [L61–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L61-L64) **call_expression** `GetDC()->BitBlt ( lpDrawItemStruct->rcItem.left, lpDrawItemStruct->rcItem.top, lpDrawItemStruct->rcItem.right - lpDrawItemStruct->rcItem.left, lpDrawItemStruct->rcItem.bottom - lpDrawItemStruct->rcItem.top, &m_DnMemDC, 0, 0, SRCCOPY )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L62) **binary_expression** `lpDrawItemStruct->rcItem.right - lpDrawItemStruct->rcItem.left`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L63) **binary_expression** `lpDrawItemStruct->rcItem.bottom - lpDrawItemStruct->rcItem.top`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L75) **call_expression** `GetDC()`
- [L75–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L75-L78) **call_expression** `GetDC()->BitBlt ( lpDrawItemStruct->rcItem.left, lpDrawItemStruct->rcItem.top, lpDrawItemStruct->rcItem.right - lpDrawItemStruct->rcItem.left, lpDrawItemStruct->rcItem.bottom - lpDrawItemStruct->rcItem.top, &m_UpMemDC, 0, 0, SRCCOPY )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L76) **binary_expression** `lpDrawItemStruct->rcItem.right - lpDrawItemStruct->rcItem.left`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L77) **binary_expression** `lpDrawItemStruct->rcItem.bottom - lpDrawItemStruct->rcItem.top`

### CBmpButton::DestroyWindow — [L82–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L82-L89)

`BOOL CBmpButton::DestroyWindow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L85) **call_expression** `m_UpMemDC.SelectObject(m_pUpOldBitmap)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L86) **call_expression** `m_DnMemDC.SelectObject(m_pDnOldBitmap)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L88) **call_expression** `CButton::DestroyWindow()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L88) **return_statement** `return CButton::DestroyWindow();`

### CBmpButton::PreTranslateMessage — [L91–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L91-L100)

`BOOL CBmpButton::PreTranslateMessage(MSG* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L94) **binary_expression** `pMsg->message == WM_LBUTTONDBLCLK`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L94) **if_statement** `if ( pMsg->message == WM_LBUTTONDBLCLK )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L96) **assignment_expression** `pMsg->message = WM_LBUTTONDOWN`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L99) **call_expression** `CButton::PreTranslateMessage(pMsg)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L99) **return_statement** `return CButton::PreTranslateMessage(pMsg);`

### CBmpButton::OnMouseMove — [L102–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L102-L128)

`void CBmpButton::OnMouseMove(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L105) **call_expression** `CButton::OnMouseMove(nFlags, point)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L112) **binary_expression** `!m_bMouseTracking \|\| GetCapture() != this`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L112) **binary_expression** `( !m_bMouseTracking \|\| GetCapture() != this ) && ( m_MouseState == eBUTTON_NORMAL )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L112) **binary_expression** `GetCapture() != this`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L112) **binary_expression** `m_MouseState == eBUTTON_NORMAL`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L112) **call_expression** `GetCapture()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L112) **if_statement** `if ( ( !m_bMouseTracking \|\| GetCapture() != this ) && ( m_MouseState == eBUTTON_NORMAL ) )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L112) **unary_expression** `!m_bMouseTracking`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L114) **call_expression** `OnMouseEnter ()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L118) **binary_expression** `m_MouseState == eBUTTON_HOVER`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L118) **if_statement** `if ( m_MouseState == eBUTTON_HOVER )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L121) **call_expression** `GetClientRect ( &rc )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L122) **call_expression** `rc.PtInRect ( point )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L122) **if_statement** `if ( !rc.PtInRect ( point ) )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L122) **unary_expression** `!rc.PtInRect ( point )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L124) **call_expression** `OnMouseLeave ()`

### CBmpButton::OnMouseEnter — [L130–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L130-L137)

`void CBmpButton::OnMouseEnter ( void )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L132) **assignment_expression** `m_bMouseTracking = TRUE`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L133) **assignment_expression** `m_MouseState = eBUTTON_HOVER`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L135) **call_expression** `SetCapture ()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L136) **call_expression** `Invalidate ()`

### CBmpButton::OnMouseLeave — [L139–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L139-L146)

`void CBmpButton::OnMouseLeave ( void )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L141) **assignment_expression** `m_bMouseTracking = FALSE`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L142) **assignment_expression** `m_MouseState = eBUTTON_NORMAL`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L144) **call_expression** `Invalidate ()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L145) **call_expression** `ReleaseCapture()`

### CBmpButton::OnLButtonUp — [L148–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L148-L154)

`void CBmpButton::OnLButtonUp(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L151) **assignment_expression** `m_MouseState = eBUTTON_NORMAL`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L153) **call_expression** `CButton::OnLButtonUp(nFlags, point)`

### CBmpButton::SetMouseState — [L156–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L156-L160)

`void CBmpButton::SetMouseState ( int nState )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L158) **assignment_expression** `m_MouseState = nState`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L159) **call_expression** `Invalidate ()`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L13) **call_expression** `IMPLEMENT_DYNAMIC(CBmpButton, CButton)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L25) **call_expression** `BEGIN_MESSAGE_MAP(CBmpButton, CButton)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L26) **call_expression** `ON_WM_MOUSEMOVE()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L27) **call_expression** `ON_WM_LBUTTONUP()`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L28) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L55)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L25)
- [`BitBlt`](../../symbols/ef.md#sym-ef04d99519f916726cba31d88e4525ee1ceb8a90): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L61), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L75)
- [`CreateCompatibleDC`](../../symbols/23.md#sym-23b5b23ac173fb6124a8d363ab25b0ca8542ccae): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L40), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L48)
- [`DeleteObject`](../../symbols/a9.md#sym-a91593f68233e0621ab90da126db0c60e234af92): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L37), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L45)
- [`DestroyWindow`](../../symbols/8c.md#sym-8c13ab8d1e1e9cb414fd9695011b4351ec1ad441): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L88)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L28)
- [`GetCapture`](../../symbols/53.md#sym-53542a59a3b31a32ba97ea822bb2c861da6f3b09): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L112)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L121)
- [`GetDC`](../../symbols/ec.md#sym-ec6b18272d100c2c9393e38b888d139e0d1f66a6): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L40), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L48), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L61), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L75)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L13)
- [`Invalidate`](../../symbols/0b.md#sym-0bde7e36163179ad70bc8cceff83e36a122cef08): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L136), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L144), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L159)
- [`LoadBitmap`](../../symbols/46.md#sym-465434108542a1d0327e1a37490e66ce48e664a8): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L38), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L46)
- [`ON_WM_LBUTTONUP`](../../symbols/a8.md#sym-a8301b95aab059020dcf591cfed7e059addbdb1a): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L27)
- [`ON_WM_MOUSEMOVE`](../../symbols/8b.md#sym-8bdb4bc243473ffefcb3ed17230a1be087bb327a): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L26)
- [`OnLButtonUp`](../../symbols/fd.md#sym-fdad8c702551068c02ee879bb2de18eb3dd1f267): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L153)
- [`OnMouseEnter`](../../symbols/ae.md#sym-aeebd5451cd610fd41b563142b1715878fb6841e): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L114)
- [`OnMouseLeave`](../../symbols/c7.md#sym-c7262ac1109aacdeca01f92a9a0634d89690f3ef): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L124)
- [`OnMouseMove`](../../symbols/8e.md#sym-8e355ca5ee4cc8298f634fa33c4d68201af06211): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L105)
- [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L99)
- [`PtInRect`](../../symbols/0a.md#sym-0a3d0b05f4d49362f35798fa81f05e6139748f4a): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L122)
- [`ReleaseCapture`](../../symbols/d0.md#sym-d07f04818289ad3cfb38f9d5a93f3d16c6beb05f): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L145)
- [`SelectObject`](../../symbols/a1.md#sym-a1febeacddc26412a79f1f9ea7f225f5cf2835f9): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L41), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L49), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L85), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L86)
- [`SetCapture`](../../symbols/8e.md#sym-8e8543b6d80698cbd372b19493a1b8b0cd939154): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L135)

## Lexical fallback (review macro or parser coverage)
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L73) `else`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L91) `BOOL CBmpButton::PreTranslateMessage(MSG* pMsg)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/BmpButton.cpp#L116) `else`
