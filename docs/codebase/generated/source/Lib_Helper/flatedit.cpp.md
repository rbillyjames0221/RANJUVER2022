# RanSource/Lib_Helper/flatedit.cpp

Source: [RanSource/Lib_Helper/flatedit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp)

- Encoding: `utf-8-sig`; lines: 220
- Parsed function definitions: 10; syntax errors: 0
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L5) `FlatEdit.h` — relative-casefold: [RanSource/Lib_Helper/flatedit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.h)

## Types, fields, declarations, enumerators and macros
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L8-L9) **preproc_def** `#define new DEBUG_NEW`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L11) **declaration** `extern CWinApp theApp;`

## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L7) `#ifdef _DEBUG`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L8) `#define new DEBUG_NEW`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L9) `#endif`

## Function list
- [L15–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L15-L26) `CFlatEdit::CFlatEdit()` → [`CFlatEdit`](../../symbols/3f.md#sym-3f1213b96d1ef1e0cbb57d78721be6836a153190)
- [L28–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L28-L30) `CFlatEdit::~CFlatEdit()` → [`~CFlatEdit`](../../symbols/37.md#sym-37a8daca0125cbced003d3b8b70c912e88e34fe4)
- [L46–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L46-L50) `void CFlatEdit::OnMouseMove(UINT nFlags, CPoint point)` → [`OnMouseMove`](../../symbols/8e.md#sym-8e355ca5ee4cc8298f634fa33c4d68201af06211)
- [L52–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L52-L56) `void CFlatEdit::OnLButtonDown(UINT nFlags, CPoint point)` → [`OnLButtonDown`](../../symbols/3e.md#sym-3eebe818e6401b6b5488490a3ab7ec5d1caaf94e)
- [L58–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L58-L62) `void CFlatEdit::OnLButtonUp(UINT nFlags, CPoint point)` → [`OnLButtonUp`](../../symbols/fd.md#sym-fdad8c702551068c02ee879bb2de18eb3dd1f267)
- [L64–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L64-L85) `void CFlatEdit::OnTimer(UINT nIDEvent)` → [`OnTimer`](../../symbols/3d.md#sym-3d5441d0bbff0f8d768de0b1760ce311173b318d)
- [L87–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L87-L92) `void CFlatEdit::OnPaint()` → [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca)
- [L96–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L96-L104) `void CFlatEdit::OnSysColorChange()` → [`OnSysColorChange`](../../symbols/b5.md#sym-b516f92d34821c2d4e705891c29d70f6afd32e4f)
- [L106–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L106-L215) `void CFlatEdit::DrawEdit(int style, COLORREF clrTopLeft, COLORREF clrBottomRight)` → [`DrawEdit`](../../symbols/2d.md#sym-2d763ce83e79893876b5c3f4b8375bec6f889862)
- [L217–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L217-L220) `void CFlatEdit::SetIndent(int margin)` → [`SetIndent`](../../symbols/b5.md#sym-b5d32a80f44ce4305579818626acbe93f86283f5)

### CFlatEdit::CFlatEdit — [L15–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L15-L26)

`CFlatEdit::CFlatEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L18) **assignment_expression** `m_clrHilite = GetSysColor(COLOR_BTNHIGHLIGHT)`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L18) **call_expression** `GetSysColor(COLOR_BTNHIGHLIGHT)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L19) **assignment_expression** `m_clrShadow = GetSysColor(COLOR_BTNSHADOW)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L19) **call_expression** `GetSysColor(COLOR_BTNSHADOW)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L20) **assignment_expression** `m_clrDkShad = GetSysColor(COLOR_3DDKSHADOW)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L20) **call_expression** `GetSysColor(COLOR_3DDKSHADOW)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L21) **assignment_expression** `m_clrButton = GetSysColor(COLOR_BTNFACE)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L21) **call_expression** `GetSysColor(COLOR_BTNFACE)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L22) **assignment_expression** `m_bDrawGripper = TRUE`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L23) **assignment_expression** `m_bDrawSeperator = TRUE`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L24) **assignment_expression** `m_bFlatStyle = TRUE`

### CFlatEdit::~CFlatEdit — [L28–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L28-L30)

`CFlatEdit::~CFlatEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CFlatEdit::OnMouseMove — [L46–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L46-L50)

`void CFlatEdit::OnMouseMove(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L48) **call_expression** `SetTimer(1, 10, NULL)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L49) **call_expression** `CEdit::OnMouseMove(nFlags, point)`

### CFlatEdit::OnLButtonDown — [L52–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L52-L56)

`void CFlatEdit::OnLButtonDown(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L54) **assignment_expression** `m_bLBtnDown = true`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L55) **call_expression** `CEdit::OnLButtonDown(nFlags, point)`

### CFlatEdit::OnLButtonUp — [L58–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L58-L62)

`void CFlatEdit::OnLButtonUp(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L60) **assignment_expression** `m_bLBtnDown = false`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L61) **call_expression** `CEdit::OnLButtonUp(nFlags, point)`

### CFlatEdit::OnTimer — [L64–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L64-L85)

`void CFlatEdit::OnTimer(UINT nIDEvent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L67) **call_expression** `GetCursorPos(&pt)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L69) **call_expression** `GetWindowRect(&rcItem)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L71) **init_declarator** `bPainted = false`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L73) **call_expression** `rcItem.PtInRect(pt)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L73) **if_statement** `if(!rcItem.PtInRect(pt))`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L73) **unary_expression** `!rcItem.PtInRect(pt)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L74) **call_expression** `KillTimer(1)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L75) **call_expression** `DrawEdit(FE_MOUSEOUT, m_clrButton, m_clrButton)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L76) **return_statement** `return;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L79) **call_expression** `DrawEdit(FE_MOUSEOVER, m_clrShadow, m_clrHilite)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L84) **call_expression** `CEdit::OnTimer(nIDEvent)`

### CFlatEdit::OnPaint — [L87–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L87-L92)

`void CFlatEdit::OnPaint()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L89) **call_expression** `Default()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L90) **call_expression** `DrawEdit(FE_MOUSEOUT, m_clrButton, m_clrButton)`

### CFlatEdit::OnSysColorChange — [L96–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L96-L104)

`void CFlatEdit::OnSysColorChange()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L98) **call_expression** `CEdit::OnSysColorChange()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L99) **assignment_expression** `m_clrHilite = GetSysColor(COLOR_BTNHIGHLIGHT)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L99) **call_expression** `GetSysColor(COLOR_BTNHIGHLIGHT)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L100) **assignment_expression** `m_clrShadow = GetSysColor(COLOR_BTNSHADOW)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L100) **call_expression** `GetSysColor(COLOR_BTNSHADOW)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L101) **assignment_expression** `m_clrDkShad = GetSysColor(COLOR_3DDKSHADOW)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L101) **call_expression** `GetSysColor(COLOR_3DDKSHADOW)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L102) **assignment_expression** `m_clrButton = GetSysColor(COLOR_BTNFACE)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L102) **call_expression** `GetSysColor(COLOR_BTNFACE)`

### CFlatEdit::DrawEdit — [L106–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L106-L215)

`void CFlatEdit::DrawEdit(int style, COLORREF clrTopLeft, COLORREF clrBottomRight)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L112) **call_expression** `GetClientRect(&rcItem)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L113) **call_expression** `GetClientRect(&rcGripper)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L114) **call_expression** `GetClientRect(&rcSeperator)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L116) **call_expression** `GetDC()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L116) **init_declarator** `* pDC = GetDC()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L118) **assignment_expression** `clrBlack = RGB(0, 0, 0)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L118) **call_expression** `RGB(0, 0, 0)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L120) **if_statement** `if(m_bFlatStyle)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L122) **call_expression** `pDC->Draw3dRect(rcItem, clrTopLeft, clrBottomRight)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L123) **call_expression** `rcItem.InflateRect(1,1)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L125) **call_expression** `IsWindowEnabled()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L125) **if_statement** `if (!IsWindowEnabled())`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L125) **unary_expression** `!IsWindowEnabled()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L126) **call_expression** `pDC->Draw3dRect(rcItem, m_clrHilite, m_clrHilite)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L130) **call_expression** `pDC->Draw3dRect(rcItem, m_clrButton, m_clrButton)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L133) **call_expression** `rcItem.InflateRect(1,1)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L134) **call_expression** `pDC->Draw3dRect(rcItem, m_clrButton, m_clrButton)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L135) **call_expression** `rcItem.InflateRect(1,1)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L136) **call_expression** `pDC->Draw3dRect(rcItem, m_clrButton, m_clrButton)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L137) **call_expression** `rcItem.InflateRect(1,1)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L138) **call_expression** `pDC->Draw3dRect(rcItem, m_clrButton, m_clrButton)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L140) **call_expression** `rcItem.DeflateRect(4, 4)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L142) **if_statement** `if(m_bDrawGripper)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L144) **assignment_expression** `rcGripper.top = rcItem.top`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L145) **assignment_expression** `rcGripper.bottom = rcItem.bottom`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L146) **assignment_expression** `rcGripper.left -= 4`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L147) **assignment_expression** `rcGripper.right = rcGripper.left +2`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L147) **binary_expression** `rcGripper.left +2`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L148) **call_expression** `pDC->Draw3dRect(rcGripper, m_clrHilite, m_clrShadow)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L149) **assignment_expression** `rcGripper.left -= 3`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L150) **assignment_expression** `rcGripper.right = rcGripper.left +2`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L150) **binary_expression** `rcGripper.left +2`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L151) **call_expression** `pDC->Draw3dRect(rcGripper, m_clrHilite, m_clrShadow)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L153) **if_statement** `if(m_bDrawSeperator)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L155) **assignment_expression** `rcSeperator.top = rcItem.top`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L156) **assignment_expression** `rcSeperator.bottom = rcItem.bottom`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L157) **assignment_expression** `rcSeperator.left = rcItem.right + 2`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L157) **binary_expression** `rcItem.right + 2`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L158) **assignment_expression** `rcSeperator.right = rcSeperator.left + 2`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L158) **binary_expression** `rcSeperator.left + 2`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L159) **call_expression** `pDC->Draw3dRect(rcSeperator, m_clrShadow, m_clrHilite)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L163) **call_expression** `IsWindowEnabled()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L163) **if_statement** `if (!IsWindowEnabled())`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L163) **unary_expression** `!IsWindowEnabled()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L164) **return_statement** `return;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L169) **binary_expression** `style == FE_MOUSEOVER`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L169) **if_statement** `if(style == FE_MOUSEOVER)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L171) **call_expression** `pDC->Draw3dRect(rcItem, m_clrButton, m_clrButton)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L172) **assignment_expression** `rcItem.top -= 1`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L173) **assignment_expression** `rcItem.left -= 1`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L174) **assignment_expression** `rcItem.bottom += 1`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L175) **assignment_expression** `rcItem.right += 1`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L176) **call_expression** `pDC->Draw3dRect(rcItem, m_clrShadow, m_clrHilite)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L181) **call_expression** `pDC->Draw3dRect(rcItem, clrBlack, clrBlack)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L182) **call_expression** `rcItem.InflateRect(1, 1)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L183) **call_expression** `pDC->Draw3dRect(rcItem, clrBlack, clrBlack)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L184) **call_expression** `pDC->Draw3dRect(rcItem, clrBlack, clrBlack)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L185) **call_expression** `rcItem.InflateRect(1,1)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L187) **call_expression** `pDC->Draw3dRect(rcItem, m_clrButton, m_clrButton)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L188) **call_expression** `rcItem.InflateRect(1,1)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L189) **call_expression** `pDC->Draw3dRect(rcItem, m_clrButton, m_clrButton)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L190) **call_expression** `rcItem.DeflateRect(4, 4)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L192) **if_statement** `if(m_bDrawGripper)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L194) **assignment_expression** `rcGripper.top = rcItem.top - 2`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L194) **binary_expression** `rcItem.top - 2`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L195) **assignment_expression** `rcGripper.bottom = rcItem.bottom + 2`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L195) **binary_expression** `rcItem.bottom + 2`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L196) **assignment_expression** `rcGripper.left -= 6`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L197) **assignment_expression** `rcGripper.right = rcGripper.left + 2`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L197) **binary_expression** `rcGripper.left + 2`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L198) **call_expression** `pDC->Draw3dRect(rcGripper, clrBlack, clrBlack)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L199) **assignment_expression** `rcGripper.left -= 3`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L200) **assignment_expression** `rcGripper.right -= 3`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L201) **call_expression** `pDC->Draw3dRect(rcGripper, clrBlack, clrBlack)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L204) **if_statement** `if(m_bDrawSeperator)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L206) **assignment_expression** `rcSeperator.top = rcItem.top - 2`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L206) **binary_expression** `rcItem.top - 2`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L207) **assignment_expression** `rcSeperator.bottom = rcItem.bottom + 2`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L207) **binary_expression** `rcItem.bottom + 2`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L208) **assignment_expression** `rcSeperator.left = rcItem.right + 4`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L208) **binary_expression** `rcItem.right + 4`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L209) **assignment_expression** `rcSeperator.right = rcSeperator.left + 2`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L209) **binary_expression** `rcSeperator.left + 2`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L210) **call_expression** `pDC->Draw3dRect(rcSeperator, clrBlack, clrBlack)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L214) **call_expression** `ReleaseDC(pDC)`

### CFlatEdit::SetIndent — [L217–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L217-L220)

`void CFlatEdit::SetIndent(int margin)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L219) **call_expression** `SetMargins(margin, 1)`

## Global, member initializer and inline expression evidence
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L33) **call_expression** `BEGIN_MESSAGE_MAP(CFlatEdit, CEdit)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L35) **call_expression** `ON_WM_LBUTTONDOWN()`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L36) **call_expression** `ON_WM_PAINT()`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L37) **call_expression** `ON_WM_LBUTTONUP()`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L38) **call_expression** `ON_WM_MOUSEMOVE()`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L39) **call_expression** `ON_WM_SYSCOLORCHANGE()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L40) **call_expression** `ON_WM_TIMER()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L42) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L33)
- [`Default`](../../symbols/80.md#sym-808d7dca8a74d84af27a2d6602c3d786de45fe1e): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L89)
- [`DeflateRect`](../../symbols/a8.md#sym-a8416285cdb3b86ba8507899628e37cef62bed3a): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L140), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L190)
- [`Draw3dRect`](../../symbols/d4.md#sym-d44a84766ffcd9b440d0f4378e3140d1e5526f13): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L122), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L126), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L130), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L134), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L136), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L138), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L148), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L151), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L159), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L171), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L176), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L181), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L183), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L184), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L187), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L189), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L198), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L201), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L210)
- [`DrawEdit`](../../symbols/2d.md#sym-2d763ce83e79893876b5c3f4b8375bec6f889862): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L75), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L79), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L90)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L42)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L112), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L113), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L114)
- [`GetCursorPos`](../../symbols/81.md#sym-81f3f8a2657253af724c79eb18f319bc3148237d): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L67)
- [`GetDC`](../../symbols/ec.md#sym-ec6b18272d100c2c9393e38b888d139e0d1f66a6): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L116)
- [`GetSysColor`](../../symbols/08.md#sym-086c0232928f6ffe608babae68f89709b3d1ea2c): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L18), [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L19), [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L20), [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L21), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L99), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L100), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L101), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L102)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L69)
- [`InflateRect`](../../symbols/48.md#sym-485c27f24f954bd0a023f39df58310c74fab44a6): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L123), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L133), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L135), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L137), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L182), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L185), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L188)
- [`IsWindowEnabled`](../../symbols/26.md#sym-262ac5b85b100404f6912a8eedaa9d1576b05920): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L125), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L163)
- [`KillTimer`](../../symbols/1c.md#sym-1cc274147508fd1f0d0b7335ba5408931bba7c5f): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L74)
- [`ON_WM_LBUTTONDOWN`](../../symbols/07.md#sym-07a956f8f3452c79aaecfc46881176d82b0b68f3): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L35)
- [`ON_WM_LBUTTONUP`](../../symbols/a8.md#sym-a8301b95aab059020dcf591cfed7e059addbdb1a): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L37)
- [`ON_WM_MOUSEMOVE`](../../symbols/8b.md#sym-8bdb4bc243473ffefcb3ed17230a1be087bb327a): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L38)
- [`ON_WM_PAINT`](../../symbols/02.md#sym-02b6ecb8a862298071b40fb6742af155bded9287): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L36)
- [`ON_WM_SYSCOLORCHANGE`](../../symbols/aa.md#sym-aab27ad0f5c057b1ce8ab2b9a2b3309fa76a593d): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L39)
- [`ON_WM_TIMER`](../../symbols/55.md#sym-551d7218b8dd9578997c682a8cd861f2b5113dd4): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L40)
- [`OnLButtonDown`](../../symbols/3e.md#sym-3eebe818e6401b6b5488490a3ab7ec5d1caaf94e): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L55)
- [`OnLButtonUp`](../../symbols/fd.md#sym-fdad8c702551068c02ee879bb2de18eb3dd1f267): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L61)
- [`OnMouseMove`](../../symbols/8e.md#sym-8e355ca5ee4cc8298f634fa33c4d68201af06211): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L49)
- [`OnSysColorChange`](../../symbols/b5.md#sym-b516f92d34821c2d4e705891c29d70f6afd32e4f): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L98)
- [`OnTimer`](../../symbols/3d.md#sym-3d5441d0bbff0f8d768de0b1760ce311173b318d): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L84)
- [`PtInRect`](../../symbols/0a.md#sym-0a3d0b05f4d49362f35798fa81f05e6139748f4a): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L73)
- [`RGB`](../../symbols/df.md#sym-df447551b3bb65ff6caf663b288904709cbe550e): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L118)
- [`ReleaseDC`](../../symbols/3b.md#sym-3b9755e62695388a7284cbc7a067ae3a3f1b23d0): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L214)
- [`SetMargins`](../../symbols/41.md#sym-41db2d3a2a74979575f9cf0a22a6a5cf1853ed37): [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L219)
- [`SetTimer`](../../symbols/80.md#sym-80438845b1fe34690333b032c11e762cc883bba8): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L48)

## Lexical fallback (review macro or parser coverage)
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L78) `else {`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L129) `else {`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/flatedit.cpp#L179) `else {`
