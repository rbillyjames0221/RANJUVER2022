# RanSource/BugTrap/TextLogFile.h

Source: [RanSource/BugTrap/TextLogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h)

- Encoding: `utf-8-sig`; lines: 91
- Parsed function definitions: 3; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L16) `InMemLogFile.h` — relative-exact: [RanSource/BugTrap/InMemLogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L18) `Encoding.h` — relative-exact: [RanSource/BugTrap/Encoding.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L19) `MemStream.h` — relative-exact: [RanSource/BugTrap/MemStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L20) `TextFormat.h` — relative-exact: [RanSource/BugTrap/TextFormat.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h)

## Types, fields, declarations, enumerators and macros
- [L25–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L25-L72) **class_specifier** `CTextLogFile`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L29) **declaration** `CTextLogFile(void);`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L31) **field_declaration** `virtual BOOL LoadEntries(void);`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L33) **field_declaration** `virtual BOOL SaveEntries(BOOL bCrash);`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L35) **field_declaration** `virtual BOOL WriteLogEntry(BUGTRAP_LOGLEVEL eLogLevel, ENTRY_MODE eEntryMode, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszEntry);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L39) **declaration** `CTextLogFile(const CTextLogFile& rLogFile);`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L41) **field_declaration** `CTextLogFile& operator=(const CTextLogFile& rLogFile);`
- [L44–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L44-L51) **struct_specifier** `CTextLogEntry`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L49) **field_declaration** `BYTE m_pbData[0];`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L54) **field_declaration** `virtual PCTSTR GetLogFileExtension(void) const;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L56) **field_declaration** `CTextLogEntry* AllocLogEntry(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L58) **field_declaration** `BOOL AddToHead(BOOL bAddCrLf);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L60) **field_declaration** `BOOL AddToTail(BOOL bAddCrLf);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L62) **field_declaration** `BOOL AddToHead(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L64) **field_declaration** `BOOL AddToTail(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L66) **field_declaration** `void EncodeEntryText(void);`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L69) **field_declaration** `CUTF8EncStream m_EncStream;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L71) **field_declaration** `CMemStream m_MemStream;`

## Function list
- [L74–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L74-L76) `inline CTextLogFile::CTextLogFile(void) : CInMemLogFile(sizeof(g_arrUTF8Preamble)), m_MemStream(1024), m_EncStream(&m_MemStream)` → [`CTextLogFile`](../../symbols/cd.md#sym-cda3defa6e075b8b81017c0efba8bfb20634044a)
- [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L81-L84) `inline PCTSTR CTextLogFile::GetLogFileExtension(void) const` → [`GetLogFileExtension`](../../symbols/4c.md#sym-4cdee36abb7fa7862fa114029fded43f7d714635)
- [L86–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L86-L91) `inline void CTextLogFile::EncodeEntryText(void)` → [`EncodeEntryText`](../../symbols/4f.md#sym-4f866f5887392e2c3b82bf8ad6b73434d36def81)

### CTextLogFile::CTextLogFile — [L74–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L74-L76)

`inline CTextLogFile::CTextLogFile(void) : CInMemLogFile(sizeof(g_arrUTF8Preamble)), m_MemStream(1024), m_EncStream(&m_MemStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L74) **sizeof_expression** `sizeof(g_arrUTF8Preamble)`

### CTextLogFile::GetLogFileExtension — [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L81-L84)

`inline PCTSTR CTextLogFile::GetLogFileExtension(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L83) **call_expression** `_T("<string>")`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L83) **return_statement** `return _T("<string>");`

### CTextLogFile::EncodeEntryText — [L86–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L86-L91)

`inline void CTextLogFile::EncodeEntryText(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L88) **call_expression** `m_EncStream.Reset()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L89) **call_expression** `GetEntryText()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L89) **init_declarator** `pszEntry = GetEntryText()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L90) **call_expression** `m_EncStream.WriteUTF8Bin(pszEntry)`

## Call-name cross-reference candidates
- [`GetEntryText`](../../symbols/75.md#sym-75ddb6010414551f75b55b668512fef482b6330e): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L89)
- [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L88)
- [`WriteUTF8Bin`](../../symbols/dc.md#sym-dc5ff8ef8a9da4837cdd7b8a29f03a844da515d8): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L90)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L83)

## Lexical fallback (review macro or parser coverage)
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L56) `CTextLogEntry* AllocLogEntry(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L62) `BOOL AddToHead(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h#L64) `BOOL AddToTail(const BYTE* pbData, DWORD dwSize, BOOL bAddCrLf);`
