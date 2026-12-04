# RanSource/EditorText/paddoc.cpp

Source: [RanSource/EditorText/paddoc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp)

- Encoding: `utf-8-sig`; lines: 191
- Parsed function definitions: 11; syntax errors: 0
- Project membership: [RanSource/EditorText/EditorText.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L14) `EditorText.h` — relative-exact: [RanSource/EditorText/EditorText.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L15) `paddoc.h` — relative-exact: [RanSource/EditorText/paddoc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L16) `paditem.h` — relative-exact: [RanSource/EditorText/paditem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L17) `linkitem.h` — relative-exact: [RanSource/EditorText/linkitem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L18) `.\paddoc.h` — relative-exact: [RanSource/EditorText/paddoc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L19) `../Lib_Engine/Common/StringFile.h` — relative-exact: [RanSource/Lib_Engine/Common/StringFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringFile.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L20) `../Lib_Engine/Common/Rijndael.h` — relative-exact: [RanSource/Lib_Engine/Common/Rijndael.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Rijndael.h)

## Types, fields, declarations, enumerators and macros
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L23-L24) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L22) `#ifdef _DEBUG`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L23) `#define new DEBUG_NEW`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L24) `#endif`

## Function list
- [L44–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L44-L46) `CPadDoc::CPadDoc()` → [`CPadDoc`](../../symbols/45.md#sym-45c9d4bdd9458b9cd5167ad5af8ce188fce6a87a)
- [L48–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L48-L50) `CPadDoc::~CPadDoc()` → [`~CPadDoc`](../../symbols/78.md#sym-78c133fafe86e544825e688e454c756f4f673e29)
- [L52–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L52-L60) `void CPadDoc::DeleteContents()` → [`DeleteContents`](../../symbols/54.md#sym-54aabc2731217bdb48a1f488b2927c757a16a0d7)
- [L62–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L62-L67) `void CPadDoc::Serialize(CArchive& ar)` → [`Serialize`](../../symbols/6d.md#sym-6d6721069e94a67d89931555797dda0103cb23bb)
- [L69–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L69-L74) `COleServerItem* CPadDoc::OnGetEmbeddedItem()` → [`OnGetEmbeddedItem`](../../symbols/7e.md#sym-7e085ac9f579fd60fffe46f5cde7ab298516c9ca)
- [L76–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L76-L85) `COleServerItem* CPadDoc::OnGetLinkedItem(LPCTSTR lpszItemName)` → [`OnGetLinkedItem`](../../symbols/f4.md#sym-f4f47a08559a1c1961cdaff056079bce71929c46)
- [L89–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L89-L92) `void CPadDoc::OnViewUpdatenow()` → [`OnViewUpdatenow`](../../symbols/98.md#sym-9899d02c5b1946bd32a7f7806947936fe79a05f0)
- [L97–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L97-L101) `void CPadDoc::OnCancelInplace()` → [`OnCancelInplace`](../../symbols/a8.md#sym-a8e5fec5ce358928835e96e515ad76f3788a5c5a)
- [L103–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L103-L108) `void CPadDoc::SetSelection(int nBeg, int nEnd)` → [`SetSelection`](../../symbols/5d.md#sym-5db31598cd2f8c7549c077daad7f7d81237628bb)
- [L110–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L110-L145) `BOOL CPadDoc::OnOpenDocument(LPCTSTR lpszPathName)` → [`OnOpenDocument`](../../symbols/88.md#sym-888379c497927e2d8cc372953363e503cd4e1bc9)
- [L147–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L147-L191) `BOOL CPadDoc::OnSaveDocument(LPCTSTR lpszPathName)` → [`OnSaveDocument`](../../symbols/47.md#sym-47a985342adcd559b2ada124455ee385ba655bd4)

### CPadDoc::CPadDoc — [L44–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L44-L46)

`CPadDoc::CPadDoc()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CPadDoc::~CPadDoc — [L48–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L48-L50)

`CPadDoc::~CPadDoc()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CPadDoc::DeleteContents — [L52–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L52-L60)

`void CPadDoc::DeleteContents()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L54) **call_expression** `COleServerDoc::DeleteContents()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L55) **call_expression** `m_viewList.IsEmpty()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L55) **if_statement** `if (m_viewList.IsEmpty())`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L56) **return_statement** `return;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L57) **call_expression** `m_viewList.GetHead()`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L57) **cast_expression** `(CEditView*)m_viewList.GetHead()`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L57) **init_declarator** `* pView = (CEditView*)m_viewList.GetHead()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L58) **call_expression** `ASSERT_KINDOF(CEditView, pView)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L59) **call_expression** `pView->DeleteContents()`

### CPadDoc::Serialize — [L62–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L62-L67)

`void CPadDoc::Serialize(CArchive& ar)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L64) **call_expression** `m_viewList.GetHead()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L64) **cast_expression** `(CEditView*)m_viewList.GetHead()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L64) **init_declarator** `* pView = (CEditView*)m_viewList.GetHead()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L65) **call_expression** `ASSERT_KINDOF(CEditView, pView)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L66) **call_expression** `pView->SerializeRaw(ar)`

### CPadDoc::OnGetEmbeddedItem — [L69–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L69-L74)

`COleServerItem* CPadDoc::OnGetEmbeddedItem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L71) **init_declarator** `* pItem = new CEmbeddedItem(this)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L71) **new_expression** `new CEmbeddedItem(this)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L72) **call_expression** `ASSERT_VALID(pItem)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L73) **return_statement** `return pItem;`

### CPadDoc::OnGetLinkedItem — [L76–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L76-L85)

`COleServerItem* CPadDoc::OnGetLinkedItem(LPCTSTR lpszItemName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L78-L79) **init_declarator** `*pItem = (CPadLinkItem*)COleServerDoc::OnGetLinkedItem(lpszItemName)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L79) **call_expression** `COleServerDoc::OnGetLinkedItem(lpszItemName)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L79) **cast_expression** `(CPadLinkItem*)COleServerDoc::OnGetLinkedItem(lpszItemName)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L80) **binary_expression** `pItem == NULL`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L80) **if_statement** `if (pItem == NULL)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L81) **assignment_expression** `pItem = new CPadLinkItem(this, lpszItemName)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L81) **new_expression** `new CPadLinkItem(this, lpszItemName)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L83) **call_expression** `ASSERT_VALID(pItem)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L84) **return_statement** `return pItem;`

### CPadDoc::OnViewUpdatenow — [L89–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L89-L92)

`void CPadDoc::OnViewUpdatenow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L91) **call_expression** `UpdateAllItems(NULL)`

### CPadDoc::OnCancelInplace — [L97–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L97-L101)

`void CPadDoc::OnCancelInplace()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L99) **call_expression** `IsInPlaceActive()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L99) **if_statement** `if (IsInPlaceActive())`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L100) **call_expression** `OnDeactivateUI(FALSE)`

### CPadDoc::SetSelection — [L103–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L103-L108)

`void CPadDoc::SetSelection(int nBeg, int nEnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L105) **call_expression** `m_viewList.GetHead()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L105) **cast_expression** `(CEditView*)m_viewList.GetHead()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L105) **init_declarator** `* pView = (CEditView*)m_viewList.GetHead()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L106) **call_expression** `ASSERT_KINDOF(CEditView, pView)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L107) **call_expression** `pView->GetEditCtrl()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L107) **call_expression** `pView->GetEditCtrl().SetSel(nBeg, nEnd)`

### CPadDoc::OnOpenDocument — [L110–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L110-L145)

`BOOL CPadDoc::OnOpenDocument(LPCTSTR lpszPathName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L112) **call_expression** `COleServerDoc::OnOpenDocument(lpszPathName)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L112) **if_statement** `if (!COleServerDoc::OnOpenDocument(lpszPathName))`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L112) **unary_expression** `!COleServerDoc::OnOpenDocument(lpszPathName)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L113) **return_statement** `return FALSE;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L115) **init_declarator** `ext[_MAX_EXT] = {0}`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L116) **call_expression** `_splitpath( lpszPathName, NULL, NULL, NULL, ext )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L119) **call_expression** `strExt.MakeUpper()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L121) **binary_expression** `strExt != _T("<string>")`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L121) **binary_expression** `strExt != _T("<string>") && strExt != _T("<string>")`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L121) **call_expression** `_T("<string>")`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L121) **if_statement** `if( strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") )`
- [L121–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L121-L122) **binary_expression** `strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>")`
- [L121–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L121-L122) **binary_expression** `strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>")`
- [L121–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L121-L123) **binary_expression** `strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>")`
- [L121–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L121-L123) **binary_expression** `strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>")`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L122) **binary_expression** `strExt != _T("<string>")`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L122) **call_expression** `_T("<string>")`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L123) **binary_expression** `strExt != _T("<string>")`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L123) **call_expression** `_T("<string>")`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L125) **binary_expression** `IDNO == AfxMessageBox( "<string>", MB_YESNO )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L125) **call_expression** `AfxMessageBox( "<string>", MB_YESNO )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L125) **if_statement** `if( IDNO == AfxMessageBox( "<string>", MB_YESNO ) )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L126) **return_statement** `return TRUE;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L130) **call_expression** `StrFile.Open ( lpszPathName, TRUE )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L130) **if_statement** `if ( !StrFile.Open ( lpszPathName, TRUE ) )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L130) **unary_expression** `!StrFile.Open ( lpszPathName, TRUE )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L131) **return_statement** `return FALSE;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L134) **call_expression** `StrFile.GetNextLine(strLine)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L134) **while_statement** `while ( StrFile.GetNextLine(strLine) )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L136) **assignment_expression** `strLine += "<string>"`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L137) **assignment_expression** `strTemp += strLine`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L140) **binary_expression** `strTemp.GetLength()-2`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L140) **call_expression** `strTemp.GetLength()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L140) **call_expression** `strTemp.SetAt(strTemp.GetLength()-2, NULL)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L142) **call_expression** `m_viewList.GetHead()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L142) **call_expression** `reinterpret_cast<CEditView*>(m_viewList.GetHead())`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L142) **call_expression** `reinterpret_cast<CEditView*>(m_viewList.GetHead())->SetWindowText(strTemp.GetString())`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L142) **call_expression** `strTemp.GetString()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L144) **return_statement** `return TRUE;`

### CPadDoc::OnSaveDocument — [L147–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L147-L191)

`BOOL CPadDoc::OnSaveDocument(LPCTSTR lpszPathName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L149) **init_declarator** `ext[_MAX_EXT] = {0}`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L150) **call_expression** `_splitpath( lpszPathName, NULL, NULL, NULL, ext )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L153) **call_expression** `strExt.MakeUpper()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L155) **binary_expression** `strExt != _T("<string>")`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L155) **binary_expression** `strExt != _T("<string>") && strExt != _T("<string>")`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L155) **call_expression** `_T("<string>")`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L155) **if_statement** `if( strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") )`
- [L155–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L155-L156) **binary_expression** `strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>")`
- [L155–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L155-L156) **binary_expression** `strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>")`
- [L155–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L155-L157) **binary_expression** `strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>")`
- [L155–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L155-L157) **binary_expression** `strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>") && strExt != _T("<string>")`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L156) **binary_expression** `strExt != _T("<string>")`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L156) **call_expression** `_T("<string>")`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L157) **binary_expression** `strExt != _T("<string>")`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L157) **call_expression** `_T("<string>")`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L159) **binary_expression** `IDNO == AfxMessageBox( "<string>", MB_YESNO )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L159) **call_expression** `AfxMessageBox( "<string>", MB_YESNO )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L159) **if_statement** `if( IDNO == AfxMessageBox( "<string>", MB_YESNO ) )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L160) **call_expression** `COleServerDoc::OnSaveDocument(lpszPathName)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L160) **return_statement** `return COleServerDoc::OnSaveDocument(lpszPathName);`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L164) **call_expression** `m_viewList.GetHead()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L164) **call_expression** `reinterpret_cast<CEditView*>(m_viewList.GetHead())`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L164) **call_expression** `reinterpret_cast<CEditView*>(m_viewList.GetHead())->GetWindowText(strTemp)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L166) **binary_expression** `strTemp.GetLength() == 0`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L166) **call_expression** `strTemp.GetLength()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L166) **if_statement** `if ( strTemp.GetLength() == 0 )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L168) **assignment_expression** `strTemp += "<string>"`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L169) **assignment_expression** `strTemp += "<string>"`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L173) **binary_expression** `CRijndael::VERSION-1`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L173) **call_expression** `CRijndael::sm_Version[CRijndael::VERSION-1].c_str()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L173) **call_expression** `oRijndael.Initialize( CRijndael::VERSION, CRijndael::sm_Version[CRijndael::VERSION-1].c_str(), CRijndael::sm_KeyLength[CRijndael::VERSION-1] )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L175) **call_expression** `oRijndael.GetEncryptStringLength( strTemp )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L175) **init_declarator** `nLen = oRijndael.GetEncryptStringLength( strTemp )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L176) **init_declarator** `* szBuffer = new char[nLen]`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L176) **new_expression** `new char[nLen]`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L178) **call_expression** `oRijndael.EncryptEx( strTemp.GetString(), szBuffer, strTemp.GetLength() )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L178) **call_expression** `strTemp.GetLength()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L178) **call_expression** `strTemp.GetString()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L179) **init_declarator** `nVersion = CRijndael::VERSION`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L182) **binary_expression** `CFile::modeCreate\|CFile::modeWrite`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L182) **call_expression** `file.Open( lpszPathName, CFile::modeCreate\|CFile::modeWrite )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L183) **call_expression** `file.Write( &nVersion, sizeof(int) )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L183) **sizeof_expression** `sizeof(int)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L184) **call_expression** `file.Write( szBuffer, nLen )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L185) **call_expression** `file.Close()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L187) **delete_expression** `delete [] szBuffer`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L189) **call_expression** `SetModifiedFlag(FALSE)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L190) **return_statement** `return TRUE;`

## Global, member initializer and inline expression evidence
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L29) **call_expression** `IMPLEMENT_DYNCREATE(CPadDoc, COleServerDoc)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L31) **call_expression** `BEGIN_MESSAGE_MAP(CPadDoc, COleServerDoc)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L33) **call_expression** `ON_COMMAND(ID_VIEW_UPDATENOW, OnViewUpdatenow)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L34) **call_expression** `ON_COMMAND(ID_CANCEL_INPLACE, OnCancelInplace)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L39) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ASSERT_KINDOF`](../../symbols/87.md#sym-876bc3eafe753eb32b0cd7ac67cd8f73f42a9e8f): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L58), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L65), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L106)
- [`ASSERT_VALID`](../../symbols/29.md#sym-29e45f3e0e8c8c73bb59d7566865240313bc394d): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L72), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L83)
- [`AfxMessageBox`](../../symbols/d9.md#sym-d972b91c14e79e141ce8490c09cf38511864650b): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L125), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L159)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L31)
- [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L185)
- [`DeleteContents`](../../symbols/54.md#sym-54aabc2731217bdb48a1f488b2927c757a16a0d7): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L54), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L59)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L39)
- [`EncryptEx`](../../symbols/84.md#sym-841cfcf9f958549a2b5ec3d87b3e778173de4cd4): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L178)
- [`GetEditCtrl`](../../symbols/85.md#sym-85980254382284c6df8b0b6d28b51d1685918299): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L107)
- [`GetEncryptStringLength`](../../symbols/db.md#sym-db5169d3b8d5aa781a174ee4afe66f4ddc407766): [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L175)
- [`GetHead`](../../symbols/5e.md#sym-5e62b5749aac66287752761668371705dc7de953): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L57), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L64), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L105), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L142), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L164)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L140), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L166), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L178)
- [`GetNextLine`](../../symbols/be.md#sym-beddec1eaf237543f15aa785e36500b336b1ba4a): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L134)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L142), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L178)
- [`GetWindowText`](../../symbols/24.md#sym-24872ad7e1ab9db50d99287bd54f74da9ea3ec1b): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L164)
- [`IMPLEMENT_DYNCREATE`](../../symbols/84.md#sym-84e042df9ce13fe2986194bc04575c885c2e6d36): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L29)
- [`Initialize`](../../symbols/a4.md#sym-a459dff3012da591453989e5860a6fd825f63ce3): [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L173)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L55)
- [`IsInPlaceActive`](../../symbols/b3.md#sym-b37b8900bf79e1293529daf859fe375b26261976): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L99)
- [`MakeUpper`](../../symbols/da.md#sym-daa99140d6cd547acdf8f6b424e041e10e1517e7): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L119), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L153)
- [`ON_COMMAND`](../../symbols/8a.md#sym-8aab9dd3125e41b0b7e5e4b04b4b5130ce59eb4f): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L33), [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L34)
- [`OnDeactivateUI`](../../symbols/4a.md#sym-4a8935c9c53fd5bf726bc3523f39560839c1d274): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L100)
- [`OnGetLinkedItem`](../../symbols/f4.md#sym-f4f47a08559a1c1961cdaff056079bce71929c46): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L79)
- [`OnOpenDocument`](../../symbols/88.md#sym-888379c497927e2d8cc372953363e503cd4e1bc9): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L112)
- [`OnSaveDocument`](../../symbols/47.md#sym-47a985342adcd559b2ada124455ee385ba655bd4): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L160)
- [`Open`](../../symbols/cf.md#sym-cf9b77061f7b3126b49d50a6fa68f7ca8c26b7a3): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L130), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L182)
- [`SerializeRaw`](../../symbols/80.md#sym-8068c5bfe82cee7f8d22cb323b804d3e99c321b1): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L66)
- [`SetAt`](../../symbols/ab.md#sym-ab45ab5dc02319e756864ed9483f5c239dcd2d80): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L140)
- [`SetModifiedFlag`](../../symbols/5b.md#sym-5bec95a9c49cb280e171c432e221b7d57270c026): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L189)
- [`SetSel`](../../symbols/2a.md#sym-2ace47ccca459052c7588f225227c5fb3cbdea36): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L107)
- [`SetWindowText`](../../symbols/20.md#sym-207e720194a279bde6daaf9a65fffc4fe0aa6eda): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L142)
- [`UpdateAllItems`](../../symbols/05.md#sym-055727df96409da0f6ebbfff6a1633f7776d9e6d): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L91)
- [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c): [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L183), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L184)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L121), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L122), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L123), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L155), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L156), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L157)
- [`_splitpath`](../../symbols/a6.md#sym-a667d2f7d19c7f057f9cc4074d87a3ef785daee0): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L116), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L150)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L173)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L142), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L164)

## Lexical fallback (review macro or parser coverage)
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L69) `COleServerItem* CPadDoc::OnGetEmbeddedItem()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp#L76) `COleServerItem* CPadDoc::OnGetLinkedItem(LPCTSTR lpszItemName)`
