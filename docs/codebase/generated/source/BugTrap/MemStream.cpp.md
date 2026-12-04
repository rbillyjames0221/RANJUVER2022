# RanSource/BugTrap/MemStream.cpp

Source: [RanSource/BugTrap/MemStream.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp)

- Encoding: `utf-8-sig`; lines: 244
- Parsed function definitions: 14; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L1) `StdAfx.h` — relative-casefold: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L16) `MemStream.h` — relative-exact: [RanSource/BugTrap/MemStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.h)

## Types, fields, declarations, enumerators and macros
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L19-L20) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L18) `#ifdef _DEBUG`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L19) `#define new DEBUG_NEW`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L20) `#endif`

## Function list
- [L25–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L25-L34) `CMemStream::CMemStream(const CMemStream& rMemStream)` → [`CMemStream`](../../symbols/cb.md#sym-cb6671b80ced721b184161f7f47b7f5a3e9f720e)
- [L40–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L40-L45) `CMemStream& CMemStream::operator=(const CMemStream& rMemStream)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L47–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L47-L51) `void CMemStream::InitBuffer(void)` → [`InitBuffer`](../../symbols/6f.md#sym-6f9e146e66ac7bd294d4e8bdfc8d5f39544ed9ba)
- [L56–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L56-L74) `void CMemStream::InitBuffer(int nSize)` → [`InitBuffer`](../../symbols/6f.md#sym-6f9e146e66ac7bd294d4e8bdfc8d5f39544ed9ba)
- [L79–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L79-L84) `void CMemStream::CopyData(const CMemStream& rMemStream)` → [`CopyData`](../../symbols/cb.md#sym-cbd3515637da2a89b9b5808f5dbd9ab00e3bbb4d)
- [L90–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L90-L107) `void CMemStream::EnsureSize(int nSize, bool bAdaptiveGrowth)` → [`EnsureSize`](../../symbols/69.md#sym-6986241b4944f2e467d7ec4b623c2be04d2a1430)
- [L114–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L114-L122) `int CMemStream::WriteBytes(const unsigned char* pBytes, int nCount)` → [`WriteBytes`](../../symbols/83.md#sym-8367f647e2932ccfff5f3ca944391b0430fadad9)
- [L129–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L129-L137) `int CMemStream::WriteByte(unsigned char bValue, int nCount)` → [`WriteByte`](../../symbols/49.md#sym-49e5dfd437195309bc8234a1bc98376f93470ae4)
- [L143–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L143-L150) `bool CMemStream::WriteByte(unsigned char bValue)` → [`WriteByte`](../../symbols/49.md#sym-49e5dfd437195309bc8234a1bc98376f93470ae4)
- [L156–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L156-L165) `int CMemStream::SetLength(int nLength)` → [`SetLength`](../../symbols/74.md#sym-7431964a68e6b6a3aac1d46224cbe891751dcb6d)
- [L171–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L171-L191) `void CMemStream::SetPositionPriv(int nOffset, int nStartFrom)` → [`SetPositionPriv`](../../symbols/62.md#sym-62324a04354ce5a2061f2d73b34a2bb65dba2aa3)
- [L198–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L198-L215) `int CMemStream::SetPosition(int nOffset, int nMoveMethod)` → [`SetPosition`](../../symbols/b4.md#sym-b4d50563d15bbabecc5a80b480ee8fd0952e3f83)
- [L221–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L221-L229) `bool CMemStream::ReadByte(unsigned char& bValue)` → [`ReadByte`](../../symbols/57.md#sym-57a817b8d8b9fd4833fe43ff06936c1f2e0b1551)
- [L236–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L236-L244) `int CMemStream::ReadBytes(unsigned char* arrBytes, int nCount)` → [`ReadBytes`](../../symbols/ee.md#sym-eef2aeb46a8521564c5332edad435f38d127aed9)

### CMemStream::CMemStream — [L25–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L25-L34)

`CMemStream::CMemStream(const CMemStream& rMemStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L27) **if_statement** `if (rMemStream.m_nPosition)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L29) **call_expression** `InitBuffer(rMemStream.m_nPosition)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L30) **call_expression** `CopyData(rMemStream)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L33) **call_expression** `InitBuffer()`

### CMemStream::operator= — [L40–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L40-L45)

`CMemStream& CMemStream::operator=(const CMemStream& rMemStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L42) **call_expression** `EnsureSize(rMemStream.m_nPosition, false)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L43) **call_expression** `CopyData(rMemStream)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L44) **return_statement** `return *this;`

### CMemStream::InitBuffer — [L47–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L47-L51)

`void CMemStream::InitBuffer(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L49) **assignment_expression** `m_pBuffer = NULL`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L50) **assignment_expression** `m_nLength = m_nPosition = 0`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L50) **assignment_expression** `m_nPosition = 0`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L50) **assignment_expression** `m_nSize = m_nLength = m_nPosition = 0`

### CMemStream::InitBuffer — [L56–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L56-L74)

`void CMemStream::InitBuffer(int nSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L58) **if_statement** `if (nSize)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L60) **assignment_expression** `m_nLength = m_nPosition = 0`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L60) **assignment_expression** `m_nPosition = 0`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L61) **assignment_expression** `m_pBuffer = new unsigned char[nSize]`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L61) **new_expression** `new unsigned char[nSize]`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L62) **if_statement** `if (m_pBuffer)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L64) **assignment_expression** `m_nSize = nSize`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L68) **assignment_expression** `m_nSize = 0`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L69) **call_expression** `RaiseException(STATUS_NO_MEMORY, 0, 0, NULL)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L73) **call_expression** `InitBuffer()`

### CMemStream::CopyData — [L79–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L79-L84)

`void CMemStream::CopyData(const CMemStream& rMemStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L81) **assignment_expression** `m_nPosition = rMemStream.m_nPosition`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L82) **assignment_expression** `m_nLength = rMemStream.m_nLength`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L83) **call_expression** `CopyMemory(m_pBuffer, rMemStream.m_pBuffer, m_nPosition)`

### CMemStream::EnsureSize — [L90–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L90-L107)

`void CMemStream::EnsureSize(int nSize, bool bAdaptiveGrowth)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L92) **binary_expression** `m_nSize < nSize`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L92) **if_statement** `if (m_nSize < nSize)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L94) **if_statement** `if (bAdaptiveGrowth)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L95) **assignment_expression** `nSize *= 2`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L96) **init_declarator** `* pBuffer = new unsigned char[nSize]`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L96) **new_expression** `new unsigned char[nSize]`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L97) **if_statement** `if (! pBuffer)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L97) **unary_expression** `! pBuffer`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L98) **call_expression** `RaiseException(STATUS_NO_MEMORY, 0, 0, NULL)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L99) **if_statement** `if (m_pBuffer)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L101) **call_expression** `CopyMemory(pBuffer, m_pBuffer, m_nPosition)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L102) **delete_expression** `delete[] m_pBuffer`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L104) **assignment_expression** `m_pBuffer = pBuffer`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L105) **assignment_expression** `m_nSize = nSize`

### CMemStream::WriteBytes — [L114–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L114-L122)

`int CMemStream::WriteBytes(const unsigned char* pBytes, int nCount)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L116) **binary_expression** `m_nPosition + nCount`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L116) **call_expression** `EnsureSize(m_nPosition + nCount, true)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L117) **binary_expression** `m_pBuffer + m_nPosition`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L117) **call_expression** `CopyMemory(m_pBuffer + m_nPosition, pBytes, nCount)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L118) **assignment_expression** `m_nPosition += nCount`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L119) **binary_expression** `m_nPosition > m_nLength`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L119) **if_statement** `if (m_nPosition > m_nLength)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L120) **assignment_expression** `m_nLength = m_nPosition`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L121) **return_statement** `return nCount;`

### CMemStream::WriteByte — [L129–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L129-L137)

`int CMemStream::WriteByte(unsigned char bValue, int nCount)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L131) **binary_expression** `m_nPosition + nCount`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L131) **call_expression** `EnsureSize(m_nPosition + nCount, true)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L132) **binary_expression** `m_pBuffer + m_nPosition`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L132) **call_expression** `FillMemory(m_pBuffer + m_nPosition, nCount, bValue)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L133) **assignment_expression** `m_nPosition += nCount`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L134) **binary_expression** `m_nPosition > m_nLength`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L134) **if_statement** `if (m_nPosition > m_nLength)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L135) **assignment_expression** `m_nLength = m_nPosition`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L136) **return_statement** `return nCount;`

### CMemStream::WriteByte — [L143–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L143-L150)

`bool CMemStream::WriteByte(unsigned char bValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L145) **binary_expression** `m_nPosition + 1`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L145) **call_expression** `EnsureSize(m_nPosition + 1, true)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L146) **assignment_expression** `m_pBuffer[m_nPosition++] = bValue`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L146) **update_expression** `m_nPosition++`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L147) **binary_expression** `m_nPosition > m_nLength`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L147) **if_statement** `if (m_nPosition > m_nLength)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L148) **assignment_expression** `m_nLength = m_nPosition`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L149) **return_statement** `return true;`

### CMemStream::SetLength — [L156–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L156-L165)

`int CMemStream::SetLength(int nLength)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L158) **call_expression** `EnsureSize(nLength, false)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L159) **binary_expression** `m_nLength < nLength`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L159) **if_statement** `if (m_nLength < nLength)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L160) **binary_expression** `m_pBuffer + m_nLength`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L160) **binary_expression** `nLength - m_nLength`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L160) **call_expression** `ZeroMemory(m_pBuffer + m_nLength, nLength - m_nLength)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L161) **assignment_expression** `m_nLength = nLength`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L162) **binary_expression** `m_nPosition > m_nLength`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L162) **if_statement** `if (m_nPosition > m_nLength)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L163) **assignment_expression** `m_nPosition = m_nLength`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L164) **return_statement** `return m_nLength;`

### CMemStream::SetPositionPriv — [L171–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L171-L191)

`void CMemStream::SetPositionPriv(int nOffset, int nStartFrom)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L173) **binary_expression** `nOffset < 0`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L173) **if_statement** `if (nOffset < 0)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L175) **binary_expression** `nStartFrom + nOffset`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L175) **init_declarator** `nNewPosition = nStartFrom + nOffset`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L176) **binary_expression** `nNewPosition < 0`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L176) **if_statement** `if (nNewPosition < 0)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L177) **assignment_expression** `m_nPosition = 0`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L179) **assignment_expression** `m_nPosition = nNewPosition`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L181) **binary_expression** `nOffset > 0`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L181) **if_statement** `if (nOffset > 0)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L183) **binary_expression** `nStartFrom + nOffset`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L183) **init_declarator** `nNewPosition = nStartFrom + nOffset`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L184) **binary_expression** `nNewPosition > m_nLength`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L184) **if_statement** `if (nNewPosition > m_nLength)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L185) **assignment_expression** `m_nPosition = m_nLength`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L187) **assignment_expression** `m_nPosition = nNewPosition`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L190) **assignment_expression** `m_nPosition = nStartFrom`

### CMemStream::SetPosition — [L198–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L198-L215)

`int CMemStream::SetPosition(int nOffset, int nMoveMethod)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L200) **switch_statement** `switch (nMoveMethod)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L202) **case_statement** `case FILE_BEGIN`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L203) **call_expression** `SetPositionPriv(nOffset, 0)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L204) **break_statement** `break;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L205) **case_statement** `case FILE_CURRENT`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L206) **call_expression** `SetPositionPriv(nOffset, m_nPosition)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L207) **break_statement** `break;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L208) **case_statement** `case FILE_END`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L209) **call_expression** `SetPositionPriv(nOffset, m_nLength)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L210) **break_statement** `break;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L211) **case_statement** `default`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L212) **return_statement** `return -1;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L214) **return_statement** `return m_nPosition;`

### CMemStream::ReadByte — [L221–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L221-L229)

`bool CMemStream::ReadByte(unsigned char& bValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L223) **binary_expression** `m_nPosition < m_nLength`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L223) **if_statement** `if (m_nPosition < m_nLength)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L225) **assignment_expression** `bValue = m_pBuffer[m_nPosition++]`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L225) **update_expression** `m_nPosition++`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L226) **return_statement** `return true;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L228) **return_statement** `return false;`

### CMemStream::ReadBytes — [L236–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L236-L244)

`int CMemStream::ReadBytes(unsigned char* arrBytes, int nCount)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L238) **binary_expression** `m_nLength - m_nPosition`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L238) **init_declarator** `nMaxBytes = m_nLength - m_nPosition`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L239) **binary_expression** `nMaxBytes < nCount`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L239) **if_statement** `if (nMaxBytes < nCount)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L240) **assignment_expression** `nCount = nMaxBytes`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L241) **binary_expression** `m_pBuffer + m_nPosition`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L241) **call_expression** `CopyMemory(arrBytes, m_pBuffer + m_nPosition, nCount)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L242) **assignment_expression** `m_nPosition += nCount`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L243) **return_statement** `return nCount;`

## Call-name cross-reference candidates
- [`CopyData`](../../symbols/cb.md#sym-cbd3515637da2a89b9b5808f5dbd9ab00e3bbb4d): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L30), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L43)
- [`CopyMemory`](../../symbols/45.md#sym-458e48cc43019301684cc6e67f10d703219d3d8f): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L83), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L101), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L117), [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L241)
- [`EnsureSize`](../../symbols/69.md#sym-6986241b4944f2e467d7ec4b623c2be04d2a1430): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L42), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L116), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L131), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L145), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L158)
- [`FillMemory`](../../symbols/53.md#sym-53ed680864c67395bed35fb1d9c612b5cb9d9ad0): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L132)
- [`InitBuffer`](../../symbols/6f.md#sym-6f9e146e66ac7bd294d4e8bdfc8d5f39544ed9ba): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L29), [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L33), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L73)
- [`RaiseException`](../../symbols/8d.md#sym-8d237c788a712bf40a7e8930f892877cafb8f39d): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L69), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L98)
- [`SetPositionPriv`](../../symbols/62.md#sym-62324a04354ce5a2061f2d73b34a2bb65dba2aa3): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L203), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L206), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L209)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L160)

## Lexical fallback (review macro or parser coverage)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L32) `else`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L66) `else`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L72) `else`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L114) `int CMemStream::WriteBytes(const unsigned char* pBytes, int nCount)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L178) `else`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L186) `else`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L189) `else`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp#L236) `int CMemStream::ReadBytes(unsigned char* arrBytes, int nCount)`
