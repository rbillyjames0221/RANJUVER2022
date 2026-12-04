# RanSource/Lib_Helper/Bubble.cpp

Source: [RanSource/Lib_Helper/Bubble.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp)

- Encoding: `utf-8-sig`; lines: 376
- Parsed function definitions: 9; syntax errors: 1
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L5) `Bubble.h` — relative-exact: [RanSource/Lib_Helper/Bubble.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.h)

## Types, fields, declarations, enumerators and macros
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L8-L9) **preproc_def** `#define new DEBUG_NEW`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L11) **declaration** `static CBitmap bmpShadow;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L12) **declaration** `static CBrush brShadow;`
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L14-L15) **preproc_def** `#define SHADOW_SIZE 5`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L20) **declaration** `CString CBubble::m_strClassName;`

## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L7) `#ifdef _DEBUG`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L8) `#define new DEBUG_NEW`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L9) `#endif`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L14) `#define SHADOW_SIZE 5`

## Function list
- [L22–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L22-L29) `CBubble::CBubble()` → [`CBubble`](../../symbols/84.md#sym-84246f4702c83b7756bf89b3334a95a24dd9cdc6)
- [L31–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L31-L33) `CBubble::~CBubble()` → [`~CBubble`](../../symbols/02.md#sym-02fe4a536838bffcbe93563361f305480de74339)
- [L35–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L35-L94) `BOOL CBubble::Create(CWnd* pWndParent, BOOL bShadow)` → [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L108–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L108-L203) `void CBubble::OnPaint()` → [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca)
- [L205–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L205-L208) `BOOL CBubble::OnEraseBkgnd(CDC* pDC)` → [`OnEraseBkgnd`](../../symbols/0a.md#sym-0a4ee2cb6d8e4b0483b64987acc283572df828b1)
- [L210–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L210-L310) `afx_msg LONG CBubble::OnSetText(UINT, LONG lParam)` → [`OnSetText`](../../symbols/f0.md#sym-f0819c73070cf95630c35a406c1d00fc03ae6b45)
- [L312–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L312-L351) `void CBubble::Track(CPoint point, const CString& string)` → [`Track`](../../symbols/b1.md#sym-b1c5a7af06ba8c911bcfd11f72d7463fed9a472d)
- [L353–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L353-L358) `void CBubble::Hide()` → [`Hide`](../../symbols/34.md#sym-34d8b60fe25332f7b98585e82e753eaf502c3e50)
- [L360–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L360-L376) `BOOL CBubble::SetImageList (UINT uiId, int iImageWidth, COLORREF cltTransparent)` → [`SetImageList`](../../symbols/29.md#sym-29a5d8cd2ee7a5a4ab5f3695e5c4c0cee980ad1a)

### CBubble::CBubble — [L22–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L22-L29)

`CBubble::CBubble()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L24) **assignment_expression** `m_iTextFormat = DT_CENTER`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L25) **assignment_expression** `m_iRowHeight = 0`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L26) **assignment_expression** `m_iImageWidth = 0`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L27) **assignment_expression** `m_iImageHeight = 0`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L28) **assignment_expression** `m_bShadow = FALSE`

### CBubble::~CBubble — [L31–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L31-L33)

`CBubble::~CBubble()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CBubble::Create — [L35–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L35-L94)

`BOOL CBubble::Create(CWnd* pWndParent, BOOL bShadow)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L37) **assignment_expression** `m_bShadow = bShadow`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L42) **call_expression** `m_strClassName.IsEmpty ()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L42) **if_statement** `if (m_strClassName.IsEmpty ())`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L47) **try_statement** `try`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L49) **call_expression** `::GetSysColor (COLOR_INFOBK)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L49) **call_expression** `brBrush.CreateSolidBrush (::GetSysColor (COLOR_INFOBK))`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L51) **catch_clause** `catch (CResourceException* pEx)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L54) **call_expression** `pEx->Delete ()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L55) **return_statement** `return 0;`
- [L59–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L59-L62) **assignment_expression** `m_strClassName = ::AfxRegisterWndClass ( CS_BYTEALIGNCLIENT \| CS_SAVEBITS \| CS_HREDRAW \| CS_VREDRAW, 0, (HBRUSH)brBrush.Detach ())`
- [L59–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L59-L62) **call_expression** `::AfxRegisterWndClass ( CS_BYTEALIGNCLIENT \| CS_SAVEBITS \| CS_HREDRAW \| CS_VREDRAW, 0, (HBRUSH)brBrush.Detach ())`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L60) **binary_expression** `CS_BYTEALIGNCLIENT \| CS_SAVEBITS`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L60) **binary_expression** `CS_BYTEALIGNCLIENT \| CS_SAVEBITS \| CS_HREDRAW`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L60) **binary_expression** `CS_BYTEALIGNCLIENT \| CS_SAVEBITS \| CS_HREDRAW \| CS_VREDRAW`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L62) **call_expression** `brBrush.Detach ()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L62) **cast_expression** `(HBRUSH)brBrush.Detach ()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L65) **call_expression** `m_strClassName.IsEmpty ()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L65) **if_statement** `if (m_strClassName.IsEmpty ())`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L67) **return_statement** `return 0;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L73) **call_expression** `rect.SetRectEmpty()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L75) **binary_expression** `pWndParent == NULL`
- [L75–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L75-L76) **conditional_expression** `(pWndParent == NULL) ? NULL : pWndParent->GetSafeHwnd ()`
- [L75–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L75-L76) **init_declarator** `hwndParent = (pWndParent == NULL) ? NULL : pWndParent->GetSafeHwnd ()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L76) **call_expression** `pWndParent->GetSafeHwnd ()`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L77) **call_expression** `_T ("<string>")`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L77) **if_statement** `if (!CreateEx (0, m_strClassName, _T ("<string>"), WS_POPUP, rect.left, rect.top, rect.right, rect.bottom, hwndParent, (HMENU)NULL))`
- [L77–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L77-L79) **call_expression** `CreateEx (0, m_strClassName, _T ("<string>"), WS_POPUP, rect.left, rect.top, rect.right, rect.bottom, hwndParent, (HMENU)NULL)`
- [L77–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L77-L79) **unary_expression** `!CreateEx (0, m_strClassName, _T ("<string>"), WS_POPUP, rect.left, rect.top, rect.right, rect.bottom, hwndParent, (HMENU)NULL)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L79) **cast_expression** `(HMENU)NULL`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L81) **return_statement** `return FALSE;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L84) **binary_expression** `bmpShadow.GetSafeHandle () == NULL`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L84) **call_expression** `bmpShadow.GetSafeHandle ()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L84) **if_statement** `if (bmpShadow.GetSafeHandle () == NULL)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L86) **binary_expression** `brShadow.GetSafeHandle () == NULL`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L86) **call_expression** `ASSERT (brShadow.GetSafeHandle () == NULL)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L86) **call_expression** `brShadow.GetSafeHandle ()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L88) **init_declarator** `aPattern[] = {0xAA, 0x55, 0xAA, 0x55, 0xAA, 0x55, 0xAA, 0x55}`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L89) **call_expression** `bmpShadow.CreateBitmap (8, 8, 1, 1, aPattern)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L90) **call_expression** `brShadow.CreatePatternBrush (&bmpShadow)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L93) **return_statement** `return TRUE;`

### CBubble::OnPaint — [L108–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L108-L203)

`void CBubble::OnPaint()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L110) **init_declarator** `dc(this)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L114) **call_expression** `GetClientRect(rect)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L116) **if_statement** `if (m_bShadow)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L118) **assignment_expression** `rect.right -= SHADOW_SIZE`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L119) **assignment_expression** `rect.bottom -= SHADOW_SIZE`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L122) **call_expression** `::GetSysColor (COLOR_INFOBK)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L122) **call_expression** `dc.FillSolidRect (&rect, ::GetSysColor (COLOR_INFOBK))`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L123) **call_expression** `GetSysColor (COLOR_3DDKSHADOW)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L123) **call_expression** `GetSysColor (COLOR_3DSHADOW)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L123) **call_expression** `dc.Draw3dRect (rect, GetSysColor (COLOR_3DSHADOW), GetSysColor (COLOR_3DDKSHADOW))`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L126) **call_expression** `dc.SelectStockObject (DEFAULT_GUI_FONT)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L126) **cast_expression** `(CFont*) dc.SelectStockObject (DEFAULT_GUI_FONT)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L126) **init_declarator** `*pOldFont = (CFont*) dc.SelectStockObject (DEFAULT_GUI_FONT)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L127) **call_expression** `dc.SetBkMode(TRANSPARENT)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L128) **call_expression** `::GetSysColor (COLOR_INFOTEXT)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L128) **call_expression** `dc.SetTextColor(::GetSysColor (COLOR_INFOTEXT))`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L131) **binary_expression** `3 * GetSystemMetrics(SM_CYBORDER)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L131) **binary_expression** `rect.top + 3 * GetSystemMetrics(SM_CYBORDER)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L131) **call_expression** `GetSystemMetrics(SM_CYBORDER)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L131) **init_declarator** `y = rect.top + 3 * GetSystemMetrics(SM_CYBORDER)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L135) **call_expression** `dc.GetTextMetrics(&tm)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L137) **binary_expression** `pos != NULL`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L137) **call_expression** `m_strTextRows.GetHeadPosition ()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L137) **for_statement** `for (POSITION pos = m_strTextRows.GetHeadPosition (); pos != NULL;)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L137) **init_declarator** `pos = m_strTextRows.GetHeadPosition ()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L139) **call_expression** `m_strTextRows.GetNext (pos)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L139) **init_declarator** `strText = m_strTextRows.GetNext (pos)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L141) **assignment_expression** `x = m_iImageWidth + 5`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L141) **binary_expression** `m_iImageWidth + 5`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L143) **binary_expression** `strText [0] == "<string>"`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L143) **if_statement** `if (strText [0] == "<string>") // Draw a line`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L145) **call_expression** `dc.SelectStockObject (WHITE_PEN)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L146) **call_expression** `dc.MoveTo (x, y)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L147) **binary_expression** `rect.right - x`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L147) **call_expression** `dc.LineTo (rect.right - x, y)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L149) **call_expression** `dc.SelectStockObject (BLACK_PEN)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L150) **binary_expression** `y + 1`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L150) **call_expression** `dc.MoveTo (x, y + 1)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L151) **binary_expression** `rect.right - 5`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L151) **binary_expression** `y + 1`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L151) **call_expression** `dc.LineTo (rect.right - 5, y + 1)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L153) **assignment_expression** `strText = strText.Right (strText.GetLength () - 1)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L153) **binary_expression** `strText.GetLength () - 1`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L153) **call_expression** `strText.GetLength ()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L153) **call_expression** `strText.Right (strText.GetLength () - 1)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L154) **assignment_expression** `y += 5`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L157) **binary_expression** `strText [0] == "<string>"`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L157) **if_statement** `if (strText [0] == "<string>" && // Next 2 digits - image number m_Images.GetSafeHandle () != NULL)`
- [L157–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L157-L158) **binary_expression** `strText [0] == "<string>" && // Next 2 digits - image number m_Images.GetSafeHandle () != NULL`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L158) **binary_expression** `m_Images.GetSafeHandle () != NULL`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L158) **call_expression** `m_Images.GetSafeHandle ()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L160) **call_expression** `_ttol (strText.Mid (1, 2))`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L160) **call_expression** `strText.Mid (1, 2)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L160) **init_declarator** `iImage = _ttol (strText.Mid (1, 2))`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L161) **call_expression** `CPoint (3, y)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L161) **call_expression** `m_Images.Draw (&dc, iImage, CPoint (3, y), ILD_NORMAL)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L163) **assignment_expression** `strText = strText.Mid (3)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L163) **call_expression** `strText.Mid (3)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L166) **init_declarator** `rectText = rect`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L167) **assignment_expression** `rectText.top = y`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L168) **assignment_expression** `rectText.left = x`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L169) **assignment_expression** `rectText.bottom = y + tm.tmHeight + tm.tmExternalLeading`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L169) **binary_expression** `y + tm.tmHeight`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L169) **binary_expression** `y + tm.tmHeight + tm.tmExternalLeading`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L171) **binary_expression** `m_iTextFormat \| DT_SINGLELINE`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L171) **binary_expression** `m_iTextFormat \| DT_SINGLELINE \| DT_VCENTER`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L171) **init_declarator** `iFormat = m_iTextFormat \| DT_SINGLELINE \| DT_VCENTER`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L172) **call_expression** `dc.DrawText (strText, rectText, iFormat)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L173) **assignment_expression** `y += m_iRowHeight`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L177) **if_statement** `if (m_bShadow)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L179) **call_expression** `RGB(255,255,255)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L179) **call_expression** `dc.SetBkColor(RGB(255,255,255))`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L181) **call_expression** `brShadow.UnrealizeObject ()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L182) **call_expression** `dc.SelectObject (&brShadow)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L182) **cast_expression** `(CBrush *) dc.SelectObject (&brShadow)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L182) **init_declarator** `*pbrOld = (CBrush *) dc.SelectObject (&brShadow)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L186) **binary_expression** `rect.left + SHADOW_SIZE`
- [L186–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L186-L190) **call_expression** `dc.PatBlt (rect.left + SHADOW_SIZE, rect.bottom, rect.Width (), SHADOW_SIZE, 0xA000C9)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L188) **call_expression** `rect.Width ()`
- [L194–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L194-L198) **call_expression** `dc.PatBlt (rect.right, rect.top + SHADOW_SIZE, SHADOW_SIZE, rect.Height (), 0xA000C9)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L195) **binary_expression** `rect.top + SHADOW_SIZE`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L197) **call_expression** `rect.Height ()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L199) **call_expression** `dc.SelectObject(pbrOld)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L202) **call_expression** `dc.SelectObject(pOldFont)`

### CBubble::OnEraseBkgnd — [L205–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L205-L208)

`BOOL CBubble::OnEraseBkgnd(CDC* pDC)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L207) **return_statement** `return TRUE;`

### CBubble::OnSetText — [L210–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L210-L310)

`afx_msg LONG CBubble::OnSetText(UINT, LONG lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L215) **assignment_expression** `m_iTextFormat = DT_CENTER`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L224) **cast_expression** `(LPCTSTR) lParam`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L224) **init_declarator** `str ((LPCTSTR) lParam)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L226) **call_expression** `m_strTextRows.RemoveAll ()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L229) **init_declarator** `dc(this)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L231) **call_expression** `dc.SelectStockObject (DEFAULT_GUI_FONT)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L231) **cast_expression** `(CFont*) dc.SelectStockObject (DEFAULT_GUI_FONT)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L231) **init_declarator** `*pOldFont = (CFont*) dc.SelectStockObject (DEFAULT_GUI_FONT)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L235) **call_expression** `dc.GetTextMetrics(&tm)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L237) **assignment_expression** `m_iRowHeight = max (m_iImageHeight, tm.tmHeight + tm.tmExternalLeading)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L237) **binary_expression** `tm.tmHeight + tm.tmExternalLeading`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L237) **call_expression** `max (m_iImageHeight, tm.tmHeight + tm.tmExternalLeading)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L238) **binary_expression** `6*GetSystemMetrics(SM_CYBORDER)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L238) **call_expression** `GetSystemMetrics(SM_CYBORDER)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L238) **init_declarator** `nBubbleHeight = 6*GetSystemMetrics(SM_CYBORDER)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L240) **init_declarator** `nMaxWidth = 0`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L241) **init_declarator** `nExtraHeight = 0`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L243) **init_declarator** `strTmp = str`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L244) **assignment_expression** `i = strTmp.Find ("<string>")`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L244) **binary_expression** `(i = strTmp.Find ("<string>")) != -1`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L244) **call_expression** `strTmp.Find ("<string>")`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L244) **while_statement** `while ((i = strTmp.Find ("<string>")) != -1)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L246) **assignment_expression** `nExtraHeight += 5`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L247) **assignment_expression** `strTmp = strTmp.Right (strTmp.GetLength () - i - 1)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L247) **binary_expression** `strTmp.GetLength () - i`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L247) **binary_expression** `strTmp.GetLength () - i - 1`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L247) **call_expression** `strTmp.GetLength ()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L247) **call_expression** `strTmp.Right (strTmp.GetLength () - i - 1)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L250) **do_statement** `do`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L254) **assignment_expression** `i = str.Find ("<string>")`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L254) **binary_expression** `(i = str.Find ("<string>")) == -1`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L254) **call_expression** `str.Find ("<string>")`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L254) **if_statement** `if ((i = str.Find ("<string>")) == -1)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L256) **assignment_expression** `strCurrRow = str`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L260) **assignment_expression** `m_iTextFormat = DT_LEFT`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L261) **assignment_expression** `strCurrRow = str.Left (i)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L261) **call_expression** `str.Left (i)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L262) **assignment_expression** `str = str.Right (str.GetLength () - i - 1)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L262) **binary_expression** `str.GetLength () - i`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L262) **binary_expression** `str.GetLength () - i - 1`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L262) **call_expression** `str.GetLength ()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L262) **call_expression** `str.Right (str.GetLength () - i - 1)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L265) **call_expression** `strCurrRow.IsEmpty ()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L265) **if_statement** `if (strCurrRow.IsEmpty ())`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L267) **assignment_expression** `strCurrRow = "<string>"`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L270) **call_expression** `m_strTextRows.AddTail (strCurrRow)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L272) **init_declarator** `iCurrWidth = m_iImageWidth`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L273) **binary_expression** `strCurrRow [0] == "<string>"`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L273) **if_statement** `if (strCurrRow [0] == "<string>")`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L275) **assignment_expression** `strCurrRow = strCurrRow.Mid (3)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L275) **call_expression** `strCurrRow.Mid (3)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L278) **assignment_expression** `iCurrWidth += dc.GetTextExtent (strCurrRow).cx`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L278) **call_expression** `dc.GetTextExtent (strCurrRow)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L279) **binary_expression** `iCurrWidth > nMaxWidth`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L279) **if_statement** `if (iCurrWidth > nMaxWidth)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L281) **assignment_expression** `nMaxWidth = iCurrWidth`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L284) **assignment_expression** `nBubbleHeight += m_iRowHeight`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L286) **binary_expression** `i != -1`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L289) **call_expression** `GetWindowRect(rect)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L292) **assignment_expression** `rect.right = rect.left + nMaxWidth + (6*GetSystemMetrics(SM_CXBORDER)) + 10`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L292) **binary_expression** `6*GetSystemMetrics(SM_CXBORDER)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L292) **binary_expression** `rect.left + nMaxWidth`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L292) **binary_expression** `rect.left + nMaxWidth + (6*GetSystemMetrics(SM_CXBORDER))`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L292) **binary_expression** `rect.left + nMaxWidth + (6*GetSystemMetrics(SM_CXBORDER)) + 10`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L292) **call_expression** `GetSystemMetrics(SM_CXBORDER)`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L295) **assignment_expression** `rect.bottom = rect.top + nBubbleHeight + nExtraHeight`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L295) **binary_expression** `rect.top + nBubbleHeight`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L295) **binary_expression** `rect.top + nBubbleHeight + nExtraHeight`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L297) **if_statement** `if (m_bShadow)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L299) **assignment_expression** `rect.right += SHADOW_SIZE`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L300) **assignment_expression** `rect.bottom += SHADOW_SIZE`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L303) **call_expression** `MoveWindow(&rect)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L306) **call_expression** `dc.SelectObject(pOldFont)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L309) **call_expression** `CWnd::Default()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L309) **call_expression** `static_cast<LONG>(CWnd::Default())`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L309) **return_statement** `return static_cast<LONG>(CWnd::Default());`

### CBubble::Track — [L312–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L312-L351)

`void CBubble::Track(CPoint point, const CString& string)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L314) **binary_expression** `m_strLastText == string`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L314) **if_statement** `if (m_strLastText == string && m_ptLastPoint == point)`
- [L314–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L314-L315) **binary_expression** `m_strLastText == string && m_ptLastPoint == point`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L315) **binary_expression** `m_ptLastPoint == point`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L317) **return_statement** `return;`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L321) **call_expression** `SetWindowText(string)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L324) **binary_expression** `SWP_NOSIZE \| SWP_NOACTIVATE`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L324) **call_expression** `SetWindowPos(&wndTop, point.x, point.y, 0, 0, SWP_NOSIZE \| SWP_NOACTIVATE)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L330) **call_expression** `GetWindowRect (rectWindow)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L332) **binary_expression** `rectWindow.right > ::GetSystemMetrics (SM_CXFULLSCREEN)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L332) **call_expression** `::GetSystemMetrics (SM_CXFULLSCREEN)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L332) **if_statement** `if (rectWindow.right > ::GetSystemMetrics (SM_CXFULLSCREEN))`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L334) **assignment_expression** `point.x = ::GetSystemMetrics (SM_CXFULLSCREEN) - rectWindow.Width ()`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L334) **binary_expression** `::GetSystemMetrics (SM_CXFULLSCREEN) - rectWindow.Width ()`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L334) **call_expression** `::GetSystemMetrics (SM_CXFULLSCREEN)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L334) **call_expression** `rectWindow.Width ()`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L335) **binary_expression** `SWP_NOSIZE \| SWP_NOACTIVATE`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L335) **call_expression** `SetWindowPos(&wndTop, point.x, point.y, 0, 0, SWP_NOSIZE \| SWP_NOACTIVATE)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L338) **binary_expression** `::GetSystemMetrics (SM_CYFULLSCREEN) - 20`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L338) **binary_expression** `rectWindow.bottom > ::GetSystemMetrics (SM_CYFULLSCREEN) - 20`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L338) **call_expression** `::GetSystemMetrics (SM_CYFULLSCREEN)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L338) **if_statement** `if (rectWindow.bottom > ::GetSystemMetrics (SM_CYFULLSCREEN) - 20)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L340) **assignment_expression** `point.y = ::GetSystemMetrics (SM_CYFULLSCREEN) - rectWindow.Height () - 20`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L340) **binary_expression** `::GetSystemMetrics (SM_CYFULLSCREEN) - rectWindow.Height ()`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L340) **binary_expression** `::GetSystemMetrics (SM_CYFULLSCREEN) - rectWindow.Height () - 20`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L340) **call_expression** `::GetSystemMetrics (SM_CYFULLSCREEN)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L340) **call_expression** `rectWindow.Height ()`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L341) **binary_expression** `SWP_NOSIZE \| SWP_NOACTIVATE`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L341) **call_expression** `SetWindowPos(&wndTop, point.x, point.y, 0, 0, SWP_NOSIZE \| SWP_NOACTIVATE)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L345) **call_expression** `ShowWindow(SW_SHOWNOACTIVATE)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L346) **call_expression** `Invalidate ()`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L347) **call_expression** `UpdateWindow ()`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L349) **assignment_expression** `m_strLastText = string`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L350) **assignment_expression** `m_ptLastPoint = point`

### CBubble::Hide — [L353–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L353-L358)

`void CBubble::Hide()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L356) **call_expression** `ShowWindow(SW_HIDE)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L357) **call_expression** `m_strLastText.Empty ()`

### CBubble::SetImageList — [L360–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L360-L376)

`BOOL CBubble::SetImageList (UINT uiId, int iImageWidth, COLORREF cltTransparent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L362) **call_expression** `m_Images.Create (uiId, iImageWidth, 0, cltTransparent)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L362) **if_statement** `if (!m_Images.Create (uiId, iImageWidth, 0, cltTransparent))`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L362) **unary_expression** `!m_Images.Create (uiId, iImageWidth, 0, cltTransparent)`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L364) **return_statement** `return FALSE;`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L368) **call_expression** `m_Images.GetImageInfo (0, &info)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L370) **init_declarator** `rect = info.rcImage`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L372) **assignment_expression** `m_iImageWidth = rect.Width () + 3`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L372) **binary_expression** `rect.Width () + 3`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L372) **call_expression** `rect.Width ()`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L373) **assignment_expression** `m_iImageHeight = rect.Height ()`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L373) **call_expression** `rect.Height ()`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L375) **return_statement** `return TRUE;`

## Global, member initializer and inline expression evidence
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L96) **call_expression** `BEGIN_MESSAGE_MAP(CBubble, CWnd)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L98) **call_expression** `ON_WM_PAINT()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L99) **call_expression** `ON_WM_ERASEBKGND()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L101) **call_expression** `ON_MESSAGE(WM_SETTEXT, OnSetText)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L102) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L86)
- [`AddTail`](../../symbols/65.md#sym-65c607b575c53ef6bc81f657652ea10afea71558): [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L270)
- [`AfxRegisterWndClass`](../../symbols/f2.md#sym-f2ebc7a9f55d52fc46b9eb0dbdb0048b4a853d0b): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L59)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L96)
- [`CPoint`](../../symbols/17.md#sym-17ed3c080468711fa2d813c6c7d65103fd166a39): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L161)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L362)
- [`CreateBitmap`](../../symbols/76.md#sym-7618216f6381d4d5c948b3fec0d0e0dd0338ce80): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L89)
- [`CreateEx`](../../symbols/8b.md#sym-8b4deb5925b01efde673580e7aeab91c1b7e2ae8): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L77)
- [`CreatePatternBrush`](../../symbols/57.md#sym-57b6146ecdc0bb6cb6c7d26c03b00628892cd418): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L90)
- [`CreateSolidBrush`](../../symbols/2e.md#sym-2ebe55b10b7afdb6cb2a1106955b0468290e048a): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L49)
- [`Default`](../../symbols/80.md#sym-808d7dca8a74d84af27a2d6602c3d786de45fe1e): [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L309)
- [`Delete`](../../symbols/f6.md#sym-f6fdbe48dc54dd86f63097a03bd24094dedd713a): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L54)
- [`Detach`](../../symbols/3a.md#sym-3a095fef14a405d511c23851e4cbef7c3d327c1e): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L62)
- [`Draw`](../../symbols/bf.md#sym-bfa50c7a3838fc883b8f4fd701b280e77a3952ea): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L161)
- [`Draw3dRect`](../../symbols/d4.md#sym-d44a84766ffcd9b440d0f4378e3140d1e5526f13): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L123)
- [`DrawText`](../../symbols/a4.md#sym-a477d229f26d02c9303be98474e64b188ad86163): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L172)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L102)
- [`Empty`](../../symbols/31.md#sym-3159fe421b3221381b3c778dc1c3c26e4540be37): [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L357)
- [`FillSolidRect`](../../symbols/4e.md#sym-4e787a23b25b98396117ad2b8b815c984e66e787): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L122)
- [`Find`](../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61): [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L244), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L254)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L114)
- [`GetHeadPosition`](../../symbols/90.md#sym-90e3118c96e9dc101a612cbe60304ed86f03fac9): [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L137)
- [`GetImageInfo`](../../symbols/99.md#sym-99f55ca59846a5c6a06fadde49576ed290c2e7f5): [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L368)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L153), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L247), [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L262)
- [`GetNext`](../../symbols/29.md#sym-2978b3aecbb61edf38df141820e36ba96a5c8b88): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L139)
- [`GetSafeHandle`](../../symbols/40.md#sym-404ba8faea076d8e62e1d61507811cc9f1450df4): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L84), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L86), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L158)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L76)
- [`GetSysColor`](../../symbols/08.md#sym-086c0232928f6ffe608babae68f89709b3d1ea2c): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L49), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L122), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L123), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L128)
- [`GetSystemMetrics`](../../symbols/65.md#sym-65bc621d9277c6960c961a2cf0670eb4aa0592c6): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L131), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L238), [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L292), [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L332), [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L334), [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L338), [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L340)
- [`GetTextExtent`](../../symbols/24.md#sym-24f2749b017ef231c0576d1471a9721784003849): [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L278)
- [`GetTextMetrics`](../../symbols/1b.md#sym-1b63a7610b52bf579f71586534534eaa3ad177c8): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L135), [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L235)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L289), [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L330)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L197), [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L340), [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L373)
- [`Invalidate`](../../symbols/0b.md#sym-0bde7e36163179ad70bc8cceff83e36a122cef08): [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L346)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L42), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L65), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L265)
- [`Left`](../../symbols/8a.md#sym-8ae1c34bd37fad49cc5f8e02da648a78e89c3ed8): [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L261)
- [`LineTo`](../../symbols/37.md#sym-3723de4703fa66a6b554bf15c8f0ff535f55c2ef): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L147), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L151)
- [`Mid`](../../symbols/9a.md#sym-9a6af7cd96b7e433741fe9ab5647c15b471e4708): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L160), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L163), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L275)
- [`MoveTo`](../../symbols/74.md#sym-745bfd1b152782554986288d877b04302f0294cf): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L146), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L150)
- [`MoveWindow`](../../symbols/02.md#sym-020f8c0805540df8241b41730dfec4326d9b8287): [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L303)
- [`ON_MESSAGE`](../../symbols/be.md#sym-be05deb3d06cc3dff67b0d14e97ac2f78bb71406): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L101)
- [`ON_WM_ERASEBKGND`](../../symbols/56.md#sym-56be0140ba4703c491af13da966e69d3ef0bc705): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L99)
- [`ON_WM_PAINT`](../../symbols/02.md#sym-02b6ecb8a862298071b40fb6742af155bded9287): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L98)
- [`PatBlt`](../../symbols/2a.md#sym-2a9c03de48d6d2a1f2702419beb3b4b7eae1f748): [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L186), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L194)
- [`RGB`](../../symbols/df.md#sym-df447551b3bb65ff6caf663b288904709cbe550e): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L179)
- [`RemoveAll`](../../symbols/09.md#sym-09b81c3e50114384e489a7eec0867b66ab171497): [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L226)
- [`Right`](../../symbols/95.md#sym-954daa8b00335c66e262106e01f7dc22b19a4372): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L153), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L247), [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L262)
- [`SelectObject`](../../symbols/a1.md#sym-a1febeacddc26412a79f1f9ea7f225f5cf2835f9): [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L182), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L199), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L202), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L306)
- [`SelectStockObject`](../../symbols/95.md#sym-9537b5a3354e3bcca450c21c169c819a8ed17f6f): [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L126), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L145), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L149), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L231)
- [`SetBkColor`](../../symbols/42.md#sym-42b976a949fae98600db82db15f7122f898efa2d): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L179)
- [`SetBkMode`](../../symbols/84.md#sym-846036ec3ae1584099a09bf7658222743ce78b3d): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L127)
- [`SetRectEmpty`](../../symbols/69.md#sym-69f73224fd5169557d04ed313ff461fc3f7c742d): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L73)
- [`SetTextColor`](../../symbols/5c.md#sym-5cfe04ca3c9cfc2f93b6ed6fe29af49d7e630c53): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L128)
- [`SetWindowPos`](../../symbols/6a.md#sym-6a363a78b76687678ba719627a0c707cb56d28ac): [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L324), [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L335), [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L341)
- [`SetWindowText`](../../symbols/20.md#sym-207e720194a279bde6daaf9a65fffc4fe0aa6eda): [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L321)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L345), [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L356)
- [`UnrealizeObject`](../../symbols/48.md#sym-48b2d21da49674c3c162f035fff927122492ed35): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L181)
- [`UpdateWindow`](../../symbols/fc.md#sym-fc3a718c839e0d06108118f55ce3a92f5f9881dd): [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L347)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L188), [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L334), [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L372)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L77)
- [`_ttol`](../../symbols/c6.md#sym-c637ed0a0a4031049422160467ba81cd190f80f4): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L160)
- [`max`](../../symbols/07.md#sym-0706025b2bbcec1ed8d64822f4eccd96314938d0): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L237)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L309)

## Lexical fallback (review macro or parser coverage)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L35) `BOOL CBubble::Create(CWnd* pWndParent, BOOL bShadow)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L205) `BOOL CBubble::OnEraseBkgnd(CDC* pDC)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L258) `else`

## Parser issue locations
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.cpp#L210) ERROR
