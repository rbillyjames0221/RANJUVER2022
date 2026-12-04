# RanSource/BugTrap/StrHolder.h

Source: [RanSource/BugTrap/StrHolder.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h)

- Encoding: `utf-8-sig`; lines: 333
- Parsed function definitions: 25; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L17) **class_specifier** `CStrStream`
- [L20–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L20-L106) **class_specifier** `CStrHolder`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L24) **declaration** `CStrHolder(void);`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L26) **declaration** `~CStrHolder(void);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L28) **declaration** `CStrHolder(PCSTR pszStrData);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L30) **declaration** `CStrHolder(PCWSTR pszStrData);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L32) **declaration** `CStrHolder(const CStrHolder& rStrHolder);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L34) **declaration** `CStrHolder(const CStrStream& rStrStream);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L36) **field_declaration** `CStrHolder& operator=(PCSTR pszStrData);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L38) **field_declaration** `CStrHolder& operator=(PCWSTR pszStrData);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L40) **field_declaration** `CStrHolder& operator=(const CStrHolder& rStrHolder);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L42) **field_declaration** `CStrHolder& operator=(const CStrStream& rStrStream);`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L44) **declaration** `operator PCTSTR(void) const;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L46) **field_declaration** `void Free(void);`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L48) **field_declaration** `int GetLength(void) const;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L50) **field_declaration** `BOOL IsEmpty(void) const;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L52) **field_declaration** `TCHAR GetAt(int nPosition) const;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L54) **field_declaration** `TCHAR operator[](int nPosition) const;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L56) **declaration** `bool operator==(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L58) **declaration** `bool operator!=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L60) **declaration** `bool operator<(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L62) **declaration** `bool operator<=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L64) **declaration** `bool operator>(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L66) **declaration** `bool operator>=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2);`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L70) **field_declaration** `void Release(void);`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L72) **field_declaration** `void InitData(PCSTR pszStrData);`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L74) **field_declaration** `void InitData(PCWSTR pszStrData);`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L76) **field_declaration** `void InitData(const CStrHolder& rStrHolder);`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L78) **field_declaration** `void InitData(const CStrStream& rStrStream);`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L80) **field_declaration** `void CopyData(PCSTR pszStrData);`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L82) **field_declaration** `void CopyData(PCWSTR pszStrData);`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L84) **field_declaration** `void CopyData(const CStrHolder& rStrHolder);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L86) **field_declaration** `void CopyData(const CStrStream& rStrStream);`
- [L89–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L89-L100) **struct_specifier** `CStringData`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L92) **field_declaration** `int m_nUsageCount;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L94) **field_declaration** `int m_nLength;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L98) **field_declaration** `TCHAR m_szData[0];`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L103) **field_declaration** `CStringData* m_pData;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L105) **field_declaration** `static CStringData m_sdEmptyData;`

## Function list
- [L108–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L108-L111) `inline CStrHolder::CStrHolder(void)` → [`CStrHolder`](../../symbols/32.md#sym-3282215f471de88e3345a01c58610c431da0e145)
- [L113–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L113-L116) `inline CStrHolder::~CStrHolder(void)` → [`~CStrHolder`](../../symbols/89.md#sym-8922e1045fad9945fc808483ea228cd41a320551)
- [L121–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L121-L125) `inline CStrHolder::operator PCTSTR(void) const` → [`PCTSTR`](../../symbols/e3.md#sym-e3ea9ea46ff6924ea3a538dc90763ecf9b377c04)
- [L130–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L130-L134) `inline int CStrHolder::GetLength(void) const` → [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681)
- [L139–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L139-L143) `inline BOOL CStrHolder::IsEmpty(void) const` → [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873)
- [L148–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L148-L151) `inline CStrHolder::CStrHolder(PCSTR pszStrData)` → [`CStrHolder`](../../symbols/32.md#sym-3282215f471de88e3345a01c58610c431da0e145)
- [L156–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L156-L159) `inline CStrHolder::CStrHolder(PCWSTR pszStrData)` → [`CStrHolder`](../../symbols/32.md#sym-3282215f471de88e3345a01c58610c431da0e145)
- [L164–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L164-L167) `inline CStrHolder::CStrHolder(const CStrHolder& rStrHolder)` → [`CStrHolder`](../../symbols/32.md#sym-3282215f471de88e3345a01c58610c431da0e145)
- [L172–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L172-L175) `inline CStrHolder::CStrHolder(const CStrStream& rStrStream)` → [`CStrHolder`](../../symbols/32.md#sym-3282215f471de88e3345a01c58610c431da0e145)
- [L181–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L181-L185) `inline CStrHolder& CStrHolder::operator=(PCSTR pszStrData)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L191–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L191-L195) `inline CStrHolder& CStrHolder::operator=(PCWSTR pszStrData)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L201–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L201-L206) `inline CStrHolder& CStrHolder::operator=(const CStrHolder& rStrHolder)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L212–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L212-L216) `inline CStrHolder& CStrHolder::operator=(const CStrStream& rStrStream)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L218–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L218-L222) `inline void CStrHolder::Free(void)` → [`Free`](../../symbols/75.md#sym-75f527181b574f84568f33f67adc3b267a6fef9c)
- [L227–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L227-L231) `inline void CStrHolder::CopyData(PCSTR pszStrData)` → [`CopyData`](../../symbols/cb.md#sym-cbd3515637da2a89b9b5808f5dbd9ab00e3bbb4d)
- [L236–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L236-L240) `inline void CStrHolder::CopyData(PCWSTR pszStrData)` → [`CopyData`](../../symbols/cb.md#sym-cbd3515637da2a89b9b5808f5dbd9ab00e3bbb4d)
- [L245–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L245-L249) `inline void CStrHolder::CopyData(const CStrStream& rStrStream)` → [`CopyData`](../../symbols/cb.md#sym-cbd3515637da2a89b9b5808f5dbd9ab00e3bbb4d)
- [L255–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L255-L261) `inline TCHAR CStrHolder::GetAt(int nPosition) const` → [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a)
- [L267–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L267-L273) `inline TCHAR CStrHolder::operator[](int nPosition) const` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L280–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L280-L283) `inline bool operator==(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L290–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L290-L293) `inline bool operator!=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L300–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L300-L303) `inline bool operator<(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L310–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L310-L313) `inline bool operator<=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L320–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L320-L323) `inline bool operator>(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L330–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L330-L333) `inline bool operator>=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)

### CStrHolder::CStrHolder — [L108–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L108-L111)

`inline CStrHolder::CStrHolder(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L110) **assignment_expression** `m_pData = &m_sdEmptyData`

### CStrHolder::~CStrHolder — [L113–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L113-L116)

`inline CStrHolder::~CStrHolder(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L115) **call_expression** `Release()`

### PCTSTR — [L121–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L121-L125)

`inline CStrHolder::operator PCTSTR(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L123) **binary_expression** `m_pData != NULL`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L123) **call_expression** `_ASSERTE(m_pData != NULL)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L124) **return_statement** `return m_pData->m_szData;`

### CStrHolder::GetLength — [L130–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L130-L134)

`inline int CStrHolder::GetLength(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L132) **binary_expression** `m_pData != NULL`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L132) **call_expression** `_ASSERTE(m_pData != NULL)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L133) **return_statement** `return m_pData->m_nLength;`

### CStrHolder::IsEmpty — [L139–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L139-L143)

`inline BOOL CStrHolder::IsEmpty(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L141) **binary_expression** `m_pData != NULL`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L141) **call_expression** `_ASSERTE(m_pData != NULL)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L142) **binary_expression** `m_pData->m_nLength == 0`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L142) **return_statement** `return (m_pData->m_nLength == 0);`

### CStrHolder::CStrHolder — [L148–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L148-L151)

`inline CStrHolder::CStrHolder(PCSTR pszStrData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L150) **call_expression** `InitData(pszStrData)`

### CStrHolder::CStrHolder — [L156–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L156-L159)

`inline CStrHolder::CStrHolder(PCWSTR pszStrData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L158) **call_expression** `InitData(pszStrData)`

### CStrHolder::CStrHolder — [L164–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L164-L167)

`inline CStrHolder::CStrHolder(const CStrHolder& rStrHolder)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L166) **call_expression** `InitData(rStrHolder)`

### CStrHolder::CStrHolder — [L172–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L172-L175)

`inline CStrHolder::CStrHolder(const CStrStream& rStrStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L174) **call_expression** `InitData(rStrStream)`

### CStrHolder::operator= — [L181–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L181-L185)

`inline CStrHolder& CStrHolder::operator=(PCSTR pszStrData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L183) **call_expression** `CopyData(pszStrData)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L184) **return_statement** `return *this;`

### CStrHolder::operator= — [L191–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L191-L195)

`inline CStrHolder& CStrHolder::operator=(PCWSTR pszStrData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L193) **call_expression** `CopyData(pszStrData)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L194) **return_statement** `return *this;`

### CStrHolder::operator= — [L201–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L201-L206)

`inline CStrHolder& CStrHolder::operator=(const CStrHolder& rStrHolder)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L203) **binary_expression** `this != &rStrHolder`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L203) **if_statement** `if (this != &rStrHolder)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L204) **call_expression** `CopyData(rStrHolder)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L205) **return_statement** `return *this;`

### CStrHolder::operator= — [L212–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L212-L216)

`inline CStrHolder& CStrHolder::operator=(const CStrStream& rStrStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L214) **call_expression** `CopyData(rStrStream)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L215) **return_statement** `return *this;`

### CStrHolder::Free — [L218–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L218-L222)

`inline void CStrHolder::Free(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L220) **call_expression** `Release()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L221) **assignment_expression** `m_pData = &m_sdEmptyData`

### CStrHolder::CopyData — [L227–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L227-L231)

`inline void CStrHolder::CopyData(PCSTR pszStrData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L229) **call_expression** `Release()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L230) **call_expression** `InitData(pszStrData)`

### CStrHolder::CopyData — [L236–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L236-L240)

`inline void CStrHolder::CopyData(PCWSTR pszStrData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L238) **call_expression** `Release()`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L239) **call_expression** `InitData(pszStrData)`

### CStrHolder::CopyData — [L245–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L245-L249)

`inline void CStrHolder::CopyData(const CStrStream& rStrStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L247) **call_expression** `Release()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L248) **call_expression** `InitData(rStrStream)`

### CStrHolder::GetAt — [L255–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L255-L261)

`inline TCHAR CStrHolder::GetAt(int nPosition) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L257) **binary_expression** `nPosition < m_pData->m_nLength`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L257) **call_expression** `_ASSERTE(nPosition < m_pData->m_nLength)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L258) **binary_expression** `nPosition >= m_pData->m_nLength`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L258) **if_statement** `if (nPosition >= m_pData->m_nLength)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L259) **call_expression** `RaiseException(STATUS_ARRAY_BOUNDS_EXCEEDED, 0, 0, NULL)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L260) **return_statement** `return m_pData->m_szData[nPosition];`

### CStrHolder::operator[] — [L267–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L267-L273)

`inline TCHAR CStrHolder::operator[](int nPosition) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L269) **binary_expression** `nPosition < m_pData->m_nLength`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L269) **call_expression** `_ASSERTE(nPosition < m_pData->m_nLength)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L270) **binary_expression** `nPosition >= m_pData->m_nLength`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L270) **if_statement** `if (nPosition >= m_pData->m_nLength)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L271) **call_expression** `RaiseException(STATUS_ARRAY_BOUNDS_EXCEEDED, 0, 0, NULL)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L272) **return_statement** `return m_pData->m_szData[nPosition];`

### operator== — [L280–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L280-L283)

`inline bool operator==(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L282) **binary_expression** `_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData) == 0`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L282) **call_expression** `_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L282) **return_statement** `return (_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData) == 0);`

### operator!= — [L290–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L290-L293)

`inline bool operator!=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L292) **binary_expression** `_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData) != 0`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L292) **call_expression** `_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L292) **return_statement** `return (_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData) != 0);`

### operator< — [L300–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L300-L303)

`inline bool operator<(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L302) **binary_expression** `_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData) < 0`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L302) **call_expression** `_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L302) **return_statement** `return (_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData) < 0);`

### operator<= — [L310–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L310-L313)

`inline bool operator<=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L312) **binary_expression** `_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData) <= 0`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L312) **call_expression** `_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L312) **return_statement** `return (_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData) <= 0);`

### operator> — [L320–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L320-L323)

`inline bool operator>(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L322) **binary_expression** `_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData) > 0`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L322) **call_expression** `_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L322) **return_statement** `return (_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData) > 0);`

### operator>= — [L330–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L330-L333)

`inline bool operator>=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L332) **binary_expression** `_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData) >= 0`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L332) **call_expression** `_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L332) **return_statement** `return (_tcscmp(rStrHolder1.m_pData->m_szData, rStrHolder2.m_pData->m_szData) >= 0);`

## Call-name cross-reference candidates
- [`CopyData`](../../symbols/cb.md#sym-cbd3515637da2a89b9b5808f5dbd9ab00e3bbb4d): [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L183), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L193), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L204), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L214)
- [`InitData`](../../symbols/d3.md#sym-d367f3ed36a3c256af8c35605ca72bdefe91e45e): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L150), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L158), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L166), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L174), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L230), [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L239), [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L248)
- [`RaiseException`](../../symbols/8d.md#sym-8d237c788a712bf40a7e8930f892877cafb8f39d): [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L259), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L271)
- [`Release`](../../symbols/d4.md#sym-d41f56cea1ac933d25c57aebc6522e2b6c58eb87): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L115), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L220), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L229), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L238), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L247)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L123), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L132), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L141), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L257), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L269)
- [`_tcscmp`](../../symbols/c9.md#sym-c968051fc139e045cdcd14a3bf2692aa763bf6d7): [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L282), [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L292), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L302), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L312), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L322), [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L332)

## Lexical fallback (review macro or parser coverage)
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L56) `friend bool operator==(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L58) `friend bool operator!=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L62) `friend bool operator<=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L66) `friend bool operator>=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2);`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L103) `CStringData* m_pData;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L280) `inline bool operator==(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L290) `inline bool operator!=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L310) `inline bool operator<=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h#L330) `inline bool operator>=(const CStrHolder& rStrHolder1, const CStrHolder& rStrHolder2)`
