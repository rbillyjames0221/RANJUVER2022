# RanSource/EditorText/ipframe.h

Source: [RanSource/EditorText/ipframe.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h)

- Encoding: `utf-8-sig`; lines: 49
- Parsed function definitions: 0; syntax errors: 2
- Project membership: [RanSource/EditorText/EditorText.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L13–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L13-L47) **class_specifier** `CInPlaceFrame`
- [L18–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L18-L20) **field_declaration** `DECLARE_DYNCREATE(CInPlaceFrame) public: CInPlaceFrame();`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L30) **declaration** `virtual ~CInPlaceFrame();`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L32) **field_declaration** `virtual void AssertValid() const;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L33) **field_declaration** `virtual void Dump(CDumpContext& dc) const;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L35) **field_declaration** `BOOL OnCreateControlBars(CWnd* pWndFrame, CWnd* pWndDoc);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L38) **field_declaration** `CToolBar m_wndToolBar;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L39) **field_declaration** `COleResizeBar m_wndResizeBar;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L44) **field_declaration** `afx_msg int OnCreate(LPCREATESTRUCT lpCreateStruct);`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L46) **declaration** `DECLARE_MESSAGE_MAP()`

## Conditional compilation and directives
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L31) `#ifdef _DEBUG`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L34) `#endif`

## Global, member initializer and inline expression evidence
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L20) **call_expression** `CInPlaceFrame()`

## Call-name cross-reference candidates
- [`CInPlaceFrame`](../../symbols/64.md#sym-6403e8d78757c59b1f9ebd6be97b022bdc2f0911): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L20)

## Lexical fallback (review macro or parser coverage)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L35) `BOOL OnCreateControlBars(CWnd* pWndFrame, CWnd* pWndDoc);`

## Parser issue locations
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L19) ERROR
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h#L44) ERROR
