# RanSource/BugTrap/XmlLogFile.h

Source: [RanSource/BugTrap/XmlLogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h)

- Encoding: `utf-8-sig`; lines: 191
- Parsed function definitions: 22; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L16) `InMemLogFile.h` — relative-exact: [RanSource/BugTrap/InMemLogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h)

## Types, fields, declarations, enumerators and macros
- [L22–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L22-L176) **class_specifier** `CXmlLogFile`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L26) **declaration** `CXmlLogFile(void);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L28) **field_declaration** `virtual BOOL LoadEntries(void);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L30) **field_declaration** `virtual BOOL SaveEntries(BOOL bCrash);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L32) **field_declaration** `virtual BOOL WriteLogEntry(BUGTRAP_LOGLEVEL eLogLevel, ENTRY_MODE eEntryMode, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszEntry);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L36) **declaration** `CXmlLogFile(const CXmlLogFile& rLogFile);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L38) **field_declaration** `CXmlLogFile& operator=(const CXmlLogFile& rLogFile);`
- [L41–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L41-L48) **struct_specifier** `CXmlLogEntry`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L46) **field_declaration** `TCHAR m_pchData[0];`
- [L51–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L51-L75) **class_specifier** `CBaseLogRecord`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L56) **field_declaration** `virtual void Reset(void) = 0;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L58) **field_declaration** `virtual void SetLogLevel(PCTSTR pszLogLevel) = 0;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L60) **field_declaration** `virtual PCTSTR GetLogLevel(void) const = 0;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L62) **field_declaration** `virtual DWORD GetLogLevelLength(void) const = 0;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L64) **field_declaration** `virtual void SetTimeStatistics(PCTSTR pszTimeStatistics) = 0;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L66) **field_declaration** `virtual PCTSTR GetTimeStatistics(void) const = 0;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L68) **field_declaration** `virtual DWORD GetTimeStatisticsLength(void) const = 0;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L70) **field_declaration** `virtual void SetEntryText(PCTSTR pszEntryText) = 0;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L72) **field_declaration** `virtual PCTSTR GetEntryText(void) const = 0;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L74) **field_declaration** `virtual DWORD GetEntryTextLength(void) const = 0;`
- [L78–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L78-L120) **class_specifier** `CStrLogRecord`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L82) **declaration** `CStrLogRecord(void);`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L84) **field_declaration** `virtual void Reset(void);`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L115) **field_declaration** `CStrStream m_strLogLevel;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L117) **field_declaration** `CStrStream m_strTimeStatistics;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L119) **field_declaration** `CStrStream m_strEntryText;`
- [L123–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L123-L166) **class_specifier** `CPtrLogRecord`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L130) **field_declaration** `virtual void Reset(void);`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L161) **field_declaration** `PCTSTR m_pszLogLevel;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L163) **field_declaration** `PCTSTR m_pszTimeStatistics;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L165) **field_declaration** `PCTSTR m_pszEntryText;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L169) **field_declaration** `virtual PCTSTR GetLogFileExtension(void) const;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L171) **field_declaration** `CXmlLogEntry* AllocLogEntry(const CBaseLogRecord& rLogRecord);`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L173) **field_declaration** `BOOL AddToHead(const CBaseLogRecord& rLogRecord);`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L175) **field_declaration** `BOOL AddToTail(const CBaseLogRecord& rLogRecord);`

## Function list
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L54) `virtual ~CBaseLogRecord(void)` → [`~CBaseLogRecord`](../../symbols/25.md#sym-258d88e44476774d1ca040c9c4fff5833af53508)
- [L86–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L86-L87) `virtual void SetLogLevel(PCTSTR pszLogLevel)` → [`SetLogLevel`](../../symbols/fb.md#sym-fb4fa2e84b566bb426940690d281607f63a898ed)
- [L89–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L89-L90) `virtual PCTSTR GetLogLevel(void) const` → [`GetLogLevel`](../../symbols/c6.md#sym-c686c72c88e93fdf3bd56024576c363dcc6e8664)
- [L92–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L92-L93) `virtual DWORD GetLogLevelLength(void) const` → [`GetLogLevelLength`](../../symbols/00.md#sym-00c623a7198f633a2a5db6ebce7b88a7e82271d4)
- [L95–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L95-L96) `virtual void SetTimeStatistics(PCTSTR pszTimeStatistics)` → [`SetTimeStatistics`](../../symbols/1f.md#sym-1f92f729a0fe4e9813578f45a186a9bd38338246)
- [L98–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L98-L99) `virtual PCTSTR GetTimeStatistics(void) const` → [`GetTimeStatistics`](../../symbols/ea.md#sym-ea3309e19545872f9ea982c8697da1183b08906b)
- [L101–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L101-L102) `virtual DWORD GetTimeStatisticsLength(void) const` → [`GetTimeStatisticsLength`](../../symbols/fc.md#sym-fc3634fc0961fc84ae9daa8f3048216384b92729)
- [L104–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L104-L105) `virtual void SetEntryText(PCTSTR pszEntryText)` → [`SetEntryText`](../../symbols/88.md#sym-882b6f7a90148115f2abbfedef37549a388ca2dd)
- [L107–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L107-L108) `virtual PCTSTR GetEntryText(void) const` → [`GetEntryText`](../../symbols/75.md#sym-75ddb6010414551f75b55b668512fef482b6330e)
- [L110–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L110-L111) `virtual DWORD GetEntryTextLength(void) const` → [`GetEntryTextLength`](../../symbols/c7.md#sym-c7d41cb3554c2366b1c0d8f5f208cc0d57cdd2da)
- [L127–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L127-L128) `CPtrLogRecord(void)` → [`CPtrLogRecord`](../../symbols/6b.md#sym-6b84390c701883c2b4c17d033f39e0efaa880e93)
- [L132–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L132-L133) `virtual void SetLogLevel(PCTSTR pszLogLevel)` → [`SetLogLevel`](../../symbols/fb.md#sym-fb4fa2e84b566bb426940690d281607f63a898ed)
- [L135–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L135-L136) `virtual PCTSTR GetLogLevel(void) const` → [`GetLogLevel`](../../symbols/c6.md#sym-c686c72c88e93fdf3bd56024576c363dcc6e8664)
- [L138–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L138-L139) `virtual DWORD GetLogLevelLength(void) const` → [`GetLogLevelLength`](../../symbols/00.md#sym-00c623a7198f633a2a5db6ebce7b88a7e82271d4)
- [L141–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L141-L142) `virtual void SetTimeStatistics(PCTSTR pszTimeStatistics)` → [`SetTimeStatistics`](../../symbols/1f.md#sym-1f92f729a0fe4e9813578f45a186a9bd38338246)
- [L144–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L144-L145) `virtual PCTSTR GetTimeStatistics(void) const` → [`GetTimeStatistics`](../../symbols/ea.md#sym-ea3309e19545872f9ea982c8697da1183b08906b)
- [L147–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L147-L148) `virtual DWORD GetTimeStatisticsLength(void) const` → [`GetTimeStatisticsLength`](../../symbols/fc.md#sym-fc3634fc0961fc84ae9daa8f3048216384b92729)
- [L150–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L150-L151) `virtual void SetEntryText(PCTSTR pszEntryText)` → [`SetEntryText`](../../symbols/88.md#sym-882b6f7a90148115f2abbfedef37549a388ca2dd)
- [L153–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L153-L154) `virtual PCTSTR GetEntryText(void) const` → [`GetEntryText`](../../symbols/75.md#sym-75ddb6010414551f75b55b668512fef482b6330e)
- [L156–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L156-L157) `virtual DWORD GetEntryTextLength(void) const` → [`GetEntryTextLength`](../../symbols/c7.md#sym-c7d41cb3554c2366b1c0d8f5f208cc0d57cdd2da)
- [L178–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L178-L183) `inline CXmlLogFile::CXmlLogFile(void) : CInMemLogFile(sizeof("<string>" "<string>" "<string>") - 1)` → [`CXmlLogFile`](../../symbols/bb.md#sym-bbd37f0650e6d833778db2ad5f3dcbeb28e138a8)
- [L188–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L188-L191) `inline PCTSTR CXmlLogFile::GetLogFileExtension(void) const` → [`GetLogFileExtension`](../../symbols/4c.md#sym-4cdee36abb7fa7862fa114029fded43f7d714635)

### ~CBaseLogRecord — [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L54)

`virtual ~CBaseLogRecord(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SetLogLevel — [L86–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L86-L87)

`virtual void SetLogLevel(PCTSTR pszLogLevel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L87) **assignment_expression** `m_strLogLevel = pszLogLevel`

### GetLogLevel — [L89–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L89-L90)

`virtual PCTSTR GetLogLevel(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L90) **return_statement** `return m_strLogLevel;`

### GetLogLevelLength — [L92–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L92-L93)

`virtual DWORD GetLogLevelLength(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L93) **call_expression** `m_strLogLevel.GetLength()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L93) **cast_expression** `(DWORD)m_strLogLevel.GetLength()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L93) **return_statement** `return (DWORD)m_strLogLevel.GetLength();`

### SetTimeStatistics — [L95–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L95-L96)

`virtual void SetTimeStatistics(PCTSTR pszTimeStatistics)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L96) **assignment_expression** `m_strTimeStatistics = pszTimeStatistics`

### GetTimeStatistics — [L98–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L98-L99)

`virtual PCTSTR GetTimeStatistics(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L99) **return_statement** `return m_strTimeStatistics;`

### GetTimeStatisticsLength — [L101–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L101-L102)

`virtual DWORD GetTimeStatisticsLength(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L102) **call_expression** `m_strTimeStatistics.GetLength()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L102) **cast_expression** `(DWORD)m_strTimeStatistics.GetLength()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L102) **return_statement** `return (DWORD)m_strTimeStatistics.GetLength();`

### SetEntryText — [L104–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L104-L105)

`virtual void SetEntryText(PCTSTR pszEntryText)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L105) **assignment_expression** `m_strEntryText = pszEntryText`

### GetEntryText — [L107–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L107-L108)

`virtual PCTSTR GetEntryText(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L108) **return_statement** `return m_strEntryText;`

### GetEntryTextLength — [L110–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L110-L111)

`virtual DWORD GetEntryTextLength(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L111) **call_expression** `m_strEntryText.GetLength()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L111) **cast_expression** `(DWORD)m_strEntryText.GetLength()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L111) **return_statement** `return (DWORD)m_strEntryText.GetLength();`

### CPtrLogRecord — [L127–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L127-L128)

`CPtrLogRecord(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L128) **call_expression** `CPtrLogRecord::Reset()`

### SetLogLevel — [L132–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L132-L133)

`virtual void SetLogLevel(PCTSTR pszLogLevel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L133) **assignment_expression** `m_pszLogLevel = pszLogLevel`

### GetLogLevel — [L135–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L135-L136)

`virtual PCTSTR GetLogLevel(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L136) **return_statement** `return m_pszLogLevel;`

### GetLogLevelLength — [L138–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L138-L139)

`virtual DWORD GetLogLevelLength(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L139) **call_expression** `_tcslen(m_pszLogLevel)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L139) **cast_expression** `(DWORD)_tcslen(m_pszLogLevel)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L139) **return_statement** `return (DWORD)_tcslen(m_pszLogLevel);`

### SetTimeStatistics — [L141–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L141-L142)

`virtual void SetTimeStatistics(PCTSTR pszTimeStatistics)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L142) **assignment_expression** `m_pszTimeStatistics = pszTimeStatistics`

### GetTimeStatistics — [L144–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L144-L145)

`virtual PCTSTR GetTimeStatistics(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L145) **return_statement** `return m_pszTimeStatistics;`

### GetTimeStatisticsLength — [L147–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L147-L148)

`virtual DWORD GetTimeStatisticsLength(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L148) **call_expression** `_tcslen(m_pszTimeStatistics)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L148) **cast_expression** `(DWORD)_tcslen(m_pszTimeStatistics)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L148) **return_statement** `return (DWORD)_tcslen(m_pszTimeStatistics);`

### SetEntryText — [L150–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L150-L151)

`virtual void SetEntryText(PCTSTR pszEntryText)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L151) **assignment_expression** `m_pszEntryText = pszEntryText`

### GetEntryText — [L153–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L153-L154)

`virtual PCTSTR GetEntryText(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L154) **return_statement** `return m_pszEntryText;`

### GetEntryTextLength — [L156–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L156-L157)

`virtual DWORD GetEntryTextLength(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L157) **call_expression** `_tcslen(m_pszEntryText)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L157) **cast_expression** `(DWORD)_tcslen(m_pszEntryText)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L157) **return_statement** `return (DWORD)_tcslen(m_pszEntryText);`

### CXmlLogFile::CXmlLogFile — [L178–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L178-L183)

`inline CXmlLogFile::CXmlLogFile(void) : CInMemLogFile(sizeof("<string>" "<string>" "<string>") - 1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L179-L181) **binary_expression** `sizeof("<string>" "<string>" "<string>") - 1`
- [L179–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L179-L181) **sizeof_expression** `sizeof("<string>" "<string>" "<string>")`

### CXmlLogFile::GetLogFileExtension — [L188–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L188-L191)

`inline PCTSTR CXmlLogFile::GetLogFileExtension(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L190) **call_expression** `_T("<string>")`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L190) **return_statement** `return _T("<string>");`

## Call-name cross-reference candidates
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L93), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L102), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L111)
- [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L128)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L190)
- [`_tcslen`](../../symbols/34.md#sym-34a2517e6dd24e3885de3a7ea3e52c73651e95ab): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L139), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L148), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L157)

## Lexical fallback (review macro or parser coverage)
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L56) `virtual void Reset(void) = 0;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L58) `virtual void SetLogLevel(PCTSTR pszLogLevel) = 0;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L60) `virtual PCTSTR GetLogLevel(void) const = 0;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L62) `virtual DWORD GetLogLevelLength(void) const = 0;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L64) `virtual void SetTimeStatistics(PCTSTR pszTimeStatistics) = 0;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L66) `virtual PCTSTR GetTimeStatistics(void) const = 0;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L68) `virtual DWORD GetTimeStatisticsLength(void) const = 0;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L70) `virtual void SetEntryText(PCTSTR pszEntryText) = 0;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L72) `virtual PCTSTR GetEntryText(void) const = 0;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L74) `virtual DWORD GetEntryTextLength(void) const = 0;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h#L171) `CXmlLogEntry* AllocLogEntry(const CBaseLogRecord& rLogRecord);`
