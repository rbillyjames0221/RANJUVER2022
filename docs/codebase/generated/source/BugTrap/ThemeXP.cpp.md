# RanSource/BugTrap/ThemeXP.cpp

Source: [RanSource/BugTrap/ThemeXP.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp)

- Encoding: `utf-8-sig`; lines: 114
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L31) `ThemeXP.h` — relative-exact: [RanSource/BugTrap/ThemeXP.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.h)

## Types, fields, declarations, enumerators and macros
- [L34–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L34-L35) **preproc_def** `#define new DEBUG_NEW`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L37) **declaration** `UINT CThemeXP::m_uCount = 0;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L38) **declaration** `HMODULE CThemeXP::m_hThemeDll = NULL;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L39) **declaration** `CThemeXP::FUNCTIONPOINTERS CThemeXP::m_fnPtrs;`

## Conditional compilation and directives
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L33) `#ifdef _DEBUG`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L34) `#define new DEBUG_NEW`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L35) `#endif`

## Function list
- [L41–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L41-L46) `CThemeXP::CThemeXP(HTHEME hTheme)` → [`CThemeXP`](../../symbols/2c.md#sym-2c7aab313e69680da248651a7ec4fec9172cf288)
- [L48–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L48-L53) `CThemeXP::CThemeXP(HWND hwnd, LPCWSTR pszClassList)` → [`CThemeXP`](../../symbols/2c.md#sym-2c7aab313e69680da248651a7ec4fec9172cf288)
- [L55–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L55-L61) `CThemeXP::~CThemeXP()` → [`~CThemeXP`](../../symbols/72.md#sym-724b06d4efec641163712c3fe9ef540bfe04fea0)
- [L63–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L63-L75) `BOOL CThemeXP::Attach(HTHEME hTheme)` → [`Attach`](../../symbols/1a.md#sym-1afff0157ce3602cca97d4aee826ff3bb0a1d284)
- [L77–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L77-L82) `HTHEME CThemeXP::Detach()` → [`Detach`](../../symbols/3a.md#sym-3a095fef14a405d511c23851e4cbef7c3d327c1e)
- [L84–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L84-L92) `void CThemeXP::UnloadThemeDll()` → [`UnloadThemeDll`](../../symbols/73.md#sym-73f69f7c3fec08b1979b7f7f5d8fd15218c352d5)
- [L94–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L94-L99) `BOOL CThemeXP::LoadThemeDll()` → [`LoadThemeDll`](../../symbols/4c.md#sym-4c8cddd55b6122893def85b779a851806ca00ead)
- [L101–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L101-L114) `void CThemeXP::GetThemeProcAddress(LPCSTR szProc, FARPROC& pfnProc, FARPROC pfnFailProc)` → [`GetThemeProcAddress`](../../symbols/da.md#sym-dab5afe98136818eed9f015e3556b98cfcff0526)

### CThemeXP::CThemeXP — [L41–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L41-L46)

`CThemeXP::CThemeXP(HTHEME hTheme)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L43) **binary_expression** `m_uCount++ == 0`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L43) **if_statement** `if (m_uCount++ == 0)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L43) **update_expression** `m_uCount++`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L44) **call_expression** `LoadThemeDll()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L45) **assignment_expression** `m_hTheme = m_hThemeDll != NULL ? hTheme : NULL`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L45) **binary_expression** `m_hThemeDll != NULL`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L45) **conditional_expression** `m_hThemeDll != NULL ? hTheme : NULL`

### CThemeXP::CThemeXP — [L48–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L48-L53)

`CThemeXP::CThemeXP(HWND hwnd, LPCWSTR pszClassList)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L50) **binary_expression** `m_uCount++ == 0`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L50) **if_statement** `if (m_uCount++ == 0)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L50) **update_expression** `m_uCount++`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L51) **call_expression** `LoadThemeDll()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L52) **assignment_expression** `m_hTheme = m_hThemeDll != NULL ? OpenThemeData(hwnd, pszClassList) : NULL`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L52) **binary_expression** `m_hThemeDll != NULL`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L52) **call_expression** `OpenThemeData(hwnd, pszClassList)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L52) **conditional_expression** `m_hThemeDll != NULL ? OpenThemeData(hwnd, pszClassList) : NULL`

### CThemeXP::~CThemeXP — [L55–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L55-L61)

`CThemeXP::~CThemeXP()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L57) **binary_expression** `m_hTheme != NULL`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L57) **if_statement** `if (m_hTheme != NULL)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L58) **call_expression** `CloseThemeData(m_hTheme)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L59) **binary_expression** `--m_uCount == 0`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L59) **if_statement** `if (--m_uCount == 0)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L59) **update_expression** `--m_uCount`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L60) **call_expression** `UnloadThemeDll()`

### CThemeXP::Attach — [L63–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L63-L75)

`BOOL CThemeXP::Attach(HTHEME hTheme)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L65) **binary_expression** `hTheme != NULL`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L65) **call_expression** `_ASSERTE(hTheme != NULL)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L66) **binary_expression** `m_hTheme == NULL`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L66) **call_expression** `_ASSERTE(m_hTheme == NULL)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L67) **binary_expression** `hTheme != NULL`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L67) **if_statement** `if (hTheme != NULL && m_hTheme == NULL && m_hThemeDll != NULL)`
- [L67–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L67-L68) **binary_expression** `hTheme != NULL && m_hTheme == NULL`
- [L67–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L67-L69) **binary_expression** `hTheme != NULL && m_hTheme == NULL && m_hThemeDll != NULL`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L68) **binary_expression** `m_hTheme == NULL`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L69) **binary_expression** `m_hThemeDll != NULL`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L71) **assignment_expression** `m_hTheme = hTheme`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L72) **return_statement** `return TRUE;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L74) **return_statement** `return FALSE;`

### CThemeXP::Detach — [L77–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L77-L82)

`HTHEME CThemeXP::Detach()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L79) **init_declarator** `hTheme = m_hTheme`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L80) **assignment_expression** `m_hTheme = NULL`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L81) **return_statement** `return hTheme;`

### CThemeXP::UnloadThemeDll — [L84–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L84-L92)

`void CThemeXP::UnloadThemeDll()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L86) **binary_expression** `m_hThemeDll != NULL`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L86) **if_statement** `if (m_hThemeDll != NULL)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L88) **call_expression** `FreeLibrary(m_hThemeDll)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L89) **call_expression** `ZeroMemory(&m_fnPtrs, sizeof(m_fnPtrs))`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L89) **sizeof_expression** `sizeof(m_fnPtrs)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L90) **assignment_expression** `m_hThemeDll = NULL`

### CThemeXP::LoadThemeDll — [L94–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L94-L99)

`BOOL CThemeXP::LoadThemeDll()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L96) **binary_expression** `m_hThemeDll == NULL`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L96) **if_statement** `if (m_hThemeDll == NULL)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L97) **assignment_expression** `m_hThemeDll = LoadLibrary(_T("<string>"))`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L97) **call_expression** `LoadLibrary(_T("<string>"))`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L97) **call_expression** `_T("<string>")`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L98) **binary_expression** `m_hThemeDll != NULL`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L98) **return_statement** `return (m_hThemeDll != NULL);`

### CThemeXP::GetThemeProcAddress — [L101–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L101-L114)

`void CThemeXP::GetThemeProcAddress(LPCSTR szProc, FARPROC& pfnProc, FARPROC pfnFailProc)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L103) **binary_expression** `pfnProc == NULL`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L103) **if_statement** `if (pfnProc == NULL)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L105) **binary_expression** `m_hThemeDll != NULL`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L105) **if_statement** `if (m_hThemeDll != NULL)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L107) **assignment_expression** `pfnProc = GetProcAddress(m_hThemeDll, szProc)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L107) **call_expression** `GetProcAddress(m_hThemeDll, szProc)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L108) **binary_expression** `pfnProc == NULL`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L108) **if_statement** `if (pfnProc == NULL)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L109) **assignment_expression** `pfnProc = pfnFailProc`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L112) **assignment_expression** `pfnProc = pfnFailProc`

## Global, member initializer and inline expression evidence
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L37) **init_declarator** `CThemeXP::m_uCount = 0`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L38) **init_declarator** `CThemeXP::m_hThemeDll = NULL`

## Call-name cross-reference candidates
- [`CloseThemeData`](../../symbols/18.md#sym-18f5258ff7a35db4599f281e80692085c417f755): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L58)
- [`FreeLibrary`](../../symbols/20.md#sym-20a15e52ce2e5b5c2fa1db7944e7e06d1de4a24f): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L88)
- [`GetProcAddress`](../../symbols/13.md#sym-135f7104e9649101d99d1d6155b0d224f268bb75): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L107)
- [`LoadLibrary`](../../symbols/b1.md#sym-b11e122b16abfacf72fc0633b031995a622550f9): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L97)
- [`LoadThemeDll`](../../symbols/4c.md#sym-4c8cddd55b6122893def85b779a851806ca00ead): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L44), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L51)
- [`OpenThemeData`](../../symbols/d5.md#sym-d5eced5a80945687a06d1d9dd3045363689e376f): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L52)
- [`UnloadThemeDll`](../../symbols/73.md#sym-73f69f7c3fec08b1979b7f7f5d8fd15218c352d5): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L60)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L89)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L65), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L66)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L97)

## Lexical fallback (review macro or parser coverage)
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp#L111) `else`
