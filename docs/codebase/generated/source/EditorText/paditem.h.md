# RanSource/EditorText/paditem.h

Source: [RanSource/EditorText/paditem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h)

- Encoding: `utf-8-sig`; lines: 45
- Parsed function definitions: 1; syntax errors: 1
- Project membership: [RanSource/EditorText/EditorText.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L14-L15) **preproc_def** `#define __PADITEM_H__`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L16) **class_specifier** `CPadDoc`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L17) **class_specifier** `CPadView`
- [L19–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L19-L43) **class_specifier** `CEmbeddedItem`
- [L21–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L21-L25) **field_declaration** `DECLARE_DYNAMIC(CEmbeddedItem) // Constructors public: CEmbeddedItem(CPadDoc* pContainerDoc);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L28) **field_declaration** `UINT m_nBeg, m_nEnd;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L31) **field_declaration** `CPadView* GetView() const;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L35) **field_declaration** `virtual BOOL OnDraw(CDC* pDC, CSize& rSize);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L36) **field_declaration** `virtual BOOL OnGetExtent(DVASPECT dwDrawAspect, CSize& rSize);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L39) **field_declaration** `virtual BOOL OnRenderFileData(LPFORMATETC lpFormatEtc, CFile* pFile);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L40) **field_declaration** `virtual void Serialize(CArchive& ar);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L42) **field_declaration** `void SaveToFile(CFile* pFile);`

## Conditional compilation and directives
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L13) `#ifndef __PADITEM_H__`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L14) `#define __PADITEM_H__`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L45) `#endif`

## Function list
- [L29–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L29-L30) `CPadDoc* GetDocument() const` → [`GetDocument`](../../symbols/06.md#sym-06dbdbffd00fbf9e4a21d8a8c4f5261614b2313d)

### GetDocument — [L29–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L29-L30)

`CPadDoc* GetDocument() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L30) **call_expression** `COleServerItem::GetDocument()`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L30) **cast_expression** `(CPadDoc*) COleServerItem::GetDocument()`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L30) **return_statement** `return (CPadDoc*) COleServerItem::GetDocument();`

## Global, member initializer and inline expression evidence
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L25) **binary_expression** `CPadDoc* pContainerDoc`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L25) **call_expression** `CEmbeddedItem(CPadDoc* pContainerDoc)`

## Call-name cross-reference candidates
- [`CEmbeddedItem`](../../symbols/9b.md#sym-9b1e81dc831aae474309dfef55e30e9a60a34101): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L25)
- [`GetDocument`](../../symbols/06.md#sym-06dbdbffd00fbf9e4a21d8a8c4f5261614b2313d): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L30)

## Lexical fallback (review macro or parser coverage)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L29) `CPadDoc* GetDocument() const`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L31) `CPadView* GetView() const;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L35) `virtual BOOL OnDraw(CDC* pDC, CSize& rSize);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L39) `virtual BOOL OnRenderFileData(LPFORMATETC lpFormatEtc, CFile* pFile);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L42) `void SaveToFile(CFile* pFile);`

## Parser issue locations
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h#L24) ERROR
