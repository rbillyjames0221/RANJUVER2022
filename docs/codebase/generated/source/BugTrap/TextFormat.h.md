# RanSource/BugTrap/TextFormat.h

Source: [RanSource/BugTrap/TextFormat.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h)

- Encoding: `utf-8-sig`; lines: 26
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h#L16) `Encoding.h` — relative-exact: [RanSource/BugTrap/Encoding.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.h)

## Types, fields, declarations, enumerators and macros
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h#L20) **declaration** `const BYTE g_arrUTF8Preamble[] = { 0xEF, 0xBB, 0xBF };`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h#L22) **declaration** `const BYTE g_arrUTF16LEPreamble[] = { 0xFF, 0xFE };`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h#L24) **declaration** `const BYTE g_arrUTF16BEPreamble[] = { 0xFE, 0xFF };`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h#L26) **declaration** `DWORD DetectFileFormat(PCTSTR pszFileName, HANDLE hFile, BOOL& bTextFile, TEXT_ENCODING& eEncoding);`

## Global, member initializer and inline expression evidence
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h#L20) **init_declarator** `g_arrUTF8Preamble[] = { 0xEF, 0xBB, 0xBF }`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h#L22) **init_declarator** `g_arrUTF16LEPreamble[] = { 0xFF, 0xFE }`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h#L24) **init_declarator** `g_arrUTF16BEPreamble[] = { 0xFE, 0xFF }`
