# RanSource/BugTrap/AnimProgressBar.h

Source: [RanSource/BugTrap/AnimProgressBar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h)

- Encoding: `utf-8-sig`; lines: 95
- Parsed function definitions: 4; syntax errors: 1
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L17–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L17-L63) **class_specifier** `CAnimProgressBar`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L21) **declaration** `CAnimProgressBar(void);`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L23) **field_declaration** `void Attach(HWND hwnd);`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L25) **field_declaration** `void Detach(void);`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L27) **field_declaration** `void Play();`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L29) **field_declaration** `void Stop();`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L31) **field_declaration** `BOOL IsActive() const;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L33) **field_declaration** `DWORD GetTimeout() const;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L35) **field_declaration** `void SetTimeout(DWORD dwTimeout);`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L37) **field_declaration** `DWORD GetNumChunks() const;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L39) **field_declaration** `void SetNumChunks(DWORD dwNumChunks);`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L43) **declaration** `CAnimProgressBar(const CAnimProgressBar& rAnimProgressBar);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L45) **field_declaration** `CAnimProgressBar& operator=(const CAnimProgressBar& rAnimProgressBar);`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L47) **field_declaration** `static LRESULT CALLBACK AnimProgressBarWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam);`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L49) **field_declaration** `void DrawAnimProgressBar(HDC hdc, const RECT* prcPaint) const;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L52) **field_declaration** `HWND m_hwnd;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L54) **field_declaration** `BOOL m_bActive;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L56) **field_declaration** `DWORD m_dwTimeout;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L58) **field_declaration** `DWORD m_dwNumChunks;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L60) **field_declaration** `DWORD m_dwPosition;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L62) **field_declaration** `WNDPROC m_pfnAnimProgressBarWndProc;`

## Function list
- [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L68-L71) `inline BOOL CAnimProgressBar::IsActive() const` → [`IsActive`](../../symbols/48.md#sym-485a730beb56fd261794b087742b5320e8afa679)
- [L76–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L76-L79) `inline DWORD CAnimProgressBar::GetTimeout() const` → [`GetTimeout`](../../symbols/17.md#sym-17d38793c33dbe78e8f6d4ab2098173407cd102f)
- [L84–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L84-L87) `inline DWORD CAnimProgressBar::GetNumChunks() const` → [`GetNumChunks`](../../symbols/e7.md#sym-e7edfc2c6e463243fd2b65ae975f15ac9714e798)
- [L92–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L92-L95) `inline void CAnimProgressBar::SetNumChunks(DWORD dwNumChunks)` → [`SetNumChunks`](../../symbols/64.md#sym-64a08e435eeec7a9c312637a5901e8ca416cf11c)

### CAnimProgressBar::IsActive — [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L68-L71)

`inline BOOL CAnimProgressBar::IsActive() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L70) **return_statement** `return m_bActive;`

### CAnimProgressBar::GetTimeout — [L76–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L76-L79)

`inline DWORD CAnimProgressBar::GetTimeout() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L78) **return_statement** `return m_dwTimeout;`

### CAnimProgressBar::GetNumChunks — [L84–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L84-L87)

`inline DWORD CAnimProgressBar::GetNumChunks() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L86) **return_statement** `return m_dwNumChunks;`

### CAnimProgressBar::SetNumChunks — [L92–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L92-L95)

`inline void CAnimProgressBar::SetNumChunks(DWORD dwNumChunks)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L94) **assignment_expression** `m_dwNumChunks = dwNumChunks`

## Lexical fallback (review macro or parser coverage)
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L49) `void DrawAnimProgressBar(HDC hdc, const RECT* prcPaint) const;`

## Parser issue locations
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h#L47) ERROR
