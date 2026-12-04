# RanSource/EditorText/linkitem.cpp

Source: [RanSource/EditorText/linkitem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp)

- Encoding: `utf-8-sig`; lines: 49
- Parsed function definitions: 3; syntax errors: 0
- Project membership: [RanSource/EditorText/EditorText.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L12) `padview.h` — relative-exact: [RanSource/EditorText/padview.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/padview.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L13) `paddoc.h` — relative-exact: [RanSource/EditorText/paddoc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L14) `paditem.h` — relative-exact: [RanSource/EditorText/paditem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L15) `linkitem.h` — relative-exact: [RanSource/EditorText/linkitem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L16) `limits.h` — external/unresolved

## Function list
- [L20–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L20-L26) `CPadLinkItem::CPadLinkItem(CPadDoc* pContainerDoc, LPCTSTR pszItemName) : CEmbeddedItem(pContainerDoc)` → [`CPadLinkItem`](../../symbols/a5.md#sym-a53d20a12e193ba372c3319c716903c12457e60f)
- [L28–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L28-L36) `CPadLinkItem::CPadLinkItem(CPadDoc* pContainerDoc, int nFrom, int nTo) : CEmbeddedItem(pContainerDoc)` → [`CPadLinkItem`](../../symbols/a5.md#sym-a53d20a12e193ba372c3319c716903c12457e60f)
- [L38–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L38-L47) `void CPadLinkItem::OnShow()` → [`OnShow`](../../symbols/9e.md#sym-9efab2469350b1caddb37eb20f937fbac44320ca)

### CPadLinkItem::CPadLinkItem — [L20–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L20-L26)

`CPadLinkItem::CPadLinkItem(CPadDoc* pContainerDoc, LPCTSTR pszItemName) : CEmbeddedItem(pContainerDoc)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L24) **call_expression** `SetItemName(strItemName)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L25) **binary_expression** `_stscanf(strItemName, _T("<string>"), &m_nBeg, &m_nEnd) == 2`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L25) **call_expression** `VERIFY( _stscanf(strItemName, _T("<string>"), &m_nBeg, &m_nEnd) == 2 )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L25) **call_expression** `_T("<string>")`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L25) **call_expression** `_stscanf(strItemName, _T("<string>"), &m_nBeg, &m_nEnd)`

### CPadLinkItem::CPadLinkItem — [L28–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L28-L36)

`CPadLinkItem::CPadLinkItem(CPadDoc* pContainerDoc, int nFrom, int nTo) : CEmbeddedItem(pContainerDoc)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L31) **assignment_expression** `m_nBeg = nFrom`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L32) **assignment_expression** `m_nEnd = nTo`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L34) **call_expression** `_T("<string>")`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L34) **call_expression** `wsprintf(buf, _T("<string>"), m_nBeg, m_nEnd)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L35) **call_expression** `SetItemName(buf)`

### CPadLinkItem::OnShow — [L38–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L38-L47)

`void CPadLinkItem::OnShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L40) **call_expression** `GetDocument()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L40) **cast_expression** `(CPadDoc*)GetDocument()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L40) **init_declarator** `* pDoc = (CPadDoc*)GetDocument()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L41) **binary_expression** `pDoc != NULL`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L41) **call_expression** `ASSERT(pDoc != NULL)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L42) **call_expression** `ASSERT_VALID(pDoc)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L43) **call_expression** `ASSERT_KINDOF(CPadDoc, pDoc)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L44) **call_expression** `pDoc->SetSelection(m_nBeg, m_nEnd)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L46) **call_expression** `CEmbeddedItem::OnShow()`

## Global, member initializer and inline expression evidence
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L18) **call_expression** `IMPLEMENT_DYNAMIC(CPadLinkItem, CEmbeddedItem)`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L41)
- [`ASSERT_KINDOF`](../../symbols/87.md#sym-876bc3eafe753eb32b0cd7ac67cd8f73f42a9e8f): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L43)
- [`ASSERT_VALID`](../../symbols/29.md#sym-29e45f3e0e8c8c73bb59d7566865240313bc394d): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L42)
- [`GetDocument`](../../symbols/06.md#sym-06dbdbffd00fbf9e4a21d8a8c4f5261614b2313d): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L40)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L18)
- [`OnShow`](../../symbols/9e.md#sym-9efab2469350b1caddb37eb20f937fbac44320ca): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L46)
- [`SetItemName`](../../symbols/bb.md#sym-bb802ea6b3803772eb1c7c3d129d02db00ac7c32): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L24), [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L35)
- [`SetSelection`](../../symbols/5d.md#sym-5db31598cd2f8c7549c077daad7f7d81237628bb): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L44)
- [`VERIFY`](../../symbols/af.md#sym-af5d1b291aa8b710775487860c09c6ea29ddfcca): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L25)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L25), [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L34)
- [`_stscanf`](../../symbols/df.md#sym-df3c260dbc2a44cae51a9389817be5f802a5ad6c): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L25)
- [`wsprintf`](../../symbols/59.md#sym-591eca90446581ef22f5639ad9c8a6045cf2645e): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L34)

## Lexical fallback (review macro or parser coverage)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L20) `CPadLinkItem::CPadLinkItem(CPadDoc* pContainerDoc, LPCTSTR pszItemName)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp#L28) `CPadLinkItem::CPadLinkItem(CPadDoc* pContainerDoc, int nFrom, int nTo)`
