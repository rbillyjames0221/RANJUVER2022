# RanSource/BugTrap/TextFormat.cpp

Source: [RanSource/BugTrap/TextFormat.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp)

- Encoding: `utf-8-sig`; lines: 144
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L16) `TextFormat.h` — relative-exact: [RanSource/BugTrap/TextFormat.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L17) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)

## Types, fields, declarations, enumerators and macros
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L20-L21) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L19) `#ifdef _DEBUG`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L20) `#define new DEBUG_NEW`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L21) `#endif`

## Function list
- [L31–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L31-L144) `DWORD DetectFileFormat(PCTSTR pszFileName, HANDLE hFile, BOOL& bTextFile, TEXT_ENCODING& eEncoding)` → [`DetectFileFormat`](../../symbols/f1.md#sym-f1061317ae8a7fc8a0528c4a462df9be34bde474)

### DetectFileFormat — [L31–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L31-L144)

`DWORD DetectFileFormat(PCTSTR pszFileName, HANDLE hFile, BOOL& bTextFile, TEXT_ENCODING& eEncoding)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L33) **binary_expression** `hFile != INVALID_HANDLE_VALUE`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L33) **call_expression** `_ASSERTE(hFile != INVALID_HANDLE_VALUE)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L35) **init_declarator** `dwNumRead = 0`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L36) **call_expression** `ReadFile(hFile, arrBuffer, sizeof(arrBuffer), &dwNumRead, NULL)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L36) **if_statement** `if (! ReadFile(hFile, arrBuffer, sizeof(arrBuffer), &dwNumRead, NULL))`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L36) **sizeof_expression** `sizeof(arrBuffer)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L36) **unary_expression** `! ReadFile(hFile, arrBuffer, sizeof(arrBuffer), &dwNumRead, NULL)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L38) **assignment_expression** `bTextFile = FALSE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L39) **assignment_expression** `eEncoding = TXTENC_ANSI`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L40) **call_expression** `SetFilePointer(hFile, 0, NULL, FILE_BEGIN)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L41) **return_statement** `return 0;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L43) **call_expression** `_T("<string>")`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L43) **init_declarator** `szXmlFileExt[] = _T("<string>")`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L44) **binary_expression** `countof(szXmlFileExt) - 1`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L44) **call_expression** `countof(szXmlFileExt)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L44) **init_declarator** `nXmlFileExtLength = countof(szXmlFileExt) - 1`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L45) **call_expression** `_tcslen(pszFileName)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L45) **init_declarator** `nFileNameLength = _tcslen(pszFileName)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L46) **binary_expression** `_tcsicmp(pszFileName + nFileNameLength - nXmlFileExtLength, szXmlFileExt) == 0`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L46) **binary_expression** `nFileNameLength >= nXmlFileExtLength`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L46) **binary_expression** `nFileNameLength >= nXmlFileExtLength && _tcsicmp(pszFileName + nFileNameLength - nXmlFileExtLength, szXmlFileExt) == 0`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L46) **binary_expression** `pszFileName + nFileNameLength`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L46) **binary_expression** `pszFileName + nFileNameLength - nXmlFileExtLength`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L46) **call_expression** `_tcsicmp(pszFileName + nFileNameLength - nXmlFileExtLength, szXmlFileExt)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L46) **init_declarator** `bIsXmlFile = nFileNameLength >= nXmlFileExtLength && _tcsicmp(pszFileName + nFileNameLength - nXmlFileExtLength, szXmlFileExt) == 0`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L47) **assignment_expression** `bTextFile = TRUE`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L49) **binary_expression** `dwNumRead >= sizeof(g_arrUTF16LEPreamble)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L49) **binary_expression** `dwNumRead >= sizeof(g_arrUTF16LEPreamble) && memcmp(arrBuffer, g_arrUTF16LEPreamble, sizeof(g_arrUTF16LEPreamble)) == 0`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L49) **binary_expression** `memcmp(arrBuffer, g_arrUTF16LEPreamble, sizeof(g_arrUTF16LEPreamble)) == 0`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L49) **call_expression** `memcmp(arrBuffer, g_arrUTF16LEPreamble, sizeof(g_arrUTF16LEPreamble))`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L49) **if_statement** `if (dwNumRead >= sizeof(g_arrUTF16LEPreamble) && memcmp(arrBuffer, g_arrUTF16LEPreamble, sizeof(g_arrUTF16LEPreamble)) == 0)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L49) **sizeof_expression** `sizeof(g_arrUTF16LEPreamble)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L51) **assignment_expression** `eEncoding = TXTENC_UTF16LE`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L52) **assignment_expression** `dwStartPos = sizeof(g_arrUTF16LEPreamble)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L52) **sizeof_expression** `sizeof(g_arrUTF16LEPreamble)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L53) **assignment_expression** `dwCharSize = sizeof(WCHAR)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L53) **sizeof_expression** `sizeof(WCHAR)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L54) **assignment_expression** `dwOffsetFromStart = 0`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L56) **binary_expression** `dwNumRead >= sizeof(g_arrUTF16BEPreamble)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L56) **binary_expression** `dwNumRead >= sizeof(g_arrUTF16BEPreamble) && memcmp(arrBuffer, g_arrUTF16BEPreamble, sizeof(g_arrUTF16BEPreamble)) == 0`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L56) **binary_expression** `memcmp(arrBuffer, g_arrUTF16BEPreamble, sizeof(g_arrUTF16BEPreamble)) == 0`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L56) **call_expression** `memcmp(arrBuffer, g_arrUTF16BEPreamble, sizeof(g_arrUTF16BEPreamble))`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L56) **if_statement** `if (dwNumRead >= sizeof(g_arrUTF16BEPreamble) && memcmp(arrBuffer, g_arrUTF16BEPreamble, sizeof(g_arrUTF16BEPreamble)) == 0)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L56) **sizeof_expression** `sizeof(g_arrUTF16BEPreamble)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L58) **assignment_expression** `eEncoding = TXTENC_UTF16BE`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L59) **assignment_expression** `dwStartPos = sizeof(g_arrUTF16BEPreamble)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L59) **sizeof_expression** `sizeof(g_arrUTF16BEPreamble)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L60) **assignment_expression** `dwCharSize = sizeof(WCHAR)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L60) **sizeof_expression** `sizeof(WCHAR)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L61) **assignment_expression** `dwOffsetFromStart = 1`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L63) **binary_expression** `dwNumRead >= sizeof(g_arrUTF8Preamble)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L63) **binary_expression** `dwNumRead >= sizeof(g_arrUTF8Preamble) && memcmp(arrBuffer, g_arrUTF8Preamble, sizeof(g_arrUTF8Preamble)) == 0`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L63) **binary_expression** `memcmp(arrBuffer, g_arrUTF8Preamble, sizeof(g_arrUTF8Preamble)) == 0`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L63) **call_expression** `memcmp(arrBuffer, g_arrUTF8Preamble, sizeof(g_arrUTF8Preamble))`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L63) **if_statement** `if (dwNumRead >= sizeof(g_arrUTF8Preamble) && memcmp(arrBuffer, g_arrUTF8Preamble, sizeof(g_arrUTF8Preamble)) == 0)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L63) **sizeof_expression** `sizeof(g_arrUTF8Preamble)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L65) **assignment_expression** `eEncoding = TXTENC_UTF8`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L66) **assignment_expression** `dwStartPos = sizeof(g_arrUTF8Preamble)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L66) **sizeof_expression** `sizeof(g_arrUTF8Preamble)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L67) **assignment_expression** `dwCharSize = sizeof(CHAR)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L67) **sizeof_expression** `sizeof(CHAR)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L68) **assignment_expression** `dwOffsetFromStart = 0`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L70) **if_statement** `if (bIsXmlFile)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L72) **init_declarator** `szXmlProcessingInstruction[] = "<string>"`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L73) **binary_expression** `sizeof(szXmlProcessingInstruction) - 1`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L73) **init_declarator** `dwXmlProcessingInstructionLength = sizeof(szXmlProcessingInstruction) - 1`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L73) **sizeof_expression** `sizeof(szXmlProcessingInstruction)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L74) **init_declarator** `szEncodingAttribute[] = "<string>"`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L75) **binary_expression** `sizeof(szEncodingAttribute) - 1`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L75) **init_declarator** `dwEncodingAttributeLength = sizeof(szEncodingAttribute) - 1`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L75) **sizeof_expression** `sizeof(szEncodingAttribute)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L76) **init_declarator** `szUTF8Encoding[] = "<string>"`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L77) **binary_expression** `sizeof(szUTF8Encoding) - 1`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L77) **init_declarator** `dwUTF8EncodingLength = sizeof(szUTF8Encoding) - 1`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L77) **sizeof_expression** `sizeof(szUTF8Encoding)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L79) **assignment_expression** `eEncoding = TXTENC_UTF8`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L80) **assignment_expression** `dwOffsetFromStart = 0`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L80) **assignment_expression** `dwStartPos = dwOffsetFromStart = 0`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L81) **assignment_expression** `dwCharSize = sizeof(CHAR)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L81) **sizeof_expression** `sizeof(CHAR)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L82) **binary_expression** `_memicmp(arrBuffer, szXmlProcessingInstruction, dwXmlProcessingInstructionLength) == 0`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L82) **binary_expression** `dwNumRead >= dwXmlProcessingInstructionLength`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L82) **binary_expression** `dwNumRead >= dwXmlProcessingInstructionLength && _memicmp(arrBuffer, szXmlProcessingInstruction, dwXmlProcessingInstructionLength) == 0`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L82) **call_expression** `_memicmp(arrBuffer, szXmlProcessingInstruction, dwXmlProcessingInstructionLength)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L82) **if_statement** `if (dwNumRead >= dwXmlProcessingInstructionLength && _memicmp(arrBuffer, szXmlProcessingInstruction, dwXmlProcessingInstructionLength) == 0)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L84) **init_declarator** `dwBytePos = dwXmlProcessingInstructionLength`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L85) **binary_expression** `dwBytePos < dwNumRead`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L85) **while_statement** `while (dwBytePos < dwNumRead)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L87) **binary_expression** `dwBytePos < dwNumRead`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L87) **binary_expression** `dwBytePos < dwNumRead && IsSpace(arrBuffer[dwBytePos])`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L87) **call_expression** `IsSpace(arrBuffer[dwBytePos])`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L87) **while_statement** `while (dwBytePos < dwNumRead && IsSpace(arrBuffer[dwBytePos]))`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L88) **update_expression** `++dwBytePos`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L89) **binary_expression** `arrBuffer[dwBytePos] == "<string>"`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L89) **binary_expression** `dwBytePos >= dwNumRead`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L89) **binary_expression** `dwBytePos >= dwNumRead \|\| arrBuffer[dwBytePos] == "<string>"`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L89) **if_statement** `if (dwBytePos >= dwNumRead \|\| arrBuffer[dwBytePos] == "<string>")`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L90) **break_statement** `break;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L91) **init_declarator** `dwWordStart = dwBytePos`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L92) **binary_expression** `dwBytePos < dwNumRead`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L92) **binary_expression** `dwBytePos < dwNumRead && IsAlpha(arrBuffer[dwBytePos])`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L92) **call_expression** `IsAlpha(arrBuffer[dwBytePos])`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L92) **while_statement** `while (dwBytePos < dwNumRead && IsAlpha(arrBuffer[dwBytePos]))`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L93) **update_expression** `++dwBytePos`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L94) **binary_expression** `dwBytePos - dwWordStart`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L94) **init_declarator** `dwWordLength = dwBytePos - dwWordStart`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L95) **binary_expression** `dwWordLength == 0`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L95) **if_statement** `if (dwWordLength == 0)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L96) **break_statement** `break;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L97) **binary_expression** `dwBytePos < dwNumRead`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L97) **binary_expression** `dwBytePos < dwNumRead && IsSpace(arrBuffer[dwBytePos])`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L97) **call_expression** `IsSpace(arrBuffer[dwBytePos])`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L97) **while_statement** `while (dwBytePos < dwNumRead && IsSpace(arrBuffer[dwBytePos]))`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L98) **update_expression** `++dwBytePos`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L99) **binary_expression** `arrBuffer[dwBytePos] == "<string>"`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L99) **binary_expression** `dwBytePos < dwNumRead`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L99) **binary_expression** `dwBytePos < dwNumRead && arrBuffer[dwBytePos] == "<string>"`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L99) **if_statement** `if (dwBytePos < dwNumRead && arrBuffer[dwBytePos] == "<string>")`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L100) **update_expression** `++dwBytePos`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L102) **break_statement** `break;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L103) **binary_expression** `dwBytePos < dwNumRead`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L103) **binary_expression** `dwBytePos < dwNumRead && IsSpace(arrBuffer[dwBytePos])`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L103) **call_expression** `IsSpace(arrBuffer[dwBytePos])`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L103) **while_statement** `while (dwBytePos < dwNumRead && IsSpace(arrBuffer[dwBytePos]))`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L104) **update_expression** `++dwBytePos`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L105) **binary_expression** `dwBytePos < dwNumRead`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L105) **binary_expression** `dwBytePos < dwNumRead && IsQuotation(arrBuffer[dwBytePos])`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L105) **call_expression** `IsQuotation(arrBuffer[dwBytePos])`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L105) **if_statement** `if (dwBytePos < dwNumRead && IsQuotation(arrBuffer[dwBytePos]))`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L106) **update_expression** `++dwBytePos`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L108) **break_statement** `break;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L109) **binary_expression** `dwBytePos < dwNumRead`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L109) **if_statement** `if (dwBytePos < dwNumRead)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L111) **init_declarator** `dwValueStart = dwBytePos`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L112) **binary_expression** `dwBytePos < dwNumRead`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L112) **binary_expression** `dwBytePos < dwNumRead && ! IsQuotation(arrBuffer[dwBytePos])`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L112) **call_expression** `IsQuotation(arrBuffer[dwBytePos])`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L112) **unary_expression** `! IsQuotation(arrBuffer[dwBytePos])`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L112) **while_statement** `while (dwBytePos < dwNumRead && ! IsQuotation(arrBuffer[dwBytePos]))`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L113) **update_expression** `++dwBytePos`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L114) **binary_expression** `dwBytePos - dwValueStart`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L114) **init_declarator** `dwValueLength = dwBytePos - dwValueStart`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L115) **binary_expression** `dwBytePos < dwNumRead`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L115) **if_statement** `if (dwBytePos < dwNumRead)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L116) **update_expression** `++dwBytePos`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L117) **binary_expression** `_memicmp(arrBuffer + dwWordStart, szEncodingAttribute, dwWordLength) == 0`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L117) **binary_expression** `arrBuffer + dwWordStart`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L117) **binary_expression** `dwWordLength == dwEncodingAttributeLength`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L117) **binary_expression** `dwWordLength == dwEncodingAttributeLength && _memicmp(arrBuffer + dwWordStart, szEncodingAttribute, dwWordLength) == 0`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L117) **call_expression** `_memicmp(arrBuffer + dwWordStart, szEncodingAttribute, dwWordLength)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L117) **if_statement** `if (dwWordLength == dwEncodingAttributeLength && _memicmp(arrBuffer + dwWordStart, szEncodingAttribute, dwWordLength) == 0)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L119) **binary_expression** `_memicmp(arrBuffer + dwValueStart, szUTF8Encoding, dwUTF8EncodingLength) != 0`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L119) **binary_expression** `arrBuffer + dwValueStart`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L119) **binary_expression** `dwValueLength != dwUTF8EncodingLength`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L119) **binary_expression** `dwValueLength != dwUTF8EncodingLength \|\| _memicmp(arrBuffer + dwValueStart, szUTF8Encoding, dwUTF8EncodingLength) != 0`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L119) **call_expression** `_memicmp(arrBuffer + dwValueStart, szUTF8Encoding, dwUTF8EncodingLength)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L119) **if_statement** `if (dwValueLength != dwUTF8EncodingLength \|\| _memicmp(arrBuffer + dwValueStart, szUTF8Encoding, dwUTF8EncodingLength) != 0)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L120) **assignment_expression** `eEncoding = TXTENC_ANSI`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L121) **break_statement** `break;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L129) **assignment_expression** `eEncoding = TXTENC_ANSI`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L130) **assignment_expression** `dwOffsetFromStart = 0`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L130) **assignment_expression** `dwStartPos = dwOffsetFromStart = 0`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L131) **assignment_expression** `dwCharSize = sizeof(CHAR)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L131) **sizeof_expression** `sizeof(CHAR)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L133) **assignment_expression** `dwBytePos += dwCharSize`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L133) **binary_expression** `dwBytePos < dwNumRead`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L133) **binary_expression** `dwStartPos + dwOffsetFromStart`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L133) **for_statement** `for (DWORD dwBytePos = dwStartPos + dwOffsetFromStart; dwBytePos < dwNumRead; dwBytePos += dwCharSize)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L133) **init_declarator** `dwBytePos = dwStartPos + dwOffsetFromStart`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L135) **binary_expression** `arrBuffer[dwBytePos] == 0`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L135) **if_statement** `if (arrBuffer[dwBytePos] == 0)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L137) **assignment_expression** `bTextFile = FALSE`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L138) **assignment_expression** `eEncoding = TXTENC_ANSI`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L139) **assignment_expression** `dwStartPos = 0`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L140) **break_statement** `break;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L143) **return_statement** `return dwStartPos;`

## Call-name cross-reference candidates
- [`IsAlpha`](../../symbols/a5.md#sym-a5e787502c01f146f79ee4cfe82b8b3519c7bd55): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L92)
- [`IsQuotation`](../../symbols/68.md#sym-68507e084997c0822859981e45487d127e0cff3f): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L105), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L112)
- [`IsSpace`](../../symbols/83.md#sym-834564fc1f94f733e4b9b958d3020b5d47f2cfeb): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L87), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L97), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L103)
- [`ReadFile`](../../symbols/d7.md#sym-d7fd01a502310e8357802950d90a33ad1c88b094): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L36)
- [`SetFilePointer`](../../symbols/f7.md#sym-f76cd4965dcfa85b406601a5fcdb9329b928f450): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L40)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L33)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L43)
- [`_memicmp`](../../symbols/16.md#sym-167391796f45ffbf3c9c6a2687c23eceee3d06cf): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L82), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L117), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L119)
- [`_tcsicmp`](../../symbols/a7.md#sym-a76433e0f48f02a9bc75dc280d8221bd1011e14a): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L46)
- [`_tcslen`](../../symbols/34.md#sym-34a2517e6dd24e3885de3a7ea3e52c73651e95ab): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L45)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L44)
- [`memcmp`](../../symbols/f7.md#sym-f7d1d081ce689f65415b0bb7b2c869f919d84e2f): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L49), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L56), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L63)

## Lexical fallback (review macro or parser coverage)
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L101) `else`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L107) `else`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp#L127) `else`
