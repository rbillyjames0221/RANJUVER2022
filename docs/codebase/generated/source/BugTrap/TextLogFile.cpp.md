# RanSource/BugTrap/TextLogFile.cpp

Source: [RanSource/BugTrap/TextLogFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp)

- Encoding: `utf-8-sig`; lines: 287
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L16) `TextLogFile.h` — relative-exact: [RanSource/BugTrap/TextLogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L17) `TextFormat.h` — relative-exact: [RanSource/BugTrap/TextFormat.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L18) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)

## Types, fields, declarations, enumerators and macros
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L21-L22) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L20) `#ifdef _DEBUG`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L21) `#define new DEBUG_NEW`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L22) `#endif`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L29) `#ifdef _DEBUG`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L31) `#endif`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L126) `#ifdef _DEBUG`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L131) `#endif`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L141) `#ifdef _DEBUG`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L143) `#endif`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L157) `#ifdef _DEBUG`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L162) `#endif`

## Function list
- [L27–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L27-L133) `BOOL CTextLogFile::LoadEntries(void)` → [`LoadEntries`](../../symbols/ec.md#sym-ec1fcc21f015aea78e3ffdc25d5b92c92cde29f1)
- [L139–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L139-L165) `BOOL CTextLogFile::SaveEntries(BOOL /*bCrash*/)` → [`SaveEntries`](../../symbols/f9.md#sym-f9f20c0dae866acddeddea408f94d64d5b420ee1)
- [L173–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L173-L189) `CTextLogFile::CTextLogEntry* CTextLogFile::AllocLogEntry(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf)` → [`AllocLogEntry`](../../symbols/b5.md#sym-b53b5059588a93e2d38234986e2d313ecb06ec5b)
- [L197–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L197-L207) `BOOL CTextLogFile::AddToHead(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf)` → [`AddToHead`](../../symbols/39.md#sym-3944454f30422c2ecff8299ce21427626eed5487)
- [L215–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L215-L225) `BOOL CTextLogFile::AddToTail(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf)` → [`AddToTail`](../../symbols/d9.md#sym-d96c9a2b9f7bb292c0dd9ec0eec54a9c77d65475)
- [L231–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L231-L239) `BOOL CTextLogFile::AddToHead(BOOL bAddCrLf)` → [`AddToHead`](../../symbols/39.md#sym-3944454f30422c2ecff8299ce21427626eed5487)
- [L245–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L245-L253) `BOOL CTextLogFile::AddToTail(BOOL bAddCrLf)` → [`AddToTail`](../../symbols/d9.md#sym-d96c9a2b9f7bb292c0dd9ec0eec54a9c77d65475)
- [L262–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L262-L287) `BOOL CTextLogFile::WriteLogEntry(BUGTRAP_LOGLEVEL eLogLevel, ENTRY_MODE eEntryMode, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszEntry)` → [`WriteLogEntry`](../../symbols/8a.md#sym-8ae9f2816439736e0562886bdb6b4500f858b8cf)

### CTextLogFile::LoadEntries — [L27–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L27-L133)

`BOOL CTextLogFile::LoadEntries(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L30) **call_expression** `GetTickCount()`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L30) **init_declarator** `dwStartTime = GetTickCount()`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L32) **init_declarator** `bResult = FALSE`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L33) **call_expression** `GetLogFileName()`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L33) **init_declarator** `pszLogFileName = GetLogFileName()`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L34) **call_expression** `CreateFile(pszLogFileName, GENERIC_READ, FILE_SHARE_READ, NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L34) **init_declarator** `hFile = CreateFile(pszLogFileName, GENERIC_READ, FILE_SHARE_READ, NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L35) **binary_expression** `hFile != INVALID_HANDLE_VALUE`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L35) **if_statement** `if (hFile != INVALID_HANDLE_VALUE)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L37) **call_expression** `GetFileSize(hFile, NULL)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L37) **cast_expression** `(DWORD)GetFileSize(hFile, NULL)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L37) **init_declarator** `dwFileSize = (DWORD)GetFileSize(hFile, NULL)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L38) **binary_expression** `dwFileSize == 0`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L38) **if_statement** `if (dwFileSize == 0)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L41) **call_expression** `CloseHandle(hFile)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L42) **return_statement** `return TRUE;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L44) **call_expression** `min(dwFileSize, g_dwMaxBufferSize)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L44) **init_declarator** `dwBufferSize = min(dwFileSize, g_dwMaxBufferSize)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L45) **init_declarator** `pFileBuffer = new BYTE[dwBufferSize]`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L45) **new_expression** `new BYTE[dwBufferSize]`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L46) **if_statement** `if (pFileBuffer)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L48) **sizeof_expression** `sizeof(g_arrUTF8Preamble)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L49) **init_declarator** `dwWritten = 0`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L50) **call_expression** `ReadFile(hFile, arrUTF8Preamble, sizeof(arrUTF8Preamble), &dwWritten, NULL)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L50) **if_statement** `if (ReadFile(hFile, arrUTF8Preamble, sizeof(arrUTF8Preamble), &dwWritten, NULL) && dwWritten == sizeof(arrUTF8Preamble) && memcmp(arrUTF8Preamble, g_arrUTF8Preamble, sizeof(arrUTF8Preamble)) == 0)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L50) **sizeof_expression** `sizeof(arrUTF8Preamble)`
- [L50–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L50-L51) **binary_expression** `ReadFile(hFile, arrUTF8Preamble, sizeof(arrUTF8Preamble), &dwWritten, NULL) && dwWritten == sizeof(arrUTF8Preamble)`
- [L50–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L50-L51) **binary_expression** `ReadFile(hFile, arrUTF8Preamble, sizeof(arrUTF8Preamble), &dwWritten, NULL) && dwWritten == sizeof(arrUTF8Preamble) && memcmp(arrUTF8Preamble, g_arrUTF8Preamble, sizeof(arrUTF8Preamble)) == 0`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L51) **binary_expression** `dwWritten == sizeof(arrUTF8Preamble)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L51) **binary_expression** `memcmp(arrUTF8Preamble, g_arrUTF8Preamble, sizeof(arrUTF8Preamble)) == 0`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L51) **call_expression** `memcmp(arrUTF8Preamble, g_arrUTF8Preamble, sizeof(arrUTF8Preamble))`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L51) **sizeof_expression** `sizeof(arrUTF8Preamble)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L53) **assignment_expression** `bResult = TRUE`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L54) **init_declarator** `dwCurrentPos = 0`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L54) **init_declarator** `dwLineStart = 0`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L55) **for_statement** `for (;;)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L57) **assignment_expression** `dwWritten = 0`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L58) **binary_expression** `dwBufferSize - dwCurrentPos`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L58) **init_declarator** `dwFreeSize = dwBufferSize - dwCurrentPos`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L59) **binary_expression** `pFileBuffer + dwCurrentPos`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L59) **call_expression** `ReadFile(hFile, pFileBuffer + dwCurrentPos, dwFreeSize, &dwWritten, NULL)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L59) **if_statement** `if (! ReadFile(hFile, pFileBuffer + dwCurrentPos, dwFreeSize, &dwWritten, NULL))`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L59) **unary_expression** `! ReadFile(hFile, pFileBuffer + dwCurrentPos, dwFreeSize, &dwWritten, NULL)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L60) **goto_statement** `goto end;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L61) **binary_expression** `dwWritten < dwFreeSize`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L61) **init_declarator** `bEndOfFile = dwWritten < dwFreeSize`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L62) **assignment_expression** `dwWritten += dwCurrentPos`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L63) **assignment_expression** `dwCurrentPos = 0`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L64) **binary_expression** `dwWritten == 0`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L64) **if_statement** `if (dwWritten == 0)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L65) **goto_statement** `goto end;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L66) **for_statement** `for (;;)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L68) **binary_expression** `dwCurrentPos >= dwWritten`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L68) **binary_expression** `dwCurrentPos >= dwWritten && ! bEndOfFile`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L68) **if_statement** `if (dwCurrentPos >= dwWritten && ! bEndOfFile)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L68) **unary_expression** `! bEndOfFile`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L70) **binary_expression** `dwLineStart > 0`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L70) **if_statement** `if (dwLineStart > 0)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L72) **assignment_expression** `dwCurrentPos -= dwLineStart`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L73) **binary_expression** `pFileBuffer + dwLineStart`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L73) **call_expression** `MoveMemory(pFileBuffer, pFileBuffer + dwLineStart, dwCurrentPos)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L74) **assignment_expression** `dwLineStart = 0`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L78) **assignment_expression** `dwBufferSize *= 2`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L79) **init_declarator** `pNewFileBuffer = new BYTE[dwBufferSize]`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L79) **new_expression** `new BYTE[dwBufferSize]`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L80) **if_statement** `if (! pNewFileBuffer)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L80) **unary_expression** `! pNewFileBuffer`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L82) **assignment_expression** `bResult = FALSE`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L83) **goto_statement** `goto end;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L85) **call_expression** `CopyMemory(pNewFileBuffer, pFileBuffer, dwCurrentPos)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L86) **delete_expression** `delete[] pFileBuffer`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L87) **assignment_expression** `pFileBuffer = pNewFileBuffer`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L89) **break_statement** `break;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L91) **binary_expression** `dwCurrentPos < dwWritten`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L91) **binary_expression** `pFileBuffer[dwCurrentPos] == "<string>"`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L91) **binary_expression** `pFileBuffer[dwCurrentPos] == "<string>" \|\| pFileBuffer[dwCurrentPos] == "<string>"`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L91) **conditional_expression** `dwCurrentPos < dwWritten ? pFileBuffer[dwCurrentPos] == "<string>" \|\| pFileBuffer[dwCurrentPos] == "<string>" : bEndOfFile`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L91) **if_statement** `if (dwCurrentPos < dwWritten ? pFileBuffer[dwCurrentPos] == "<string>" \|\| pFileBuffer[dwCurrentPos] == "<string>" : bEndOfFile)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L93) **binary_expression** `dwCurrentPos - dwLineStart`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L93) **binary_expression** `dwLineStart < dwCurrentPos`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L93) **binary_expression** `dwLineStart < dwCurrentPos && ! AddToTail(pFileBuffer + dwLineStart, dwCurrentPos - dwLineStart, true)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L93) **binary_expression** `pFileBuffer + dwLineStart`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L93) **call_expression** `AddToTail(pFileBuffer + dwLineStart, dwCurrentPos - dwLineStart, true)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L93) **if_statement** `if (dwLineStart < dwCurrentPos && ! AddToTail(pFileBuffer + dwLineStart, dwCurrentPos - dwLineStart, true))`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L93) **unary_expression** `! AddToTail(pFileBuffer + dwLineStart, dwCurrentPos - dwLineStart, true)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L95) **assignment_expression** `bResult = FALSE`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L96) **goto_statement** `goto end;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L98) **binary_expression** `dwCurrentPos == dwWritten`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L98) **if_statement** `if (dwCurrentPos == dwWritten) // bEndOfFile == TRUE, see condition above`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L100) **assignment_expression** `bResult = TRUE`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L101) **goto_statement** `goto end;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L103) **assignment_expression** `dwLineStart = dwCurrentPos + 1`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L103) **binary_expression** `dwCurrentPos + 1`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L105) **update_expression** `++dwCurrentPos`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L110) **if_statement** `if (! bResult)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L110) **unary_expression** `! bResult`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L111) **call_expression** `FreeEntries()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L112) **delete_expression** `delete[] pFileBuffer`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L114) **call_expression** `CloseHandle(hFile)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L118) **call_expression** `GetLastError()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L118) **init_declarator** `dwLastError = GetLastError()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L119) **binary_expression** `dwLastError == ERROR_FILE_NOT_FOUND`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L119) **if_statement** `if (dwLastError == ERROR_FILE_NOT_FOUND \|\| dwLastError == ERROR_PATH_NOT_FOUND \|\| GetFileAttributes(pszLogFileName) == INVALID_FILE_ATTRIBUTES)`
- [L119–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L119-L120) **binary_expression** `dwLastError == ERROR_FILE_NOT_FOUND \|\| dwLastError == ERROR_PATH_NOT_FOUND`
- [L119–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L119-L121) **binary_expression** `dwLastError == ERROR_FILE_NOT_FOUND \|\| dwLastError == ERROR_PATH_NOT_FOUND \|\| GetFileAttributes(pszLogFileName) == INVALID_FILE_ATTRIBUTES`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L120) **binary_expression** `dwLastError == ERROR_PATH_NOT_FOUND`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L121) **binary_expression** `GetFileAttributes(pszLogFileName) == INVALID_FILE_ATTRIBUTES`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L121) **call_expression** `GetFileAttributes(pszLogFileName)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L123) **assignment_expression** `bResult = TRUE`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L127) **call_expression** `GetTickCount()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L127) **init_declarator** `dwEndTime = GetTickCount()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L129) **binary_expression** `dwEndTime - dwStartTime`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L129) **call_expression** `GetNumBytes()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L129) **call_expression** `GetNumEntries()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L129) **call_expression** `_T("<string>")`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L129) **call_expression** `_stprintf_s(szMessage, countof(szMessage), _T("<string>"), GetNumEntries(), GetNumBytes(), dwEndTime - dwStartTime)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L129) **call_expression** `countof(szMessage)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L130) **call_expression** `OutputDebugString(szMessage)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L132) **return_statement** `return bResult;`

### CTextLogFile::SaveEntries — [L139–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L139-L165)

`BOOL CTextLogFile::SaveEntries(BOOL /*bCrash*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L142) **call_expression** `GetTickCount()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L142) **init_declarator** `dwStartTime = GetTickCount()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L144) **call_expression** `GetLogFileName()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L144) **init_declarator** `pszLogFileName = GetLogFileName()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L145) **call_expression** `CreateFile(pszLogFileName, GENERIC_WRITE, 0, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L145) **init_declarator** `hFile = CreateFile(pszLogFileName, GENERIC_WRITE, 0, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L146) **binary_expression** `hFile == INVALID_HANDLE_VALUE`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L146) **if_statement** `if (hFile == INVALID_HANDLE_VALUE)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L147) **return_statement** `return FALSE;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L149) **call_expression** `WriteFile(hFile, g_arrUTF8Preamble, sizeof(g_arrUTF8Preamble), &dwWritten, NULL)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L149) **sizeof_expression** `sizeof(g_arrUTF8Preamble)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L150) **call_expression** `GetFirstEntry()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L150) **init_declarator** `* pLogEntry = GetFirstEntry()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L151) **while_statement** `while (pLogEntry)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L153) **cast_expression** `(CTextLogEntry*)pLogEntry`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L153) **init_declarator** `* pTextLogEntry = (CTextLogEntry*)pLogEntry`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L154) **call_expression** `WriteFile(hFile, pTextLogEntry->m_pbData, pTextLogEntry->m_dwSize, &dwWritten, NULL)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L155) **assignment_expression** `pLogEntry = pLogEntry->m_pNextEntry`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L158) **call_expression** `GetTickCount()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L158) **init_declarator** `dwEndTime = GetTickCount()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L160) **binary_expression** `dwEndTime - dwStartTime`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L160) **call_expression** `GetNumBytes()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L160) **call_expression** `GetNumEntries()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L160) **call_expression** `_T("<string>")`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L160) **call_expression** `_stprintf_s(szMessage, countof(szMessage), _T("<string>"), GetNumEntries(), GetNumBytes(), dwEndTime - dwStartTime)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L160) **call_expression** `countof(szMessage)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L161) **call_expression** `OutputDebugString(szMessage)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L163) **call_expression** `CloseHandle(hFile)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L164) **return_statement** `return TRUE;`

### CTextLogFile::AllocLogEntry — [L173–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L173-L189)

`CTextLogFile::CTextLogEntry* CTextLogFile::AllocLogEntry(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L175) **binary_expression** `dwSize + 2`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L175) **conditional_expression** `bAddCrLf ? dwSize + 2 : dwSize`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L175) **init_declarator** `dwFullSize = bAddCrLf ? dwSize + 2 : dwSize`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L176) **binary_expression** `sizeof(CTextLogEntry) + dwFullSize`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L176) **cast_expression** `(CTextLogEntry*)new BYTE[sizeof(CTextLogEntry) + dwFullSize]`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L176) **init_declarator** `* pLogEntry = (CTextLogEntry*)new BYTE[sizeof(CTextLogEntry) + dwFullSize]`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L176) **new_expression** `new BYTE[sizeof(CTextLogEntry) + dwFullSize]`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L176) **sizeof_expression** `sizeof(CTextLogEntry)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L177) **if_statement** `if (pLogEntry)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L179) **assignment_expression** `pLogEntry->m_dwSize = dwFullSize`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L180) **init_declarator** `pDstData = pLogEntry->m_pbData`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L181) **call_expression** `CopyMemory(pDstData, pbData, dwSize)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L182) **if_statement** `if (bAddCrLf)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L184) **assignment_expression** `pDstData[dwSize++] = _T("<string>")`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L184) **call_expression** `_T("<string>")`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L184) **update_expression** `dwSize++`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L185) **assignment_expression** `pDstData[dwSize++] = _T("<string>")`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L185) **call_expression** `_T("<string>")`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L185) **update_expression** `dwSize++`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L188) **return_statement** `return pLogEntry;`

### CTextLogFile::AddToHead — [L197–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L197-L207)

`BOOL CTextLogFile::AddToHead(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L199) **call_expression** `AllocLogEntry(pbData, dwSize, bAddCrLf)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L199) **init_declarator** `* pLogEntry = AllocLogEntry(pbData, dwSize, bAddCrLf)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L200) **if_statement** `if (pLogEntry)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L202) **call_expression** `CInMemLogFile::AddToHead(pLogEntry)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L203) **return_statement** `return TRUE;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L206) **return_statement** `return FALSE;`

### CTextLogFile::AddToTail — [L215–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L215-L225)

`BOOL CTextLogFile::AddToTail(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L217) **call_expression** `AllocLogEntry(pbData, dwSize, bAddCrLf)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L217) **init_declarator** `* pLogEntry = AllocLogEntry(pbData, dwSize, bAddCrLf)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L218) **if_statement** `if (pLogEntry)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L220) **call_expression** `CInMemLogFile::AddToTail(pLogEntry)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L221) **return_statement** `return TRUE;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L224) **return_statement** `return FALSE;`

### CTextLogFile::AddToHead — [L231–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L231-L239)

`BOOL CTextLogFile::AddToHead(BOOL bAddCrLf)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L233) **call_expression** `m_MemStream.GetBuffer()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L233) **init_declarator** `* pBuffer = m_MemStream.GetBuffer()`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L234) **binary_expression** `pBuffer == NULL`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L234) **if_statement** `if (pBuffer == NULL)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L235) **return_statement** `return FALSE;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L236) **call_expression** `m_MemStream.GetLength()`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L236) **cast_expression** `(DWORD)m_MemStream.GetLength()`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L236) **init_declarator** `dwLength = (DWORD)m_MemStream.GetLength()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L237) **binary_expression** `dwLength > 0`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L237) **call_expression** `_ASSERTE(dwLength > 0)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L238) **call_expression** `AddToHead(pBuffer, dwLength, bAddCrLf)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L238) **return_statement** `return AddToHead(pBuffer, dwLength, bAddCrLf);`

### CTextLogFile::AddToTail — [L245–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L245-L253)

`BOOL CTextLogFile::AddToTail(BOOL bAddCrLf)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L247) **call_expression** `m_MemStream.GetBuffer()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L247) **init_declarator** `* pBuffer = m_MemStream.GetBuffer()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L248) **binary_expression** `pBuffer == NULL`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L248) **if_statement** `if (pBuffer == NULL)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L249) **return_statement** `return FALSE;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L250) **call_expression** `m_MemStream.GetLength()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L250) **cast_expression** `(DWORD)m_MemStream.GetLength()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L250) **init_declarator** `dwLength = (DWORD)m_MemStream.GetLength()`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L251) **binary_expression** `dwLength > 0`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L251) **call_expression** `_ASSERTE(dwLength > 0)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L252) **call_expression** `AddToTail(pBuffer, dwLength, bAddCrLf)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L252) **return_statement** `return AddToTail(pBuffer, dwLength, bAddCrLf);`

### CTextLogFile::WriteLogEntry — [L262–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L262-L287)

`BOOL CTextLogFile::WriteLogEntry(BUGTRAP_LOGLEVEL eLogLevel, ENTRY_MODE eEntryMode, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L264) **init_declarator** `bResult = TRUE`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L265) **call_expression** `GetLogLevel()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L265) **init_declarator** `eLogFileLevel = GetLogLevel()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L266) **binary_expression** `eLogLevel <= eLogFileLevel`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L266) **if_statement** `if (eLogLevel <= eLogFileLevel)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L269) **call_expression** `GetLocalTime(&st)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L270) **call_expression** `WriteLogEntryToConsole(eLogLevel, &st, rcsConsoleAccess, pszEntry)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L270) **if_statement** `if (! WriteLogEntryToConsole(eLogLevel, &st, rcsConsoleAccess, pszEntry))`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L270) **unary_expression** `! WriteLogEntryToConsole(eLogLevel, &st, rcsConsoleAccess, pszEntry)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L271) **call_expression** `FillEntryText(eLogLevel, &st, pszEntry)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L272) **call_expression** `EncodeEntryText()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L273) **switch_statement** `switch (eEntryMode)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L275) **case_statement** `case EM_APPEND`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L276) **call_expression** `AddToTail(FALSE)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L277) **break_statement** `break;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L278) **case_statement** `case EM_INSERT`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L279) **call_expression** `AddToHead(FALSE)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L280) **break_statement** `break;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L281) **case_statement** `default`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L282) **call_expression** `_ASSERT(FALSE)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L283) **assignment_expression** `bResult = FALSE`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L286) **return_statement** `return bResult;`

## Call-name cross-reference candidates
- [`AddToHead`](../../symbols/39.md#sym-3944454f30422c2ecff8299ce21427626eed5487): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L202), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L238), [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L279)
- [`AddToTail`](../../symbols/d9.md#sym-d96c9a2b9f7bb292c0dd9ec0eec54a9c77d65475): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L93), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L220), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L252), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L276)
- [`AllocLogEntry`](../../symbols/b5.md#sym-b53b5059588a93e2d38234986e2d313ecb06ec5b): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L199), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L217)
- [`CloseHandle`](../../symbols/7c.md#sym-7c376981e20d6d653e0df1db5c58fa5d8bb42c5c): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L41), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L114), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L163)
- [`CopyMemory`](../../symbols/45.md#sym-458e48cc43019301684cc6e67f10d703219d3d8f): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L85), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L181)
- [`CreateFile`](../../symbols/8f.md#sym-8f40f57f9492b3e48f797cfcaf50c07df2a5569c): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L34), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L145)
- [`EncodeEntryText`](../../symbols/4f.md#sym-4f866f5887392e2c3b82bf8ad6b73434d36def81): [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L272)
- [`FillEntryText`](../../symbols/87.md#sym-87de6278b2f616b1fd063ad8a4c3dd9d3433dbf8): [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L271)
- [`FreeEntries`](../../symbols/60.md#sym-608f113455d605aa213f15de0eb8aaf8529b1414): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L111)
- [`GetBuffer`](../../symbols/e1.md#sym-e179077f5b191d92bcc76b1b276ac334f3d44b14): [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L233), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L247)
- [`GetFileAttributes`](../../symbols/02.md#sym-02e33b49b28fd7abf67a6360478728eb23bcdcb7): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L121)
- [`GetFileSize`](../../symbols/ca.md#sym-ca029d0e848a5c50bd8f8b65a8b59e91056276c2): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L37)
- [`GetFirstEntry`](../../symbols/13.md#sym-136cd712289283979fc33246335ec3f1e9e6ca36): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L150)
- [`GetLastError`](../../symbols/01.md#sym-014f95e7fe494efb615cafb9df74edca26637353): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L118)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L236), [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L250)
- [`GetLocalTime`](../../symbols/16.md#sym-16e20d8327e09da9f79ed25bc0524ab40c799001): [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L269)
- [`GetLogFileName`](../../symbols/8f.md#sym-8f7acdfcd302c6b557af711407d7c093df179cd9): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L33), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L144)
- [`GetLogLevel`](../../symbols/c6.md#sym-c686c72c88e93fdf3bd56024576c363dcc6e8664): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L265)
- [`GetNumBytes`](../../symbols/b5.md#sym-b5fd53544f365971b3265a24b2d7e6c5aefc0f64): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L129), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L160)
- [`GetNumEntries`](../../symbols/43.md#sym-43d513fc9ebac124a1d6b220b4d256decff201ae): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L129), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L160)
- [`GetTickCount`](../../symbols/84.md#sym-847bfd9044ae56313461fda6566be75a1f13daad): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L30), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L127), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L142), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L158)
- [`MoveMemory`](../../symbols/70.md#sym-7075bd549f333e69f3cd7cdcc4ae53fdae690fc9): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L73)
- [`OutputDebugString`](../../symbols/03.md#sym-037a300ae91301413bb50c4bdc2b20c810fb51b3): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L130), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L161)
- [`ReadFile`](../../symbols/d7.md#sym-d7fd01a502310e8357802950d90a33ad1c88b094): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L50), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L59)
- [`WriteFile`](../../symbols/94.md#sym-94dee2fafe1d10d5ce6db659eb0c0fcb3d5842be): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L149), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L154)
- [`WriteLogEntryToConsole`](../../symbols/88.md#sym-884e2f6d5581acff9c509d61177671ff76846ae8): [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L270)
- [`_ASSERT`](../../symbols/a6.md#sym-a6fb5bfbe57466617840d618337d309d05bff0d9): [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L282)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L237), [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L251)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L129), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L160), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L184), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L185)
- [`_stprintf_s`](../../symbols/89.md#sym-89d7a2f9ab964719c42c4993439fb60abc4ba1a1): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L129), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L160)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L129), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L160)
- [`memcmp`](../../symbols/f7.md#sym-f7d1d081ce689f65415b0bb7b2c869f919d84e2f): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L51)
- [`min`](../../symbols/b6.md#sym-b6c935d4f3c7b220fa038613a1f9c1b56b255a86): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L44)

## Lexical fallback (review macro or parser coverage)
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L76) `else`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L116) `else`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L173) `CTextLogFile::CTextLogEntry* CTextLogFile::AllocLogEntry(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L197) `BOOL CTextLogFile::AddToHead(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L205) `else`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L215) `BOOL CTextLogFile::AddToTail(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp#L223) `else`
