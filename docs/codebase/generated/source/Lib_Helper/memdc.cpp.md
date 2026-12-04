# RanSource/Lib_Helper/memdc.cpp

Source: [RanSource/Lib_Helper/memdc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp)

- Encoding: `utf-8-sig`; lines: 54
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L2) `memdc.h` — relative-exact: [RanSource/Lib_Helper/memdc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L6) `#endif`

## Function list
- [L9–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L9-L20) `CmyMemDC::CmyMemDC ( CDC* pDC, const CRect& rcBounds ) : CDC()` → [`CmyMemDC`](../../symbols/26.md#sym-26e09cacb78b04efecf5e3fc67bd5ecd1b23c38f)
- [L22–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L22-L25) `CmyMemDC::~CmyMemDC()` → [`~CmyMemDC`](../../symbols/b0.md#sym-b0b0ef56712c3aba83e7ecac8659573d9b7a4806)
- [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L27-L30) `void CmyMemDC::SetBkFill ( COLORREF BkColor )` → [`SetBkFill`](../../symbols/28.md#sym-28d8e7ab4764ccf8bd8daae2759ac8fd3d9880f0)
- [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L32-L35) `CmyMemDC* CmyMemDC::operator->()` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L37-L40) `void CmyMemDC::SetFont ( CFont *pFont )` → [`SetFont`](../../symbols/92.md#sym-921c290870af9cccac4deb320de7b1112806efc5)
- [L42–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L42-L54) `void CmyMemDC::ReleaseMemDC ()` → [`ReleaseMemDC`](../../symbols/d0.md#sym-d085216160aea675ee63dc466c98fb55d31f6977)

### CmyMemDC::CmyMemDC — [L9–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L9-L20)

`CmyMemDC::CmyMemDC ( CDC* pDC, const CRect& rcBounds ) : CDC()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L11) **call_expression** `CreateCompatibleDC(pDC)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L12) **assignment_expression** `m_bitmap = new CBitmap`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L12) **new_expression** `new CBitmap`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L14) **call_expression** `m_bitmap->CreateCompatibleBitmap ( pDC, rcBounds.Width(), rcBounds.Height() )`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L14) **call_expression** `rcBounds.Height()`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L14) **call_expression** `rcBounds.Width()`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L15) **assignment_expression** `m_oldBitmap = SelectObject ( m_bitmap )`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L15) **call_expression** `SelectObject ( m_bitmap )`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L16) **assignment_expression** `m_pDC = pDC`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L17) **assignment_expression** `m_rcBounds = rcBounds`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L19) **assignment_expression** `m_pOldFont = NULL`

### CmyMemDC::~CmyMemDC — [L22–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L22-L25)

`CmyMemDC::~CmyMemDC()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L24) **call_expression** `ReleaseMemDC ()`

### CmyMemDC::SetBkFill — [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L27-L30)

`void CmyMemDC::SetBkFill ( COLORREF BkColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L29) **call_expression** `FillSolidRect ( m_rcBounds, BkColor )`

### CmyMemDC::operator-> — [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L32-L35)

`CmyMemDC* CmyMemDC::operator->()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L34) **return_statement** `return this;`

### CmyMemDC::SetFont — [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L37-L40)

`void CmyMemDC::SetFont ( CFont *pFont )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L39) **assignment_expression** `m_pOldFont = SelectObject ( pFont )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L39) **call_expression** `SelectObject ( pFont )`

### CmyMemDC::ReleaseMemDC — [L42–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L42-L54)

`void CmyMemDC::ReleaseMemDC ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L44-L46) **call_expression** `m_pDC->BitBlt ( m_rcBounds.left, m_rcBounds.top, m_rcBounds.Width(), m_rcBounds.Height(), this, m_rcBounds.left, m_rcBounds.top, SRCCOPY )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L45) **call_expression** `m_rcBounds.Height()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L45) **call_expression** `m_rcBounds.Width()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L48) **call_expression** `SelectObject ( m_oldBitmap )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L50) **call_expression** `m_bitmap->DeleteObject ()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L51) **delete_expression** `delete m_bitmap`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L51) **if_statement** `if ( m_bitmap )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L53) **call_expression** `SelectObject ( m_pOldFont )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L53) **if_statement** `if ( m_pOldFont )`

## Call-name cross-reference candidates
- [`BitBlt`](../../symbols/ef.md#sym-ef04d99519f916726cba31d88e4525ee1ceb8a90): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L44)
- [`CreateCompatibleBitmap`](../../symbols/f5.md#sym-f5c4dc4340198bce432c2ff6f9ae948e237e8a5f): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L14)
- [`CreateCompatibleDC`](../../symbols/23.md#sym-23b5b23ac173fb6124a8d363ab25b0ca8542ccae): [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L11)
- [`DeleteObject`](../../symbols/a9.md#sym-a91593f68233e0621ab90da126db0c60e234af92): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L50)
- [`FillSolidRect`](../../symbols/4e.md#sym-4e787a23b25b98396117ad2b8b815c984e66e787): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L29)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L14), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L45)
- [`ReleaseMemDC`](../../symbols/d0.md#sym-d085216160aea675ee63dc466c98fb55d31f6977): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L24)
- [`SelectObject`](../../symbols/a1.md#sym-a1febeacddc26412a79f1f9ea7f225f5cf2835f9): [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L15), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L39), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L48), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L53)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L14), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L45)

## Lexical fallback (review macro or parser coverage)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L9) `CmyMemDC::CmyMemDC ( CDC* pDC, const CRect& rcBounds ) : CDC()`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L32) `CmyMemDC* CmyMemDC::operator->()`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/memdc.cpp#L37) `void CmyMemDC::SetFont ( CFont *pFont )`
