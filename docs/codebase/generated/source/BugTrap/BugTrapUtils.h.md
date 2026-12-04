# RanSource/BugTrap/BugTrapUtils.h

Source: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)

- Encoding: `utf-8-sig`; lines: 164
- Parsed function definitions: 6; syntax errors: 1
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L65) **declaration** `void CenterWindow(HWND hwnd, HWND hwndCenter = NULL);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L66) **declaration** `void DisplayWaitBanner(HWND hwnd);`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L67) **declaration** `void ValidateScrollInfo(SCROLLINFO* pSInfo);`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L70) **declaration** `BOOL DeleteFolder(PCTSTR pszFolder);`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L71) **declaration** `BOOL CreateFolder(PCTSTR pszFolder);`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L72) **declaration** `BOOL CreateParentFolder(PCTSTR pszFileName);`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L73) **declaration** `BOOL CreateTempFolder(PTSTR pszTempPath, size_t nTempPathSize);`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L74) **declaration** `size_t GetCanonicalAppName(PTSTR pszAppName, size_t nBufferSize, BOOL bAllowSpaces);`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L75) **declaration** `BOOL GetCompleteLogFileName(PTSTR pszCompleteLogFileName, PCTSTR pszLogFileName, PCTSTR pszDefFileExtension);`
- [L78–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L78-L79) **preproc_function_def** `#define TrimSpaces(str) StrTrim(str, _T("<string>"))`
- [L79–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L79-L80) **preproc_function_def** `#define TrimSpacesA(str) StrTrimA(str, "<string>")`
- [L80–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L80-L81) **preproc_function_def** `#define TrimSpacesW(str) StrTrimW(str, L"<string>")`
- [L82–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L82-L83) **preproc_function_def** `#define IsSpace(ch) ((ch) == "<string>" \|\| (ch) == "<string>" \|\| (ch) == "<string>" \|\| (ch) == "<string>")`
- [L83–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L83-L84) **preproc_function_def** `#define IsAlpha(ch) (((ch) >= "<string>" && (ch) <= "<string>") \|\| ((ch) >= "<string>" && (ch) <= "<string>"))`
- [L84–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L84-L85) **preproc_function_def** `#define IsNumber(ch) ((ch) >= "<string>" && (ch) <= "<string>")`
- [L85–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L85-L86) **preproc_function_def** `#define IsAlphaNum(ch) (IsAlpha(ch) \|\| IsNumber(ch))`
- [L86–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L86-L87) **preproc_function_def** `#define IsQuotation(ch) ((ch) == "<string>" \|\| (ch) == "<string>")`
- [L91–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L91-L112) **struct_specifier** `LISTVIEW_SORT_PARAMS`
- [L94–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L94-L102) **enum_specifier** `ITEM_COMPARE_TYPE`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L97) **enumerator** `ICT_STRING`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L99) **enumerator** `ICT_INTEGER`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L101) **enumerator** `ICT_HEXADECIMAL`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L105) **field_declaration** `HWND hwndList;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L107) **field_declaration** `int iColumnNumber;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L109) **field_declaration** `ITEM_COMPARE_TYPE eCompareType;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L111) **field_declaration** `BOOL bAscending;`
- [L115–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L115-L140) **class_specifier** `CListViewOrder`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L119) **declaration** `CListViewOrder(void);`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L121) **field_declaration** `void InitList(HWND hwndList);`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L123) **field_declaration** `int GetActiveColumn(void) const;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L125) **field_declaration** `BOOL GetSortOrder(void) const;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L127) **field_declaration** `void ClearSortParams(HWND hwndList);`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L129) **field_declaration** `void SetSortParams(HWND hwndList, int iColumnNumber, BOOL bAscending);`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L131) **field_declaration** `void ToggleSortParams(HWND hwndList, int iColumnNumber);`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L135) **field_declaration** `void SetSortImage(HWND hwndList, int iImage);`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L137) **field_declaration** `int m_iColumnNumber;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L139) **field_declaration** `BOOL m_bAscending;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L164) **declaration** `int CALLBACK ListViewCompareFunc(LPARAM lParam1, LPARAM lParam2, LPARAM lParamSort);`

## Conditional compilation and directives
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L78) `#define TrimSpaces(str) StrTrim(str, _T("<string>"))`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L79) `#define TrimSpacesA(str) StrTrimA(str, "<string>")`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L80) `#define TrimSpacesW(str) StrTrimW(str, L"<string>")`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L82) `#define IsSpace(ch) ((ch) == "<string>" \|\| (ch) == "<string>" \|\| (ch) == "<string>" \|\| (ch) == "<string>")`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L83) `#define IsAlpha(ch) (((ch) >= "<string>" && (ch) <= "<string>") \|\| ((ch) >= "<string>" && (ch) <= "<string>"))`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L84) `#define IsNumber(ch) ((ch) >= "<string>" && (ch) <= "<string>")`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L85) `#define IsAlphaNum(ch) (IsAlpha(ch) \|\| IsNumber(ch))`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L86) `#define IsQuotation(ch) ((ch) == "<string>" \|\| (ch) == "<string>")`

## Function list
- [L26–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L26-L34) `inline int Comparator(const TYPE& val1, const TYPE& val2)` → [`Comparator`](../../symbols/bd.md#sym-bd5dc2ff43c21afc00e56a2f75cce397b8506026)
- [L41–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L41-L47) `inline WORD SWAP16(WORD value)` → [`SWAP16`](../../symbols/78.md#sym-7899951ecd70068761c0b5c1004347b41114fef2)
- [L54–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L54-L62) `inline DWORD SWAP32(DWORD value)` → [`SWAP32`](../../symbols/0b.md#sym-0bcf9c6f7f9980451f63856a2068888061e09da2)
- [L142–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L142-L146) `inline CListViewOrder::CListViewOrder(void)` → [`CListViewOrder`](../../symbols/26.md#sym-2692388a34a6aaed34758ed0605a5a8196f52770)
- [L151–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L151-L154) `inline int CListViewOrder::GetActiveColumn(void) const` → [`GetActiveColumn`](../../symbols/dd.md#sym-dde42d3962e5d09de7a0bf5931e8497fc92cd2aa)
- [L159–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L159-L162) `inline BOOL CListViewOrder::GetSortOrder(void) const` → [`GetSortOrder`](../../symbols/68.md#sym-684e9c3e0e4052cef173628603cd7e2f011785dc)

### Comparator — [L26–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L26-L34)

`inline int Comparator(const TYPE& val1, const TYPE& val2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L28) **binary_expression** `val1 < val2`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L28) **if_statement** `if (val1 < val2)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L29) **return_statement** `return -1;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L30) **binary_expression** `val2 < val1`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L30) **if_statement** `if (val2 < val1)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L31) **return_statement** `return +1;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L33) **return_statement** `return 0;`

### SWAP16 — [L41–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L41-L47)

`inline WORD SWAP16(WORD value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L43-L46) **return_statement** `return ( (((WORD)(value) & 0xFF00) >> 8) \| (((WORD)(value) & 0x00FF) << 8) );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L44) **binary_expression** `((WORD)(value) & 0xFF00) >> 8`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L44) **binary_expression** `(WORD)(value) & 0xFF00`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L44) **call_expression** `(WORD)(value)`
- [L44–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L44-L45) **binary_expression** `(((WORD)(value) & 0xFF00) >> 8) \| (((WORD)(value) & 0x00FF) << 8)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L45) **binary_expression** `((WORD)(value) & 0x00FF) << 8`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L45) **binary_expression** `(WORD)(value) & 0x00FF`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L45) **call_expression** `(WORD)(value)`

### SWAP32 — [L54–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L54-L62)

`inline DWORD SWAP32(DWORD value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L56-L61) **return_statement** `return ( (((DWORD)(value) & 0xFF000000) >> 24) \| (((DWORD)(value) & 0x00FF0000) >> 8) \| (((DWORD)(value) & 0x000000FF) << 24) \| (((DWORD)(value) & 0x0000FF00) << 8) );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L57) **binary_expression** `((DWORD)(value) & 0xFF000000) >> 24`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L57) **binary_expression** `(DWORD)(value) & 0xFF000000`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L57) **call_expression** `(DWORD)(value)`
- [L57–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L57-L58) **binary_expression** `(((DWORD)(value) & 0xFF000000) >> 24) \| (((DWORD)(value) & 0x00FF0000) >> 8)`
- [L57–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L57-L59) **binary_expression** `(((DWORD)(value) & 0xFF000000) >> 24) \| (((DWORD)(value) & 0x00FF0000) >> 8) \| (((DWORD)(value) & 0x000000FF) << 24)`
- [L57–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L57-L60) **binary_expression** `(((DWORD)(value) & 0xFF000000) >> 24) \| (((DWORD)(value) & 0x00FF0000) >> 8) \| (((DWORD)(value) & 0x000000FF) << 24) \| (((DWORD)(value) & 0x0000FF00) << 8)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L58) **binary_expression** `((DWORD)(value) & 0x00FF0000) >> 8`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L58) **binary_expression** `(DWORD)(value) & 0x00FF0000`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L58) **call_expression** `(DWORD)(value)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L59) **binary_expression** `((DWORD)(value) & 0x000000FF) << 24`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L59) **binary_expression** `(DWORD)(value) & 0x000000FF`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L59) **call_expression** `(DWORD)(value)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L60) **binary_expression** `((DWORD)(value) & 0x0000FF00) << 8`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L60) **binary_expression** `(DWORD)(value) & 0x0000FF00`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L60) **call_expression** `(DWORD)(value)`

### CListViewOrder::CListViewOrder — [L142–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L142-L146)

`inline CListViewOrder::CListViewOrder(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L144) **assignment_expression** `m_iColumnNumber = -1`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L145) **assignment_expression** `m_bAscending = TRUE`

### CListViewOrder::GetActiveColumn — [L151–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L151-L154)

`inline int CListViewOrder::GetActiveColumn(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L153) **return_statement** `return m_iColumnNumber;`

### CListViewOrder::GetSortOrder — [L159–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L159-L162)

`inline BOOL CListViewOrder::GetSortOrder(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L161) **return_statement** `return m_bAscending;`

## Call-name cross-reference candidates
- [`DWORD`](../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L57), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L58), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L59), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L60)
- [`WORD`](../../symbols/98.md#sym-986b96d045e3b44c351b49c804df41703506da7c): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L45)

## Lexical fallback (review macro or parser coverage)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L32) `else`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L65) `void CenterWindow(HWND hwnd, HWND hwndCenter = NULL);`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L67) `void ValidateScrollInfo(SCROLLINFO* pSInfo);`

## Parser issue locations
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h#L164) ERROR
