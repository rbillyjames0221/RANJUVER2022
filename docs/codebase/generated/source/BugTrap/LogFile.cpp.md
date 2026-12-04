# RanSource/BugTrap/LogFile.cpp

Source: [RanSource/BugTrap/LogFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp)

- Encoding: `utf-8-sig`; lines: 252
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L16) `LogFile.h` — relative-exact: [RanSource/BugTrap/LogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h)

## Types, fields, declarations, enumerators and macros
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L19-L20) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L18) `#ifdef _DEBUG`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L19) `#define new DEBUG_NEW`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L20) `#endif`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L83) `#ifndef _UNICODE`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L110) `#else`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L113) `#endif`

## Function list
- [L25–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L25-L32) `CLogFile::CLogFile(void) : m_StrStream(1024)` → [`CLogFile`](../../symbols/e7.md#sym-e7469dfa6bf7492fe4d73b4caa4b2e64a01d0d66)
- [L37–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L37-L42) `PCTSTR CLogFile::GetLogFileName(void)` → [`GetLogFileName`](../../symbols/8f.md#sym-8f7acdfcd302c6b557af711407d7c093df179cd9)
- [L48–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L48-L59) `PCTSTR CLogFile::GetLogLevelPrefix(BUGTRAP_LOGLEVEL eLogLevel)` → [`GetLogLevelPrefix`](../../symbols/8b.md#sym-8b5a72e2f00f6ace3257faef4140b3a596d75652)
- [L64–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L64-L74) `HANDLE CLogFile::GetConsoleHandle(void) const` → [`GetConsoleHandle`](../../symbols/3a.md#sym-3a37929fe8a3227990b3993d7250e358101b6ae6)
- [L79–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L79-L114) `void CLogFile::WriteTextToConsole(HANDLE hConsole)` → [`WriteTextToConsole`](../../symbols/14.md#sym-142508f580f3fc2f149e4f67361fa1ee5f96831c)
- [L121–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L121-L126) `void CLogFile::GetTimeStatistics(const SYSTEMTIME* pSystemTime, PTSTR pszTimeStatistics, DWORD dwTimeStatisticsSize)` → [`GetTimeStatistics`](../../symbols/ea.md#sym-ea3309e19545872f9ea982c8697da1183b08906b)
- [L133–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L133-L150) `void CLogFile::FillEntryText(BUGTRAP_LOGLEVEL eLogLevel, const SYSTEMTIME* pSystemTime, PCTSTR pszEntry)` → [`FillEntryText`](../../symbols/87.md#sym-87de6278b2f616b1fd063ad8a4c3dd9d3433dbf8)
- [L157–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L157-L176) `BOOL CLogFile::FormatBufferV(PCTSTR pszFormat, va_list argList)` → [`FormatBufferV`](../../symbols/17.md#sym-17008a524c4275b97d843fcde6b8d1a9f99c99de)
- [L183–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L183-L190) `BOOL CLogFile::FormatBufferF(PCTSTR pszFormat, ...)` → [`FormatBufferF`](../../symbols/bc.md#sym-bcf21c0b1464d24e74e64c648befe560773fb9c1)
- [L199–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L199-L206) `BOOL CLogFile::WriteLogEntryF(BUGTRAP_LOGLEVEL eLogLevel, ENTRY_MODE eEntryMode, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszFormat, ...)` → [`WriteLogEntryF`](../../symbols/dc.md#sym-dcbf4b4a135ab4f9d5a09e542db0a9f0d675860f)
- [L216–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L216-L225) `BOOL CLogFile::WriteLogEntryV(BUGTRAP_LOGLEVEL eLogLevel, ENTRY_MODE eEntryMode, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszFormat, va_list argList)` → [`WriteLogEntryV`](../../symbols/5f.md#sym-5f1d0d9926d1f87ee9e711ab0fefd87e1366c8f1)
- [L234–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L234-L252) `BOOL CLogFile::WriteLogEntryToConsole(BUGTRAP_LOGLEVEL eLogLevel, const SYSTEMTIME* pSystemTime, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszEntry)` → [`WriteLogEntryToConsole`](../../symbols/88.md#sym-884e2f6d5581acff9c509d61177671ff76846ae8)

### CLogFile::CLogFile — [L25–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L25-L32)

`CLogFile::CLogFile(void) : m_StrStream(1024)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L27) **assignment_expression** `*m_szLogFileName = _T("<string>")`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L27) **call_expression** `_T("<string>")`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L28) **assignment_expression** `m_dwLogEchoMode = BTLE_NONE`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L29) **assignment_expression** `m_dwLogFlags = BTLF_NONE`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L30) **assignment_expression** `m_eLogLevel = BTLL_ALL`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L31) **call_expression** `InitializeCriticalSection(&m_csLogFile)`

### CLogFile::GetLogFileName — [L37–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L37-L42)

`PCTSTR CLogFile::GetLogFileName(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L39) **binary_expression** `*m_szLogFileName == _T("<string>")`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L39) **call_expression** `_T("<string>")`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L39) **if_statement** `if (*m_szLogFileName == _T("<string>"))`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L40) **call_expression** `CompleteLogFileName(NULL)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L41) **return_statement** `return m_szLogFileName;`

### CLogFile::GetLogLevelPrefix — [L48–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L48-L59)

`PCTSTR CLogFile::GetLogLevelPrefix(BUGTRAP_LOGLEVEL eLogLevel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L50) **switch_statement** `switch (eLogLevel)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L52) **call_expression** `_T("<string>")`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L52) **case_statement** `case BTLL_ERROR`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L52) **return_statement** `return _T("<string>");`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L53) **call_expression** `_T("<string>")`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L53) **case_statement** `case BTLL_WARNING`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L53) **return_statement** `return _T("<string>");`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L54) **call_expression** `_T("<string>")`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L54) **case_statement** `case BTLL_IMPORTANT`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L54) **return_statement** `return _T("<string>");`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L55) **call_expression** `_T("<string>")`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L55) **case_statement** `case BTLL_INFO`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L55) **return_statement** `return _T("<string>");`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L56) **call_expression** `_T("<string>")`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L56) **case_statement** `case BTLL_VERBOSE`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L56) **return_statement** `return _T("<string>");`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L57) **case_statement** `default`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L57) **return_statement** `return NULL;`

### CLogFile::GetConsoleHandle — [L64–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L64-L74)

`HANDLE CLogFile::GetConsoleHandle(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L67) **binary_expression** `m_dwLogEchoMode & BTLE_STDOUT`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L67) **if_statement** `if (m_dwLogEchoMode & BTLE_STDOUT)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L68) **assignment_expression** `hConsole = GetStdHandle(STD_OUTPUT_HANDLE)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L68) **call_expression** `GetStdHandle(STD_OUTPUT_HANDLE)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L69) **binary_expression** `m_dwLogEchoMode & BTLE_STDERR`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L69) **if_statement** `if (m_dwLogEchoMode & BTLE_STDERR)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L70) **assignment_expression** `hConsole = GetStdHandle(STD_ERROR_HANDLE)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L70) **call_expression** `GetStdHandle(STD_ERROR_HANDLE)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L72) **assignment_expression** `hConsole = NULL`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L73) **return_statement** `return hConsole;`

### CLogFile::WriteTextToConsole — [L79–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L79-L114)

`void CLogFile::WriteTextToConsole(HANDLE hConsole)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L82) **init_declarator** `pszText = m_StrStream`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L84) **call_expression** `GetConsoleOutputCP()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L84) **init_declarator** `uConsoleCP = GetConsoleOutputCP()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L85) **binary_expression** `uConsoleCP != CP_ACP`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L85) **if_statement** `if (uConsoleCP != CP_ACP)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L87) **call_expression** `MultiByteToWideChar(CP_ACP, 0, pszText, -1, NULL, 0)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L87) **init_declarator** `dwTextSizeW = MultiByteToWideChar(CP_ACP, 0, pszText, -1, NULL, 0)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L88) **binary_expression** `m_ConsoleBufferW.GetSize() < dwTextSizeW`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L88) **call_expression** `m_ConsoleBufferW.GetSize()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L88) **if_statement** `if (m_ConsoleBufferW.GetSize() < dwTextSizeW)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L90) **assignment_expression** `dwTextSizeW *= 2`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L91) **call_expression** `m_ConsoleBufferW.SetSize(dwTextSizeW)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L91) **if_statement** `if (! m_ConsoleBufferW.SetSize(dwTextSizeW))`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L91) **unary_expression** `! m_ConsoleBufferW.SetSize(dwTextSizeW)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L92) **return_statement** `return;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L94) **call_expression** `MultiByteToWideChar(CP_ACP, 0, pszText, -1, m_ConsoleBufferW.GetData(), dwTextSizeW)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L94) **call_expression** `m_ConsoleBufferW.GetData()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L95) **call_expression** `WideCharToMultiByte(uConsoleCP, 0, m_ConsoleBufferW.GetData(), -1, NULL, 0, NULL, NULL)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L95) **call_expression** `m_ConsoleBufferW.GetData()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L95) **init_declarator** `dwTextSizeA = WideCharToMultiByte(uConsoleCP, 0, m_ConsoleBufferW.GetData(), -1, NULL, 0, NULL, NULL)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L96) **binary_expression** `m_ConsoleBufferA.GetSize() < dwTextSizeA`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L96) **call_expression** `m_ConsoleBufferA.GetSize()`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L96) **if_statement** `if (m_ConsoleBufferA.GetSize() < dwTextSizeA)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L98) **assignment_expression** `dwTextSizeA *= 2`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L99) **call_expression** `m_ConsoleBufferA.SetSize(dwTextSizeA)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L99) **if_statement** `if (! m_ConsoleBufferA.SetSize(dwTextSizeA))`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L99) **unary_expression** `! m_ConsoleBufferA.SetSize(dwTextSizeA)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L100) **return_statement** `return;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L102) **assignment_expression** `dwTextLength = WideCharToMultiByte(uConsoleCP, 0, m_ConsoleBufferW.GetData(), -1, m_ConsoleBufferA.GetData(), dwTextSizeA, NULL, NULL)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L102) **call_expression** `WideCharToMultiByte(uConsoleCP, 0, m_ConsoleBufferW.GetData(), -1, m_ConsoleBufferA.GetData(), dwTextSizeA, NULL, NULL)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L102) **call_expression** `m_ConsoleBufferA.GetData()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L102) **call_expression** `m_ConsoleBufferW.GetData()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L103) **binary_expression** `dwTextLength - 1`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L103) **call_expression** `WriteConsoleA(hConsole, m_ConsoleBufferA.GetData(), dwTextLength - 1, &dwWritten, NULL)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L103) **call_expression** `m_ConsoleBufferA.GetData()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L107) **assignment_expression** `dwTextLength = (DWORD)m_StrStream.GetLength()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L107) **call_expression** `m_StrStream.GetLength()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L107) **cast_expression** `(DWORD)m_StrStream.GetLength()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L108) **call_expression** `WriteConsoleA(hConsole, pszText, dwTextLength, &dwWritten, NULL)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L111) **assignment_expression** `dwTextLength = (DWORD)m_StrStream.GetLength()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L111) **call_expression** `m_StrStream.GetLength()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L111) **cast_expression** `(DWORD)m_StrStream.GetLength()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L112) **call_expression** `WriteConsole(hConsole, pszText, dwTextLength, &dwWritten, NULL)`

### CLogFile::GetTimeStatistics — [L121–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L121-L126)

`void CLogFile::GetTimeStatistics(const SYSTEMTIME* pSystemTime, PTSTR pszTimeStatistics, DWORD dwTimeStatisticsSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L123-L125) **call_expression** `_stprintf_s(pszTimeStatistics, dwTimeStatisticsSize, _T("<string>"), pSystemTime->wYear, pSystemTime->wMonth, pSystemTime->wDay, pSystemTime->wHour, pSystemTime->wMinute, pSystemTime->wSecond)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L124) **call_expression** `_T("<string>")`

### CLogFile::FillEntryText — [L133–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L133-L150)

`void CLogFile::FillEntryText(BUGTRAP_LOGLEVEL eLogLevel, const SYSTEMTIME* pSystemTime, PCTSTR pszEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L135) **binary_expression** `pszEntry != NULL`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L135) **call_expression** `_ASSERTE(pszEntry != NULL)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L136) **call_expression** `m_StrStream.Reset()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L137) **binary_expression** `m_dwLogFlags & BTLF_SHOWTIMESTAMP`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L137) **if_statement** `if (m_dwLogFlags & BTLF_SHOWTIMESTAMP)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L140) **call_expression** `GetTimeStatistics(pSystemTime, szTimeStatistics, countof(szTimeStatistics))`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L140) **call_expression** `countof(szTimeStatistics)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L141) **binary_expression** `m_StrStream << _T("<string>")`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L141) **binary_expression** `m_StrStream << _T("<string>") << szTimeStatistics`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L141) **binary_expression** `m_StrStream << _T("<string>") << szTimeStatistics << _T("<string>")`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L141) **call_expression** `_T("<string>")`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L143) **binary_expression** `m_dwLogFlags & BTLF_SHOWLOGLEVEL`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L143) **if_statement** `if (m_dwLogFlags & BTLF_SHOWLOGLEVEL)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L145) **call_expression** `GetLogLevelPrefix(eLogLevel)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L145) **init_declarator** `pszLogLevelPrefix = GetLogLevelPrefix(eLogLevel)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L146) **if_statement** `if (pszLogLevelPrefix)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L147) **binary_expression** `m_StrStream << pszLogLevelPrefix`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L147) **binary_expression** `m_StrStream << pszLogLevelPrefix << _T("<string>")`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L147) **call_expression** `_T("<string>")`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L149) **binary_expression** `m_StrStream << pszEntry`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L149) **binary_expression** `m_StrStream << pszEntry << _T("<string>")`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L149) **call_expression** `_T("<string>")`

### CLogFile::FormatBufferV — [L157–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L157-L176)

`BOOL CLogFile::FormatBufferV(PCTSTR pszFormat, va_list argList)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L159) **call_expression** `m_FormatBuffer.GetSize()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L159) **init_declarator** `dwFormatBufferSize = m_FormatBuffer.GetSize()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L160) **binary_expression** `dwFormatBufferSize == 0`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L160) **if_statement** `if (dwFormatBufferSize == 0)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L162) **assignment_expression** `dwFormatBufferSize = 256`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L163) **call_expression** `m_FormatBuffer.SetSize(dwFormatBufferSize)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L163) **if_statement** `if (! m_FormatBuffer.SetSize(dwFormatBufferSize))`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L163) **unary_expression** `! m_FormatBuffer.SetSize(dwFormatBufferSize)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L164) **return_statement** `return FALSE;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L166) **for_statement** `for (;;)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L168) **call_expression** `_vsntprintf_s(m_FormatBuffer.GetData(), dwFormatBufferSize, _TRUNCATE, pszFormat, argList)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L168) **call_expression** `m_FormatBuffer.GetData()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L168) **init_declarator** `iResult = _vsntprintf_s(m_FormatBuffer.GetData(), dwFormatBufferSize, _TRUNCATE, pszFormat, argList)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L169) **binary_expression** `iResult >= 0`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L169) **if_statement** `if (iResult >= 0)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L170) **return_statement** `return TRUE;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L171) **assignment_expression** `dwFormatBufferSize *= 2`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L172) **call_expression** `m_FormatBuffer.SetSize(dwFormatBufferSize)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L172) **if_statement** `if (! m_FormatBuffer.SetSize(dwFormatBufferSize))`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L172) **unary_expression** `! m_FormatBuffer.SetSize(dwFormatBufferSize)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L173) **return_statement** `return FALSE;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L174) **binary_expression** `m_FormatBuffer.GetSize() >= dwFormatBufferSize`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L174) **call_expression** `_ASSERTE(m_FormatBuffer.GetSize() >= dwFormatBufferSize)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L174) **call_expression** `m_FormatBuffer.GetSize()`

### CLogFile::FormatBufferF — [L183–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L183-L190)

`BOOL CLogFile::FormatBufferF(PCTSTR pszFormat, ...)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L186) **call_expression** `va_start(argList, pszFormat)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L187) **call_expression** `FormatBufferV(pszFormat, argList)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L187) **init_declarator** `bResult = FormatBufferV(pszFormat, argList)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L188) **call_expression** `va_end(argList)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L189) **return_statement** `return bResult;`

### CLogFile::WriteLogEntryF — [L199–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L199-L206)

`BOOL CLogFile::WriteLogEntryF(BUGTRAP_LOGLEVEL eLogLevel, ENTRY_MODE eEntryMode, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszFormat, ...)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L202) **call_expression** `va_start(argList, pszFormat)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L203) **call_expression** `WriteLogEntryV(eLogLevel, eEntryMode, rcsConsoleAccess, pszFormat, argList)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L203) **init_declarator** `bResult = WriteLogEntryV(eLogLevel, eEntryMode, rcsConsoleAccess, pszFormat, argList)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L204) **call_expression** `va_end(argList)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L205) **return_statement** `return bResult;`

### CLogFile::WriteLogEntryV — [L216–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L216-L225)

`BOOL CLogFile::WriteLogEntryV(BUGTRAP_LOGLEVEL eLogLevel, ENTRY_MODE eEntryMode, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszFormat, va_list argList)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L218) **call_expression** `GetLogLevel()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L218) **init_declarator** `eLogFileLevel = GetLogLevel()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L219) **binary_expression** `eLogLevel > eLogFileLevel`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L219) **if_statement** `if (eLogLevel > eLogFileLevel)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L220) **return_statement** `return TRUE;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L221) **call_expression** `FormatBufferV(pszFormat, argList)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L221) **init_declarator** `bResult = FormatBufferV(pszFormat, argList)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L222) **if_statement** `if (bResult)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L223) **assignment_expression** `bResult = WriteLogEntry(eLogLevel, eEntryMode, rcsConsoleAccess, m_FormatBuffer.GetData())`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L223) **call_expression** `WriteLogEntry(eLogLevel, eEntryMode, rcsConsoleAccess, m_FormatBuffer.GetData())`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L223) **call_expression** `m_FormatBuffer.GetData()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L224) **return_statement** `return bResult;`

### CLogFile::WriteLogEntryToConsole — [L234–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L234-L252)

`BOOL CLogFile::WriteLogEntryToConsole(BUGTRAP_LOGLEVEL eLogLevel, const SYSTEMTIME* pSystemTime, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L236) **call_expression** `GetLogEchoMode()`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L236) **init_declarator** `dwLogEchoMode = GetLogEchoMode()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L237) **call_expression** `GetConsoleHandle()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L237) **init_declarator** `hConsole = GetConsoleHandle()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L238) **binary_expression** `(dwLogEchoMode & BTLE_DBGOUT) != 0`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L238) **binary_expression** `dwLogEchoMode & BTLE_DBGOUT`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L238) **init_declarator** `bLogEcho = (dwLogEchoMode & BTLE_DBGOUT) != 0`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L239) **binary_expression** `hConsole \|\| bLogEcho`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L239) **if_statement** `if (hConsole \|\| bLogEcho)`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L241) **call_expression** `FillEntryText(eLogLevel, pSystemTime, pszEntry)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L242) **call_expression** `EnterCriticalSection(&rcsConsoleAccess)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L243) **if_statement** `if (hConsole)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L244) **call_expression** `WriteTextToConsole(hConsole)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L245) **if_statement** `if (bLogEcho)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L246) **call_expression** `WriteTextToDebugConsole()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L247) **call_expression** `LeaveCriticalSection(&rcsConsoleAccess)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L248) **return_statement** `return TRUE;`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L251) **return_statement** `return FALSE;`

## Call-name cross-reference candidates
- [`CompleteLogFileName`](../../symbols/08.md#sym-08cb03a4e3004357aa8fab10886f27d7d7f6f3e7): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L40)
- [`EnterCriticalSection`](../../symbols/ee.md#sym-ee988a94ce06a903a7e15fdcee158be2b72bdbd0): [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L242)
- [`FillEntryText`](../../symbols/87.md#sym-87de6278b2f616b1fd063ad8a4c3dd9d3433dbf8): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L241)
- [`FormatBufferV`](../../symbols/17.md#sym-17008a524c4275b97d843fcde6b8d1a9f99c99de): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L187), [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L221)
- [`GetConsoleHandle`](../../symbols/3a.md#sym-3a37929fe8a3227990b3993d7250e358101b6ae6): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L237)
- [`GetConsoleOutputCP`](../../symbols/bb.md#sym-bb606bc462202f7454c283ad8911ebe682401534): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L84)
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L94), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L95), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L102), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L103), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L168), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L223)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L107), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L111)
- [`GetLogEchoMode`](../../symbols/12.md#sym-12d74466622e82f1916d2e017860906f177c8942): [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L236)
- [`GetLogLevel`](../../symbols/c6.md#sym-c686c72c88e93fdf3bd56024576c363dcc6e8664): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L218)
- [`GetLogLevelPrefix`](../../symbols/8b.md#sym-8b5a72e2f00f6ace3257faef4140b3a596d75652): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L145)
- [`GetSize`](../../symbols/b2.md#sym-b222f6a1ed8d087a58cf656004068d4cf658e293): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L88), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L96), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L159), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L174)
- [`GetStdHandle`](../../symbols/16.md#sym-16c19f3e5a708f6af61ae547e225832f2156e357): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L68), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L70)
- [`GetTimeStatistics`](../../symbols/ea.md#sym-ea3309e19545872f9ea982c8697da1183b08906b): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L140)
- [`InitializeCriticalSection`](../../symbols/a6.md#sym-a6e6dca0c3cf7cefd1bc2d438c51763c7bb09902): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L31)
- [`LeaveCriticalSection`](../../symbols/26.md#sym-262a4d36379fa349b233efe075332b0a78a9ed05): [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L247)
- [`MultiByteToWideChar`](../../symbols/52.md#sym-521b4d34287cd8038dacba8301501692a37c7278): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L87), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L94)
- [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L136)
- [`SetSize`](../../symbols/e2.md#sym-e22ea1293fb042adc10f80bde302f0bdba0a8509): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L91), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L99), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L163), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L172)
- [`WideCharToMultiByte`](../../symbols/88.md#sym-885413bc05fae204efcbfac9fd1f886a3464b6c8): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L95), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L102)
- [`WriteConsole`](../../symbols/09.md#sym-098e18462533c861caf8dea052b07bc09d27403d): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L112)
- [`WriteConsoleA`](../../symbols/ae.md#sym-ae92a787b5ca624763d14b516b48e25f36c85ed1): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L103), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L108)
- [`WriteLogEntry`](../../symbols/8a.md#sym-8ae9f2816439736e0562886bdb6b4500f858b8cf): [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L223)
- [`WriteLogEntryV`](../../symbols/5f.md#sym-5f1d0d9926d1f87ee9e711ab0fefd87e1366c8f1): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L203)
- [`WriteTextToConsole`](../../symbols/14.md#sym-142508f580f3fc2f149e4f67361fa1ee5f96831c): [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L244)
- [`WriteTextToDebugConsole`](../../symbols/90.md#sym-907fb40b7be0196990db4e184973ab988dc489a8): [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L246)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L135), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L174)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L27), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L39), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L52), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L53), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L54), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L55), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L56), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L124), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L141), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L147), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L149)
- [`_stprintf_s`](../../symbols/89.md#sym-89d7a2f9ab964719c42c4993439fb60abc4ba1a1): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L123)
- [`_vsntprintf_s`](../../symbols/74.md#sym-742bbacf16524fe8b08e700b10366c4ce1d8e901): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L168)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L140)
- [`va_end`](../../symbols/5a.md#sym-5a3ba1f41fca8224bf489cd8b80fbede9b391857): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L188), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L204)
- [`va_start`](../../symbols/de.md#sym-de59d14e3fe43a9f2e74cffa7e24dd9a0320e01d): [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L186), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L202)

## Lexical fallback (review macro or parser coverage)
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L71) `else`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L105) `else`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L121) `void CLogFile::GetTimeStatistics(const SYSTEMTIME* pSystemTime, PTSTR pszTimeStatistics, DWORD dwTimeStatisticsSize)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L133) `void CLogFile::FillEntryText(BUGTRAP_LOGLEVEL eLogLevel, const SYSTEMTIME* pSystemTime, PCTSTR pszEntry)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L234) `BOOL CLogFile::WriteLogEntryToConsole(BUGTRAP_LOGLEVEL eLogLevel, const SYSTEMTIME* pSystemTime, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszEntry)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp#L250) `else`
