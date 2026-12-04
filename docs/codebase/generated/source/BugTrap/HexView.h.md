# RanSource/BugTrap/HexView.h

Source: [RanSource/BugTrap/HexView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h)

- Encoding: `cp1252`; lines: 102
- Parsed function definitions: 3; syntax errors: 1
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L18–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L18-L84) **class_specifier** `CHexView`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L22) **declaration** `CHexView(void);`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L24) **declaration** `~CHexView(void);`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L26) **field_declaration** `void Attach(HWND hwnd);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L28) **field_declaration** `void Detach(void);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L30) **field_declaration** `void SetFile(HANDLE hFile);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L32) **field_declaration** `void ResetFile(void);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L34) **field_declaration** `HANDLE GetFileHandle(void) const;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L39) **enumerator** `LINE_WIDTH = 16`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L41) **enumerator** `NUMBER_OF_CACHED_LINES = 2000`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L43) **enumerator** `CACHE_SIZE = LINE_WIDTH * NUMBER_OF_CACHED_LINES`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L48) **declaration** `CHexView(const CHexView& rHexView);`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L50) **field_declaration** `CHexView& operator=(const CHexView& rHexView);`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L52) **field_declaration** `static LRESULT CALLBACK HexViewWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam);`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L54) **field_declaration** `void DrawHexView(HDC hdc, const RECT* prcPaint);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L56) **field_declaration** `void ResizeHexView(BOOL bIgnoreScrollPos);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L58) **field_declaration** `void ScrollHexView(int nScrollBarType, int nScrollCode);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L60) **field_declaration** `void InitVars(void);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L62) **field_declaration** `void LoadCache(void);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L64) **field_declaration** `void CacheLine(DWORD dwÑachedLineNum);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L66) **field_declaration** `void GetTextMetrics(PTEXTMETRIC pTextMetric);`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L69) **field_declaration** `PBYTE m_pbCache;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L71) **field_declaration** `DWORD m_dwFileSize;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L73) **field_declaration** `HANDLE m_hFile;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L75) **field_declaration** `HWND m_hwnd;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L77) **field_declaration** `WNDPROC m_pfnOldHexViewWndProc;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L79) **field_declaration** `DWORD m_dwFirstCachedLine;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L81) **field_declaration** `LONG m_lOldStyle;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L83) **field_declaration** `int m_nWheelLines;`

## Function list
- [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L86-L89) `inline CHexView::CHexView(void) : m_pbCache(NULL)` → [`CHexView`](../../symbols/0c.md#sym-0c7ff9be56d624143a4ee902cd7e320fc57d9285)
- [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L91-L94) `inline CHexView::~CHexView(void)` → [`~CHexView`](../../symbols/e3.md#sym-e32179fe89826eb4eca84dc89d131b717aade9c6)
- [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L99-L102) `inline HANDLE CHexView::GetFileHandle(void) const` → [`GetFileHandle`](../../symbols/c4.md#sym-c4479f54cb041ac66efd65f26281956dd19897f0)

### CHexView::CHexView — [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L86-L89)

`inline CHexView::CHexView(void) : m_pbCache(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L88) **call_expression** `InitVars()`

### CHexView::~CHexView — [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L91-L94)

`inline CHexView::~CHexView(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L93) **call_expression** `ResetFile()`

### CHexView::GetFileHandle — [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L99-L102)

`inline HANDLE CHexView::GetFileHandle(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L101) **return_statement** `return m_hFile;`

## Global, member initializer and inline expression evidence
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L43) **binary_expression** `LINE_WIDTH * NUMBER_OF_CACHED_LINES`

## Call-name cross-reference candidates
- [`InitVars`](../../symbols/e8.md#sym-e85898c23538114de12aeb023964b1c62e9a900e): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L88)
- [`ResetFile`](../../symbols/ea.md#sym-ea9b5d8cb0b7182acb671110ae209372b1605e8c): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L93)

## Lexical fallback (review macro or parser coverage)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L39) `LINE_WIDTH = 16,`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L41) `NUMBER_OF_CACHED_LINES = 2000,`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L54) `void DrawHexView(HDC hdc, const RECT* prcPaint);`

## Parser issue locations
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h#L52) ERROR
