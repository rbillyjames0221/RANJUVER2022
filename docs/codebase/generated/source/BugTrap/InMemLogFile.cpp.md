# RanSource/BugTrap/InMemLogFile.cpp

Source: [RanSource/BugTrap/InMemLogFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp)

- Encoding: `utf-8-sig`; lines: 139
- Parsed function definitions: 8; syntax errors: 3
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L16) `InMemLogFile.h` — relative-exact: [RanSource/BugTrap/InMemLogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h)

## Types, fields, declarations, enumerators and macros
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L19-L20) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L18) `#ifdef _DEBUG`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L19) `#define new DEBUG_NEW`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L20) `#endif`

## Function list
- [L25–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L25-L34) `CInMemLogFile::CInMemLogFile(DWORD dwInitialLogSizeInBytes)` → [`CInMemLogFile`](../../symbols/93.md#sym-931433720db62e7f258214bec89e7536f7f9a5b5)
- [L39–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L39-L52) `void CInMemLogFile::AddToHead(CLogEntry* pLogEntry)` → [`AddToHead`](../../symbols/39.md#sym-3944454f30422c2ecff8299ce21427626eed5487)
- [L57–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L57-L70) `void CInMemLogFile::AddToTail(CLogEntry* pLogEntry)` → [`AddToTail`](../../symbols/d9.md#sym-d96c9a2b9f7bb292c0dd9ec0eec54a9c77d65475)
- [L72–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L72-L84) `void CInMemLogFile::DeleteHead(void)` → [`DeleteHead`](../../symbols/32.md#sym-32c0be9bd9a8e3ecd1e453bf5e44a0d5cd0395d2)
- [L86–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L86-L98) `void CInMemLogFile::DeleteTail(void)` → [`DeleteTail`](../../symbols/77.md#sym-775365addf6203e132e3aa2eef1b5ce50ef2227d)
- [L100–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L100-L112) `void CInMemLogFile::FreeHead(void)` → [`FreeHead`](../../symbols/2c.md#sym-2c643f1f60e725e331a70a5b138138ed29c2e921)
- [L114–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L114-L126) `void CInMemLogFile::FreeTail(void)` → [`FreeTail`](../../symbols/04.md#sym-04c320f2675dc87b510a7b7b3cb5cb5b00bb0941)
- [L128–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L128-L139) `void CInMemLogFile::FreeEntries(void)` → [`FreeEntries`](../../symbols/60.md#sym-608f113455d605aa213f15de0eb8aaf8529b1414)

### CInMemLogFile::CInMemLogFile — [L25–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L25-L34)

`CInMemLogFile::CInMemLogFile(DWORD dwInitialLogSizeInBytes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L27) **assignment_expression** `m_dwLogSizeInEntries = MAXDWORD`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L28) **assignment_expression** `m_dwLogSizeInBytes = MAXDWORD`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L29) **assignment_expression** `m_dwNumEntries = 0`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L30) **assignment_expression** `m_dwInitialLogSizeInBytes = dwInitialLogSizeInBytes`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L31) **assignment_expression** `m_dwNumBytes = dwInitialLogSizeInBytes`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L32) **assignment_expression** `m_pFirstEntry = NULL`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L33) **assignment_expression** `m_pLastEntry = NULL`

### CInMemLogFile::AddToHead — [L39–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L39-L52)

`void CInMemLogFile::AddToHead(CLogEntry* pLogEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L41) **binary_expression** `pLogEntry != NULL`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L41) **call_expression** `_ASSERTE(pLogEntry != NULL)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L42) **assignment_expression** `pLogEntry->m_pPrevEntry = NULL`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L43) **assignment_expression** `pLogEntry->m_pNextEntry = m_pFirstEntry`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L44) **if_statement** `if (m_pFirstEntry)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L45) **assignment_expression** `m_pFirstEntry->m_pPrevEntry = pLogEntry`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L47) **assignment_expression** `m_pLastEntry = pLogEntry`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L48) **assignment_expression** `m_pFirstEntry = pLogEntry`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L49) **assignment_expression** `m_dwNumBytes += pLogEntry->m_dwSize`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L50) **update_expression** `++m_dwNumEntries`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L51) **call_expression** `FreeTail()`

### CInMemLogFile::AddToTail — [L57–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L57-L70)

`void CInMemLogFile::AddToTail(CLogEntry* pLogEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L59) **binary_expression** `pLogEntry != NULL`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L59) **call_expression** `_ASSERTE(pLogEntry != NULL)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L60) **assignment_expression** `pLogEntry->m_pPrevEntry = m_pLastEntry`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L61) **assignment_expression** `pLogEntry->m_pNextEntry = NULL`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L62) **if_statement** `if (m_pLastEntry)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L63) **assignment_expression** `m_pLastEntry->m_pNextEntry = pLogEntry`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L65) **assignment_expression** `m_pFirstEntry = pLogEntry`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L66) **assignment_expression** `m_pLastEntry = pLogEntry`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L67) **assignment_expression** `m_dwNumBytes += pLogEntry->m_dwSize`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L68) **update_expression** `++m_dwNumEntries`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L69) **call_expression** `FreeHead()`

### CInMemLogFile::DeleteHead — [L72–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L72-L84)

`void CInMemLogFile::DeleteHead(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L74) **binary_expression** `m_pFirstEntry != NULL`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L74) **call_expression** `_ASSERTE(m_pFirstEntry != NULL)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L75) **init_declarator** `* pLogEntry = m_pFirstEntry`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L76) **assignment_expression** `m_pFirstEntry = pLogEntry->m_pNextEntry`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L77) **if_statement** `if (m_pFirstEntry)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L78) **assignment_expression** `m_pFirstEntry->m_pPrevEntry = NULL`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L80) **assignment_expression** `m_pLastEntry = NULL`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L81) **assignment_expression** `m_dwNumBytes -= pLogEntry->m_dwSize`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L82) **update_expression** `--m_dwNumEntries`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L83) **delete_expression** `delete[] (PBYTE)pLogEntry`

### CInMemLogFile::DeleteTail — [L86–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L86-L98)

`void CInMemLogFile::DeleteTail(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L88) **binary_expression** `m_pLastEntry != NULL`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L88) **call_expression** `_ASSERTE(m_pLastEntry != NULL)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L89) **init_declarator** `* pLogEntry = m_pLastEntry`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L90) **assignment_expression** `m_pLastEntry = pLogEntry->m_pPrevEntry`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L91) **if_statement** `if (m_pLastEntry)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L92) **assignment_expression** `m_pLastEntry->m_pNextEntry = NULL`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L94) **assignment_expression** `m_pFirstEntry = NULL`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L95) **assignment_expression** `m_dwNumBytes -= pLogEntry->m_dwSize`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L96) **update_expression** `--m_dwNumEntries`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L97) **delete_expression** `delete[] (PBYTE)pLogEntry`

### CInMemLogFile::FreeHead — [L100–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L100-L112)

`void CInMemLogFile::FreeHead(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L102) **binary_expression** `m_dwLogSizeInEntries != MAXDWORD`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L102) **if_statement** `if (m_dwLogSizeInEntries != MAXDWORD)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L104) **binary_expression** `m_dwNumEntries > 0`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L104) **binary_expression** `m_dwNumEntries > m_dwLogSizeInEntries`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L104) **binary_expression** `m_dwNumEntries > m_dwLogSizeInEntries && m_dwNumEntries > 0`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L104) **while_statement** `while (m_dwNumEntries > m_dwLogSizeInEntries && m_dwNumEntries > 0)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L105) **call_expression** `DeleteHead()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L107) **binary_expression** `m_dwLogSizeInBytes != MAXDWORD`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L107) **if_statement** `if (m_dwLogSizeInBytes != MAXDWORD)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L109) **binary_expression** `m_dwNumBytes > m_dwLogSizeInBytes`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L109) **binary_expression** `m_dwNumBytes > m_dwLogSizeInBytes && m_dwNumEntries > 0`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L109) **binary_expression** `m_dwNumEntries > 0`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L109) **while_statement** `while (m_dwNumBytes > m_dwLogSizeInBytes && m_dwNumEntries > 0)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L110) **call_expression** `DeleteHead()`

### CInMemLogFile::FreeTail — [L114–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L114-L126)

`void CInMemLogFile::FreeTail(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L116) **binary_expression** `m_dwLogSizeInEntries != MAXDWORD`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L116) **if_statement** `if (m_dwLogSizeInEntries != MAXDWORD)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L118) **binary_expression** `m_dwNumEntries > 0`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L118) **binary_expression** `m_dwNumEntries > m_dwLogSizeInEntries`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L118) **binary_expression** `m_dwNumEntries > m_dwLogSizeInEntries && m_dwNumEntries > 0`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L118) **while_statement** `while (m_dwNumEntries > m_dwLogSizeInEntries && m_dwNumEntries > 0)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L119) **call_expression** `DeleteTail()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L121) **binary_expression** `m_dwLogSizeInBytes != MAXDWORD`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L121) **if_statement** `if (m_dwLogSizeInBytes != MAXDWORD)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L123) **binary_expression** `m_dwNumBytes > m_dwLogSizeInBytes`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L123) **binary_expression** `m_dwNumBytes > m_dwLogSizeInBytes && m_dwNumEntries > 0`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L123) **binary_expression** `m_dwNumEntries > 0`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L123) **while_statement** `while (m_dwNumBytes > m_dwLogSizeInBytes && m_dwNumEntries > 0)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L124) **call_expression** `DeleteTail()`

### CInMemLogFile::FreeEntries — [L128–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L128-L139)

`void CInMemLogFile::FreeEntries(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L130) **while_statement** `while (m_pFirstEntry)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L132) **init_declarator** `* pNextEntry = m_pFirstEntry->m_pNextEntry`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L133) **delete_expression** `delete[] (PBYTE)m_pFirstEntry`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L134) **assignment_expression** `m_pFirstEntry = pNextEntry`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L136) **assignment_expression** `m_pLastEntry = NULL`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L137) **assignment_expression** `m_dwNumEntries = 0`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L138) **assignment_expression** `m_dwNumBytes = m_dwInitialLogSizeInBytes`

## Call-name cross-reference candidates
- [`DeleteHead`](../../symbols/32.md#sym-32c0be9bd9a8e3ecd1e453bf5e44a0d5cd0395d2): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L105), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L110)
- [`DeleteTail`](../../symbols/77.md#sym-775365addf6203e132e3aa2eef1b5ce50ef2227d): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L119), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L124)
- [`FreeHead`](../../symbols/2c.md#sym-2c643f1f60e725e331a70a5b138138ed29c2e921): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L69)
- [`FreeTail`](../../symbols/04.md#sym-04c320f2675dc87b510a7b7b3cb5cb5b00bb0941): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L51)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L41), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L59), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L74), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L88)

## Lexical fallback (review macro or parser coverage)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L39) `void CInMemLogFile::AddToHead(CLogEntry* pLogEntry)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L46) `else`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L57) `void CInMemLogFile::AddToTail(CLogEntry* pLogEntry)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L64) `else`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L79) `else`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L93) `else`

## Parser issue locations
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L83) ERROR
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L97) ERROR
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp#L133) ERROR
