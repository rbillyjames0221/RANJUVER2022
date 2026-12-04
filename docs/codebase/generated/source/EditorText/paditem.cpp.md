# RanSource/EditorText/paditem.cpp

Source: [RanSource/EditorText/paditem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp)

- Encoding: `utf-8-sig`; lines: 223
- Parsed function definitions: 7; syntax errors: 3
- Project membership: [RanSource/EditorText/EditorText.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L11) `padview.h` — relative-exact: [RanSource/EditorText/padview.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/padview.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L12) `paddoc.h` — relative-exact: [RanSource/EditorText/paddoc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L13) `paditem.h` — relative-exact: [RanSource/EditorText/paditem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L14) `limits.h` — external/unresolved
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L15) `winnls.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L47–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L47-L49) **declaration** `END_TRY return bResult;`
- [L94–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L94-L97) **declaration** `END_TRY // release access to edit buffer if (lpszText != NULL)`

## Conditional compilation and directives
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L80) `#ifdef _UNICODE`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L89) `#else`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L92) `#endif`

## Function list
- [L19–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L19-L27) `CEmbeddedItem::CEmbeddedItem(CPadDoc* pContainerDoc) : COleServerItem(pContainerDoc, TRUE)` → [`CEmbeddedItem`](../../symbols/9b.md#sym-9b1e81dc831aae474309dfef55e30e9a60a34101)
- [L29–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L29-L46) `BOOL CEmbeddedItem::OnRenderFileData(LPFORMATETC lpFormatEtc, CFile* pFile)` → [`OnRenderFileData`](../../symbols/e6.md#sym-e6bfe32a2854cc87733f59ad5f2ab61eaf4725dc)
- [L52–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L52-L64) `CPadView* CEmbeddedItem::GetView() const` → [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446)
- [L66–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L66-L93) `void CEmbeddedItem::SaveToFile(CFile* pFile)` → [`SaveToFile`](../../symbols/50.md#sym-50c3d2486ff8743ed209309db1bcdd7ec0bbbd8d)
- [L101–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L101-L115) `void CEmbeddedItem::Serialize(CArchive& ar)` → [`Serialize`](../../symbols/6d.md#sym-6d6721069e94a67d89931555797dda0103cb23bb)
- [L117–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L117-L126) `BOOL CEmbeddedItem::OnGetExtent(DVASPECT dwDrawAspect, CSize& rSize)` → [`OnGetExtent`](../../symbols/7c.md#sym-7c3c7f5b192358d560002daeb2984780bcd21b74)
- [L128–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L128-L221) `BOOL CEmbeddedItem::OnDraw(CDC* pDC, CSize& rSize)` → [`OnDraw`](../../symbols/a3.md#sym-a333e00977a28bd8cf40eb2189eef86009722f88)

### CEmbeddedItem::CEmbeddedItem — [L19–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L19-L27)

`CEmbeddedItem::CEmbeddedItem(CPadDoc* pContainerDoc) : COleServerItem(pContainerDoc, TRUE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L22) **assignment_expression** `m_nBeg = 0`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L23) **assignment_expression** `m_nEnd = UINT_MAX`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L26) **call_expression** `GetDataSource()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L26) **call_expression** `GetDataSource()->DelayRenderFileData(CF_TEXT)`

### CEmbeddedItem::OnRenderFileData — [L29–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L29-L46)

`BOOL CEmbeddedItem::OnRenderFileData(LPFORMATETC lpFormatEtc, CFile* pFile)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L31) **binary_expression** `lpFormatEtc != NULL`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L31) **call_expression** `ASSERT(lpFormatEtc != NULL)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L32) **binary_expression** `lpFormatEtc->cfFormat != CF_TEXT`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L32) **if_statement** `if (lpFormatEtc->cfFormat != CF_TEXT)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L33) **call_expression** `COleServerItem::OnRenderFileData(lpFormatEtc, pFile)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L33) **return_statement** `return COleServerItem::OnRenderFileData(lpFormatEtc, pFile);`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L35) **init_declarator** `bResult = FALSE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L39) **call_expression** `SaveToFile(pFile)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L42) **init_declarator** `chZero = "<string>"`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L43) **call_expression** `pFile->Write(&chZero, sizeof(char))`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L43) **sizeof_expression** `sizeof(char)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L45) **assignment_expression** `bResult = TRUE`

### CEmbeddedItem::GetView — [L52–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L52-L64)

`CPadView* CEmbeddedItem::GetView() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L54) **call_expression** `GetDocument()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L54) **init_declarator** `* pDoc = GetDocument()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L55) **call_expression** `ASSERT_VALID(pDoc)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L56) **call_expression** `pDoc->GetFirstViewPosition()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L56) **init_declarator** `pos = pDoc->GetFirstViewPosition()`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L57) **binary_expression** `pos == NULL`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L57) **if_statement** `if (pos == NULL)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L58) **return_statement** `return NULL;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L60) **call_expression** `pDoc->GetNextView(pos)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L60) **cast_expression** `(CPadView*)pDoc->GetNextView(pos)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L60) **init_declarator** `* pView = (CPadView*)pDoc->GetNextView(pos)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L61) **call_expression** `ASSERT_VALID(pView)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L62) **call_expression** `ASSERT_KINDOF(CPadView, pView)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L63) **return_statement** `return pView;`

### CEmbeddedItem::SaveToFile — [L66–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L66-L93)

`void CEmbeddedItem::SaveToFile(CFile* pFile)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L68) **call_expression** `GetView()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L68) **init_declarator** `* pView = GetView()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L69) **init_declarator** `lpszText = NULL`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L74) **assignment_expression** `lpszText = pView->LockBuffer()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L74) **call_expression** `pView->LockBuffer()`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L77) **call_expression** `pView->GetWindowTextLength()`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L77) **init_declarator** `nEnd = pView->GetWindowTextLength()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L78) **call_expression** `min(m_nBeg, nEnd)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L78) **init_declarator** `nBeg = min(m_nBeg, nEnd)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L79) **assignment_expression** `nEnd = min(m_nEnd, nEnd)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L79) **call_expression** `min(m_nEnd, nEnd)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L82) **binary_expression** `lpszText+nBeg`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L82) **binary_expression** `nEnd-nBeg`
- [L82–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L82-L83) **call_expression** `WideCharToMultiByte(CP_ACP, 0, lpszText+nBeg, nEnd-nBeg, NULL, 0, NULL, NULL)`
- [L82–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L82-L83) **init_declarator** `nLen = WideCharToMultiByte(CP_ACP, 0, lpszText+nBeg, nEnd-nBeg, NULL, 0, NULL, NULL)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L84) **init_declarator** `* pszTemp = new char[nLen]`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L84) **new_expression** `new char[nLen]`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L85) **binary_expression** `lpszText+nBeg`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L85) **binary_expression** `nEnd-nBeg`
- [L85–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L85-L86) **call_expression** `WideCharToMultiByte(CP_ACP, 0, lpszText+nBeg, nEnd-nBeg, pszTemp, nLen, NULL, NULL)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L87) **call_expression** `pFile->Write(pszTemp, nLen)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L88) **delete_expression** `delete[] pszTemp`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L91) **binary_expression** `(nEnd-nBeg) * sizeof(char)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L91) **binary_expression** `lpszText+nBeg`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L91) **binary_expression** `nEnd-nBeg`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L91) **call_expression** `pFile->Write(lpszText+nBeg, (nEnd-nBeg) * sizeof(char))`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L91) **sizeof_expression** `sizeof(char)`

### CEmbeddedItem::Serialize — [L101–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L101-L115)

`void CEmbeddedItem::Serialize(CArchive& ar)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L103) **call_expression** `ar.IsStoring()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L103) **if_statement** `if (ar.IsStoring())`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L106) **call_expression** `ar.Flush()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L107) **call_expression** `ar.GetFile()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L107) **init_declarator** `* pFile = ar.GetFile()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L108) **call_expression** `SaveToFile(pFile)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L113) **call_expression** `GetDocument()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L113) **call_expression** `GetDocument()->Serialize(ar)`

### CEmbeddedItem::OnGetExtent — [L117–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L117-L126)

`BOOL CEmbeddedItem::OnGetExtent(DVASPECT dwDrawAspect, CSize& rSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L119) **binary_expression** `dwDrawAspect != DVASPECT_CONTENT`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L119) **if_statement** `if (dwDrawAspect != DVASPECT_CONTENT)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L120) **call_expression** `COleServerItem::OnGetExtent(dwDrawAspect, rSize)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L120) **return_statement** `return COleServerItem::OnGetExtent(dwDrawAspect, rSize);`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L123) **init_declarator** `dc(NULL)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L124) **call_expression** `dc.IntersectClipRect(0, 0, 0, 0)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L125) **call_expression** `OnDraw(&dc, rSize)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L125) **return_statement** `return OnDraw(&dc, rSize);`

### CEmbeddedItem::OnDraw — [L128–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L128-L221)

`BOOL CEmbeddedItem::OnDraw(CDC* pDC, CSize& rSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L131) **call_expression** `GetView()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L131) **init_declarator** `* pView = GetView()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L140) **binary_expression** `pView == NULL`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L140) **if_statement** `if (pView == NULL)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L141) **return_statement** `return FALSE;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L148) **call_expression** `pView->GetClientRect(&rectClient)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L149) **call_expression** `rectClient.InflateRect(-1,-1)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L151) **binary_expression** `pView->GetStyle() & WS_HSCROLL`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L151) **call_expression** `pView->GetStyle()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L151) **if_statement** `if (pView->GetStyle() & WS_HSCROLL)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L152) **update_expression** `rectClient.bottom++`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L153) **binary_expression** `pView->GetStyle() & WS_VSCROLL`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L153) **call_expression** `pView->GetStyle()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L153) **if_statement** `if (pView->GetStyle() & WS_VSCROLL)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L154) **update_expression** `rectClient.right++`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L159) **call_expression** `pView->GetEditCtrl()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L159) **call_expression** `pView->GetEditCtrl().GetRect(&rectEdit)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L161) **call_expression** `rectEdit.IsRectEmpty()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L161) **if_statement** `if (rectEdit.IsRectEmpty())`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L162) **call_expression** `rectEdit.SetRect(4,4,4,4)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L164) **binary_expression** `rectEdit.left - rectClient.left`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L164) **init_declarator** `HorzMargin = rectEdit.left - rectClient.left`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L165) **binary_expression** `rectEdit.top - rectClient.top`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L165) **init_declarator** `VertMargin = rectEdit.top - rectClient.top`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L167) **call_expression** `margin.SetRect(HorzMargin,VertMargin,HorzMargin,VertMargin)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L169) **binary_expression** `pView->GetStyle() & WS_HSCROLL`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L169) **call_expression** `pView->GetStyle()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L169) **if_statement** `if (pView->GetStyle() & WS_HSCROLL)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L170) **update_expression** `margin.bottom++`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L171) **binary_expression** `pView->GetStyle() & WS_VSCROLL`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L171) **call_expression** `pView->GetStyle()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L171) **if_statement** `if (pView->GetStyle() & WS_VSCROLL)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L172) **update_expression** `margin.right++`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L176) **call_expression** `pView->GetFont()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L176) **init_declarator** `* pFont = pView->GetFont()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L177) **init_declarator** `* pOldFont = NULL`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L178) **binary_expression** `pFont != NULL`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L178) **if_statement** `if (pFont != NULL)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L179) **assignment_expression** `pOldFont = pDC->SelectObject(pFont)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L179) **call_expression** `pDC->SelectObject(pFont)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L183) **assignment_expression** `rect.left += margin.left`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L184) **assignment_expression** `rect.top += margin.top`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L185) **assignment_expression** `rect.right -= margin.right`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L186) **assignment_expression** `rect.bottom = INT_MAX`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L188) **call_expression** `pDC->SetBkMode(TRANSPARENT)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L191) **call_expression** `pDC->SaveDC()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L192) **call_expression** `pDC->IntersectClipRect(0, 0, 0, 0)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L193) **binary_expression** `pView->PrintInsideRect(pDC, rect, m_nBeg, m_nEnd) == 0`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L193) **call_expression** `pView->PrintInsideRect(pDC, rect, m_nBeg, m_nEnd)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L193) **if_statement** `if (pView->PrintInsideRect(pDC, rect, m_nBeg, m_nEnd) == 0)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L196) **call_expression** `pDC->GetTextMetrics(&tm)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L197) **assignment_expression** `rect.bottom = rect.top + tm.tmHeight + tm.tmExternalLeading`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L197) **binary_expression** `rect.top + tm.tmHeight`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L197) **binary_expression** `rect.top + tm.tmHeight + tm.tmExternalLeading`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L199) **call_expression** `pDC->RestoreDC(-1)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L202) **binary_expression** `rect.left-margin.left`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L202) **binary_expression** `rect.top-margin.top`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L202) **call_expression** `pDC->SetWindowOrg(rect.left-margin.left,rect.top-margin.top)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L203) **binary_expression** `margin.left + rect.Width()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L203) **binary_expression** `margin.left + rect.Width() + margin.right`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L203) **call_expression** `rect.Width()`
- [L203–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L203-L204) **call_expression** `pDC->SetWindowExt(margin.left + rect.Width() + margin.right, margin.top + rect.Height() + margin.bottom)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L204) **binary_expression** `margin.top + rect.Height()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L204) **binary_expression** `margin.top + rect.Height() + margin.bottom`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L204) **call_expression** `rect.Height()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L205) **call_expression** `pView->PrintInsideRect(pDC, rect, m_nBeg, m_nEnd)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L208) **assignment_expression** `rect.left -= margin.left`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L209) **assignment_expression** `rect.top -= margin.top`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L210) **assignment_expression** `rect.right += margin.right`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L211) **assignment_expression** `rect.bottom += margin.bottom`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L214) **binary_expression** `pOldFont != NULL`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L214) **if_statement** `if (pOldFont != NULL)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L215) **call_expression** `pDC->SelectObject(pOldFont)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L218) **assignment_expression** `rSize = rect.Size()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L218) **call_expression** `rect.Size()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L219) **call_expression** `pDC->LPtoHIMETRIC(&rSize)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L220) **return_statement** `return TRUE;`

## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L17) **call_expression** `IMPLEMENT_DYNAMIC(CEmbeddedItem, COleServerItem)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L97) **binary_expression** `lpszText != NULL`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L97) **init_declarator** `if (lpszText != NULL)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L98) **call_expression** `pView->UnlockBuffer()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L31)
- [`ASSERT_KINDOF`](../../symbols/87.md#sym-876bc3eafe753eb32b0cd7ac67cd8f73f42a9e8f): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L62)
- [`ASSERT_VALID`](../../symbols/29.md#sym-29e45f3e0e8c8c73bb59d7566865240313bc394d): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L55), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L61)
- [`DelayRenderFileData`](../../symbols/53.md#sym-53fefab8bf5f050fa7e57930da7b85f38451b4ce): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L26)
- [`Flush`](../../symbols/7c.md#sym-7c936d7c5a91dca9198671c84f6c29001e1635e0): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L106)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L148)
- [`GetDataSource`](../../symbols/6d.md#sym-6d1b20f5ade228e249e45a4c483c216b73379c29): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L26)
- [`GetDocument`](../../symbols/06.md#sym-06dbdbffd00fbf9e4a21d8a8c4f5261614b2313d): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L54), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L113)
- [`GetEditCtrl`](../../symbols/85.md#sym-85980254382284c6df8b0b6d28b51d1685918299): [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L159)
- [`GetFile`](../../symbols/50.md#sym-508b776a5f8040635d99f72531652964fc2cc0be): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L107)
- [`GetFirstViewPosition`](../../symbols/b0.md#sym-b027052b4db3d0724a2ff4f4c605dc8f1ffc3190): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L56)
- [`GetFont`](../../symbols/f7.md#sym-f72117eec344dfccd4347350f62ee308b21c1630): [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L176)
- [`GetNextView`](../../symbols/0f.md#sym-0f2729d5d5cfa9557a4e5bc01dfece21cf1a60b5): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L60)
- [`GetRect`](../../symbols/e8.md#sym-e8f380f8f78261ab462dfcbefdc41e5fd04d235a): [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L159)
- [`GetStyle`](../../symbols/5b.md#sym-5b3c9ae33da26980d46fd6a8ec01123937e5d08d): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L151), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L153), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L169), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L171)
- [`GetTextMetrics`](../../symbols/1b.md#sym-1b63a7610b52bf579f71586534534eaa3ad177c8): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L196)
- [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L68), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L131)
- [`GetWindowTextLength`](../../symbols/51.md#sym-51edc178c257a4ac061fa9f53a84f1e560f0c5a8): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L77)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L204)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L17)
- [`InflateRect`](../../symbols/48.md#sym-485c27f24f954bd0a023f39df58310c74fab44a6): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L149)
- [`IntersectClipRect`](../../symbols/29.md#sym-29dcb0f10b972bc8d052d69f6dd6a0a9d856de36): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L124), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L192)
- [`IsRectEmpty`](../../symbols/06.md#sym-06bbeea560547783fff77a6fd10caec57b57ddfd): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L161)
- [`IsStoring`](../../symbols/27.md#sym-2738d641fc8154f26f8214ed9a4bdd85dd100b1b): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L103)
- [`LPtoHIMETRIC`](../../symbols/c0.md#sym-c04dd0e215b6be2946d838192e186c3f17b14007): [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L219)
- [`LockBuffer`](../../symbols/11.md#sym-11817a63f744500fc455f436e63970db7a68e5cb): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L74)
- [`OnDraw`](../../symbols/a3.md#sym-a333e00977a28bd8cf40eb2189eef86009722f88): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L125)
- [`OnGetExtent`](../../symbols/7c.md#sym-7c3c7f5b192358d560002daeb2984780bcd21b74): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L120)
- [`OnRenderFileData`](../../symbols/e6.md#sym-e6bfe32a2854cc87733f59ad5f2ab61eaf4725dc): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L33)
- [`PrintInsideRect`](../../symbols/c4.md#sym-c436cc1dd99c4b12658f25bb33d2fb1361785b8f): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L193), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L205)
- [`RestoreDC`](../../symbols/d2.md#sym-d2fa56e7c4bac533c9fdd1cb283811a91a8dfc76): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L199)
- [`SaveDC`](../../symbols/97.md#sym-9767074e77cea14518bc2af53b93b7158956ad09): [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L191)
- [`SaveToFile`](../../symbols/50.md#sym-50c3d2486ff8743ed209309db1bcdd7ec0bbbd8d): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L39), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L108)
- [`SelectObject`](../../symbols/a1.md#sym-a1febeacddc26412a79f1f9ea7f225f5cf2835f9): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L179), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L215)
- [`Serialize`](../../symbols/6d.md#sym-6d6721069e94a67d89931555797dda0103cb23bb): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L113)
- [`SetBkMode`](../../symbols/84.md#sym-846036ec3ae1584099a09bf7658222743ce78b3d): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L188)
- [`SetRect`](../../symbols/3b.md#sym-3be7f9a80f3b0a7603eeb1b2b46bc8a3caab853e): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L162), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L167)
- [`SetWindowExt`](../../symbols/82.md#sym-82bcedc5f07711e3150f5930c935cf614204b3d4): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L203)
- [`SetWindowOrg`](../../symbols/37.md#sym-3736c78c875d97c4853cb27a4e6cf5028c93788b): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L202)
- [`Size`](../../symbols/b7.md#sym-b7152342a267362add3c0d7f69f720f7a9c76c9e): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L218)
- [`UnlockBuffer`](../../symbols/05.md#sym-05a23397276f7a17a2844fbb3bf005b082218485): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L98)
- [`WideCharToMultiByte`](../../symbols/88.md#sym-885413bc05fae204efcbfac9fd1f886a3464b6c8): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L82), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L85)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L203)
- [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L43), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L87), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L91)
- [`min`](../../symbols/b6.md#sym-b6c935d4f3c7b220fa038613a1f9c1b56b255a86): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L78), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L79)

## Lexical fallback (review macro or parser coverage)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L19) `CEmbeddedItem::CEmbeddedItem(CPadDoc* pContainerDoc)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L29) `BOOL CEmbeddedItem::OnRenderFileData(LPFORMATETC lpFormatEtc, CFile* pFile)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L49) `return bResult;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L52) `CPadView* CEmbeddedItem::GetView() const`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L66) `void CEmbeddedItem::SaveToFile(CFile* pFile)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L110) `else`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L128) `BOOL CEmbeddedItem::OnDraw(CDC* pDC, CSize& rSize)`

## Parser issue locations
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L49) ERROR
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L50) ERROR
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp#L99) ERROR
