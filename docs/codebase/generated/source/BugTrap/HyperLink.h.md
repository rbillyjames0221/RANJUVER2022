# RanSource/BugTrap/HyperLink.h

Source: [RanSource/BugTrap/HyperLink.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h)

- Encoding: `utf-8-sig`; lines: 75
- Parsed function definitions: 1; syntax errors: 1
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L18–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L18-L67) **class_specifier** `CHyperLink`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L22) **declaration** `CHyperLink(void);`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L24) **field_declaration** `PCTSTR GetLinkURL(void) const;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L26) **field_declaration** `void SetLinkURL(PCTSTR pszLinkURL);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L28) **field_declaration** `void Attach(HWND hwnd);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L30) **field_declaration** `void Detach(void);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L34) **declaration** `CHyperLink(const CHyperLink& rHyperLink);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L36) **field_declaration** `CHyperLink& operator=(const CHyperLink& rHyperLink);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L38) **field_declaration** `static LRESULT CALLBACK HyperLinkWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L40) **field_declaration** `void GetHyperLinkSize(SIZE& size) const;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L42) **field_declaration** `void GetHyperLinkRect(RECT& rect) const;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L44) **field_declaration** `BOOL HitTest(const POINT& point) const;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L46) **field_declaration** `BOOL HitTest(int x, int y) const;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L48) **field_declaration** `void DrawHyperLink(HDC hdc) const;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L50) **field_declaration** `void DoAction(void) const;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L53) **field_declaration** `static const COLORREF m_rgbBlueColor;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L55) **field_declaration** `static const COLORREF m_rgbRedColor;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L58) **field_declaration** `HWND m_hwnd;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L60) **field_declaration** `WNDPROC m_pfnOldHyperLinkWndProc;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L62) **field_declaration** `TCHAR m_szLinkURL[MAX_PATH];`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L64) **field_declaration** `COLORREF m_rgbCurrentColor;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L66) **field_declaration** `int m_nPrevDefButtonID;`

## Function list
- [L72–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L72-L75) `inline PCTSTR CHyperLink::GetLinkURL(void) const` → [`GetLinkURL`](../../symbols/24.md#sym-24e4879895452b6932ffc1e814b05e6f83f19988)

### CHyperLink::GetLinkURL — [L72–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L72-L75)

`inline PCTSTR CHyperLink::GetLinkURL(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L74) **return_statement** `return m_szLinkURL;`

## Parser issue locations
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h#L38) ERROR
