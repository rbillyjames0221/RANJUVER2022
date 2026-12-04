# RanSource/BugTrap/InMemLogFile.h

Source: [RanSource/BugTrap/InMemLogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h)

- Encoding: `utf-8-sig`; lines: 183
- Parsed function definitions: 11; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L16) `LogFile.h` — relative-exact: [RanSource/BugTrap/LogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h)

## Types, fields, declarations, enumerators and macros
- [L22–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L22-L97) **class_specifier** `CInMemLogFile`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L26) **declaration** `CInMemLogFile(DWORD dwInitialLogSizeInBytes);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L28) **declaration** `virtual ~CInMemLogFile(void);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L30) **field_declaration** `virtual DWORD GetLogSizeInEntries(void) const;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L32) **field_declaration** `virtual BOOL SetLogSizeInEntries(DWORD dwLogSizeInEntries);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L34) **field_declaration** `virtual DWORD GetLogSizeInBytes(void) const;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L36) **field_declaration** `virtual BOOL SetLogSizeInBytes(DWORD dwLogSizeInBytes);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L38) **field_declaration** `virtual BOOL ClearEntries(void);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L40) **field_declaration** `virtual void Close(void);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L42) **field_declaration** `DWORD GetNumEntries(void) const;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L44) **field_declaration** `DWORD GetNumBytes(void) const;`
- [L48–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L48-L56) **struct_specifier** `CLogEntry`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L51) **field_declaration** `CLogEntry* m_pPrevEntry;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L53) **field_declaration** `CLogEntry* m_pNextEntry;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L55) **field_declaration** `DWORD m_dwSize;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L59) **field_declaration** `CLogEntry* GetFirstEntry(void) const;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L61) **field_declaration** `CLogEntry* GetLastEntry(void) const;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L63) **field_declaration** `void AddToHead(CLogEntry* pLogEntry);`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L65) **field_declaration** `void AddToTail(CLogEntry* pLogEntry);`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L67) **field_declaration** `void DeleteHead(void);`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L69) **field_declaration** `void DeleteTail(void);`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L71) **field_declaration** `void FreeHead(void);`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L73) **field_declaration** `void FreeTail(void);`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L75) **field_declaration** `void FreeEntries(void);`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L79) **declaration** `CInMemLogFile(const CInMemLogFile& rLogFile);`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L81) **field_declaration** `CInMemLogFile& operator=(const CInMemLogFile& rLogFile);`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L84) **field_declaration** `DWORD m_dwNumEntries;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L86) **field_declaration** `DWORD m_dwNumBytes;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L88) **field_declaration** `DWORD m_dwInitialLogSizeInBytes;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L90) **field_declaration** `DWORD m_dwLogSizeInEntries;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L92) **field_declaration** `DWORD m_dwLogSizeInBytes;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L94) **field_declaration** `CLogEntry* m_pFirstEntry;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L96) **field_declaration** `CLogEntry* m_pLastEntry;`

## Function list
- [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L102-L105) `inline DWORD CInMemLogFile::GetLogSizeInEntries(void) const` → [`GetLogSizeInEntries`](../../symbols/8b.md#sym-8bbf336aeed4df024fd62fce07a3911dee32d2b3)
- [L111–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L111-L115) `inline BOOL CInMemLogFile::SetLogSizeInEntries(DWORD dwLogSizeInEntries)` → [`SetLogSizeInEntries`](../../symbols/7c.md#sym-7cf9ee7bb37f8bace8d40705c8670bf932f5ee6f)
- [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L120-L123) `inline DWORD CInMemLogFile::GetLogSizeInBytes(void) const` → [`GetLogSizeInBytes`](../../symbols/ae.md#sym-ae07c3eb31ce89dbae6da09013db79975bde62df)
- [L129–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L129-L133) `inline BOOL CInMemLogFile::SetLogSizeInBytes(DWORD dwLogSizeInBytes)` → [`SetLogSizeInBytes`](../../symbols/33.md#sym-33db34abd24c16542bb58247c490aa32dc94baef)
- [L138–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L138-L141) `inline CInMemLogFile::CLogEntry* CInMemLogFile::GetFirstEntry(void) const` → [`GetFirstEntry`](../../symbols/13.md#sym-136cd712289283979fc33246335ec3f1e9e6ca36)
- [L146–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L146-L149) `inline CInMemLogFile::CLogEntry* CInMemLogFile::GetLastEntry(void) const` → [`GetLastEntry`](../../symbols/28.md#sym-28685d45528e0bf612a9efbfa595d48a5a304a4b)
- [L154–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L154-L157) `inline DWORD CInMemLogFile::GetNumEntries(void) const` → [`GetNumEntries`](../../symbols/43.md#sym-43d513fc9ebac124a1d6b220b4d256decff201ae)
- [L162–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L162-L165) `inline DWORD CInMemLogFile::GetNumBytes(void) const` → [`GetNumBytes`](../../symbols/b5.md#sym-b5fd53544f365971b3265a24b2d7e6c5aefc0f64)
- [L167–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L167-L170) `inline CInMemLogFile::~CInMemLogFile(void)` → [`~CInMemLogFile`](../../symbols/13.md#sym-13ce61fe488a49026d56443bde95d2a0fae328cf)
- [L175–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L175-L179) `inline BOOL CInMemLogFile::ClearEntries(void)` → [`ClearEntries`](../../symbols/90.md#sym-90e1f5e77af0940c900414e51d576c130930b4bd)
- [L181–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L181-L183) `inline void CInMemLogFile::Close(void)` → [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a)

### CInMemLogFile::GetLogSizeInEntries — [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L102-L105)

`inline DWORD CInMemLogFile::GetLogSizeInEntries(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L104) **return_statement** `return m_dwLogSizeInEntries;`

### CInMemLogFile::SetLogSizeInEntries — [L111–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L111-L115)

`inline BOOL CInMemLogFile::SetLogSizeInEntries(DWORD dwLogSizeInEntries)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L113) **assignment_expression** `m_dwLogSizeInEntries = dwLogSizeInEntries`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L114) **return_statement** `return TRUE;`

### CInMemLogFile::GetLogSizeInBytes — [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L120-L123)

`inline DWORD CInMemLogFile::GetLogSizeInBytes(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L122) **return_statement** `return m_dwLogSizeInBytes;`

### CInMemLogFile::SetLogSizeInBytes — [L129–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L129-L133)

`inline BOOL CInMemLogFile::SetLogSizeInBytes(DWORD dwLogSizeInBytes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L131) **assignment_expression** `m_dwLogSizeInBytes = dwLogSizeInBytes`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L132) **return_statement** `return TRUE;`

### CInMemLogFile::GetFirstEntry — [L138–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L138-L141)

`inline CInMemLogFile::CLogEntry* CInMemLogFile::GetFirstEntry(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L140) **return_statement** `return m_pFirstEntry;`

### CInMemLogFile::GetLastEntry — [L146–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L146-L149)

`inline CInMemLogFile::CLogEntry* CInMemLogFile::GetLastEntry(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L148) **return_statement** `return m_pLastEntry;`

### CInMemLogFile::GetNumEntries — [L154–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L154-L157)

`inline DWORD CInMemLogFile::GetNumEntries(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L156) **return_statement** `return m_dwNumEntries;`

### CInMemLogFile::GetNumBytes — [L162–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L162-L165)

`inline DWORD CInMemLogFile::GetNumBytes(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L164) **return_statement** `return m_dwNumBytes;`

### CInMemLogFile::~CInMemLogFile — [L167–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L167-L170)

`inline CInMemLogFile::~CInMemLogFile(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L169) **call_expression** `FreeEntries()`

### CInMemLogFile::ClearEntries — [L175–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L175-L179)

`inline BOOL CInMemLogFile::ClearEntries(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L177) **call_expression** `FreeEntries()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L178) **return_statement** `return TRUE;`

### CInMemLogFile::Close — [L181–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L181-L183)

`inline void CInMemLogFile::Close(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`FreeEntries`](../../symbols/60.md#sym-608f113455d605aa213f15de0eb8aaf8529b1414): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L169), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L177)

## Lexical fallback (review macro or parser coverage)
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L51) `CLogEntry* m_pPrevEntry;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L53) `CLogEntry* m_pNextEntry;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L59) `CLogEntry* GetFirstEntry(void) const;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L61) `CLogEntry* GetLastEntry(void) const;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L63) `void AddToHead(CLogEntry* pLogEntry);`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L65) `void AddToTail(CLogEntry* pLogEntry);`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L94) `CLogEntry* m_pFirstEntry;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L96) `CLogEntry* m_pLastEntry;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L138) `inline CInMemLogFile::CLogEntry* CInMemLogFile::GetFirstEntry(void) const`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h#L146) `inline CInMemLogFile::CLogEntry* CInMemLogFile::GetLastEntry(void) const`
