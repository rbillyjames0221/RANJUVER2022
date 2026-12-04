# RanSource/EditorItem/SheetWithTab.h

Source: [RanSource/EditorItem/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h)

- Encoding: `utf-8-sig`; lines: 70
- Parsed function definitions: 2; syntax errors: 2
- Project membership: [RanSource/EditorItem/EditorItem.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/EditorItem.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L3) `PageTree.h` — relative-exact: [RanSource/EditorItem/PageTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L8) `PageEdit1.h` — relative-exact: [RanSource/EditorItem/PageEdit1.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L9) `PageEdit2.h` — relative-exact: [RanSource/EditorItem/PageEdit2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L2-L3) **preproc_def** `#define __SHEETWITHTAB_H_`
- [L11–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L11-L17) **enum_specifier** `EDITSHEET`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L13) **enumerator** `PAGE_TREE = 0`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L14) **enumerator** `PAGE_EDIT1 = 1`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L15) **enumerator** `PAGE_EDIT2 = 2`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L16) **enumerator** `EDITSHEET = 3`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L19) **enumerator** `CDF_CENTER`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L19) **enumerator** `CDF_NONE`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L19) **enumerator** `CDF_TOPLEFT`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L21) **declaration** `extern CString g_strEditSheet[EDITSHEET];`
- [L23–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L23-L68) **class_specifier** `CsheetWithTab`
- [L25–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L25-L28) **field_declaration** `DECLARE_DYNAMIC(CsheetWithTab) public: CWnd* m_pWndParent;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L31) **field_declaration** `CPageTree m_PageTree;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L32) **field_declaration** `CPageEdit1 m_PageEdit1;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L33) **field_declaration** `CPageEdit2 m_PageEdit2;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L36) **field_declaration** `void ActivePageTree( bool bREFRESH );`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L37) **field_declaration** `void ActivePageEdit1( int nCurPage, SITEM* pItem );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L38) **field_declaration** `void ActivePageEdit2( int nCurPage, SITEM* pItem );`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L42) **declaration** `CsheetWithTab(CWnd* pParentWnd = NULL);`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L43) **declaration** `CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd = NULL );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L44) **declaration** `virtual ~CsheetWithTab();`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L48) **field_declaration** `CRect m_Rect;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L49) **field_declaration** `BOOL m_bNoTabs;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L50) **field_declaration** `int m_iDistanceFromTop;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L51) **field_declaration** `CFont* m_pFont;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L57) **field_declaration** `void ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L60) **field_declaration** `virtual BOOL OnInitDialog();`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L64) **field_declaration** `afx_msg HBRUSH CtlColor(CDC* pDc, UINT uCtlColor);`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L65) **declaration** `DECLARE_MESSAGE_MAP()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L67) **field_declaration** `virtual BOOL PreTranslateMessage(MSG* pMsg);`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L1) `#ifndef __SHEETWITHTAB_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L2) `#define __SHEETWITHTAB_H_`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L70) `#endif`

## Function list
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L55) `void NoTabs()` → [`NoTabs`](../../symbols/a1.md#sym-a11954afe2b647b58a508058485d34d994debc18)
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L56) `void SetDistanceFromTop( int iDistance )` → [`SetDistanceFromTop`](../../symbols/03.md#sym-03c418310634a177ce2cb5b75aef3e8ff18abe08)

### NoTabs — [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L55)

`void NoTabs()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L55) **assignment_expression** `m_bNoTabs = TRUE`

### SetDistanceFromTop — [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L56)

`void SetDistanceFromTop( int iDistance )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L56) **assignment_expression** `m_iDistanceFromTop = iDistance`

## Global, member initializer and inline expression evidence
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L28) **binary_expression** `CWnd* m_pWndParent`

## Lexical fallback (review macro or parser coverage)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L13) `PAGE_TREE = 0,`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L14) `PAGE_EDIT1 = 1,`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L15) `PAGE_EDIT2 = 2,`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L16) `EDITSHEET = 3`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L37) `void ActivePageEdit1( int nCurPage, SITEM* pItem );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L38) `void ActivePageEdit2( int nCurPage, SITEM* pItem );`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L42) `CsheetWithTab(CWnd* pParentWnd = NULL);`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L43) `CsheetWithTab(CRect& rect, LOGFONT logfont, CWnd* pParentWnd = NULL );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L51) `CFont* m_pFont;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L57) `void ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L64) `afx_msg HBRUSH CtlColor(CDC* pDc, UINT uCtlColor);`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L67) `virtual BOOL PreTranslateMessage(MSG* pMsg);`

## Parser issue locations
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L27) ERROR
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h#L64) ERROR
