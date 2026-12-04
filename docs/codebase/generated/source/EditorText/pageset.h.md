# RanSource/EditorText/pageset.h

Source: [RanSource/EditorText/pageset.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h)

- Encoding: `utf-8-sig`; lines: 63
- Parsed function definitions: 0; syntax errors: 1
- Project membership: [RanSource/EditorText/EditorText.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L14-L15) **preproc_def** `#define _PAGESET_H_`
- [L19–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L19-L59) **class_specifier** `CPageSetupDlg`
- [L21–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L21-L24) **field_declaration** `DECLARE_DYNAMIC(CPageSetupDlg) // Construction public: CPageSetupDlg(CWnd* pParent = NULL);`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L25) **field_declaration** `void Initialize();`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L26) **field_declaration** `void Terminate();`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L30) **enumerator** `IDD = IDD_PAGE_SETUP`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L31) **field_declaration** `CString m_strFooter;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L32) **field_declaration** `CString m_strHeader;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L33) **field_declaration** `int m_iFooterTime;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L34) **field_declaration** `int m_iHeaderTime;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L37) **field_declaration** `CString m_strFooterOld;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L38) **field_declaration** `CString m_strHeaderOld;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L39) **field_declaration** `int m_iFooterTimeOld;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L40) **field_declaration** `int m_iHeaderTimeOld;`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L43-L44) **field_declaration** `void FormatHeader(CString& strHeader, CTime& time, LPCTSTR pszFileName, UINT nPage);`
- [L45–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L45-L46) **field_declaration** `void FormatFooter(CString& strFooter, CTime& time, LPCTSTR pszFileName, UINT nPage);`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L50) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L52–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L52-L53) **field_declaration** `static void FormatFilePage( CString& strFormat, LPCTSTR pszFileName, UINT nPage);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L58) **declaration** `DECLARE_MESSAGE_MAP()`

## Conditional compilation and directives
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L13) `#ifndef _PAGESET_H_`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L14) `#define _PAGESET_H_`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L61) `#endif`

## Global, member initializer and inline expression evidence
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L24) **assignment_expression** `pParent = NULL`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L24) **binary_expression** `CWnd* pParent = NULL`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L24) **call_expression** `CPageSetupDlg(CWnd* pParent = NULL)`

## Call-name cross-reference candidates
- [`CPageSetupDlg`](../../symbols/58.md#sym-581719ad20bd67ee98b8c5942bc2b3857663d027): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L24)

## Lexical fallback (review macro or parser coverage)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L30) `enum { IDD = IDD_PAGE_SETUP };`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L50) `virtual void DoDataExchange(CDataExchange* pDX);`

## Parser issue locations
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h#L23) ERROR
