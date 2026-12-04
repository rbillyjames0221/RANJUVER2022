# RanSource/BugTrap/LogLink.h

Source: [RanSource/BugTrap/LogLink.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h)

- Encoding: `utf-8-sig`; lines: 193
- Parsed function definitions: 16; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L16) `BugTrap.h` — relative-exact: [RanSource/BugTrap/BugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L18) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)

## Types, fields, declarations, enumerators and macros
- [L21–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L21-L46) **class_specifier** `CLogLink`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L25) **declaration** `CLogLink(void);`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L27) **declaration** `CLogLink(PCTSTR pszLogFileName);`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L29) **declaration** `virtual ~CLogLink(void);`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L31) **field_declaration** `virtual BUGTRAP_LOGTYPE GetLogType(void) const;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L33) **field_declaration** `virtual void SaveEntries(bool bCrash);`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L35) **field_declaration** `PCTSTR GetLogFileName(void) const;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L37) **field_declaration** `void SetLogFileName(PCTSTR pszLogFileName);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L39) **declaration** `bool operator==(const CLogLink& rLogLink1, const CLogLink& rLogLink2);`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L41) **declaration** `bool operator!=(const CLogLink& rLogLink1, const CLogLink& rLogLink2);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L45) **field_declaration** `TCHAR m_szLogFileName[MAX_PATH];`
- [L97–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L97-L118) **class_specifier** `CRegLink`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L101) **declaration** `CRegLink(void);`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L103) **declaration** `CRegLink(PCTSTR pszLogFileName);`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L105) **declaration** `CRegLink(PCTSTR pszLogFileName, PCTSTR pszRegKey);`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L107) **field_declaration** `virtual BUGTRAP_LOGTYPE GetLogType(void) const;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L109) **field_declaration** `virtual void SaveEntries(bool bCrash);`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L111) **field_declaration** `PCTSTR GetRegKey(void) const;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L113) **field_declaration** `void SetRegKey(PCTSTR pszRegKey);`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L117) **field_declaration** `TCHAR m_szRegKey[MAX_PATH];`

## Function list
- [L48–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L48-L51) `inline CLogLink::CLogLink(void)` → [`CLogLink`](../../symbols/39.md#sym-39d7dbaaf48241e85caa2cab6bc1fd7dbcd6c762)
- [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L56-L59) `inline CLogLink::CLogLink(PCTSTR pszLogFileName)` → [`CLogLink`](../../symbols/39.md#sym-39d7dbaaf48241e85caa2cab6bc1fd7dbcd6c762)
- [L61–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L61-L63) `inline CLogLink::~CLogLink(void)` → [`~CLogLink`](../../symbols/59.md#sym-59704d08b3011f7cc29134fa82d72b3ce741e3dd)
- [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L68-L71) `inline PCTSTR CLogLink::GetLogFileName(void) const` → [`GetLogFileName`](../../symbols/8f.md#sym-8f7acdfcd302c6b557af711407d7c093df179cd9)
- [L76–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L76-L79) `inline void CLogLink::SetLogFileName(PCTSTR pszLogFileName)` → [`SetLogFileName`](../../symbols/49.md#sym-498733b628f6927262c4604636d3042214dbe9c4)
- [L84–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L84-L87) `inline BUGTRAP_LOGTYPE CLogLink::GetLogType(void) const` → [`GetLogType`](../../symbols/b4.md#sym-b4209165e642fb23a80dc410a827677fc9b73a8a)
- [L92–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L92-L94) `inline void CLogLink::SaveEntries(bool /*bCrash*/)` → [`SaveEntries`](../../symbols/f9.md#sym-f9f20c0dae866acddeddea408f94d64d5b420ee1)
- [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L120-L123) `inline CRegLink::CRegLink(void)` → [`CRegLink`](../../symbols/34.md#sym-34f92c755517f159260820400782bccadd53cb2a)
- [L128–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L128-L131) `inline CRegLink::CRegLink(PCTSTR pszLogFileName) : CLogLink(pszLogFileName)` → [`CRegLink`](../../symbols/34.md#sym-34f92c755517f159260820400782bccadd53cb2a)
- [L137–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L137-L140) `inline CRegLink::CRegLink(PCTSTR pszLogFileName, PCTSTR pszRegKey) : CLogLink(pszLogFileName)` → [`CRegLink`](../../symbols/34.md#sym-34f92c755517f159260820400782bccadd53cb2a)
- [L145–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L145-L148) `inline BUGTRAP_LOGTYPE CRegLink::GetLogType(void) const` → [`GetLogType`](../../symbols/b4.md#sym-b4209165e642fb23a80dc410a827677fc9b73a8a)
- [L153–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L153-L157) `inline void CRegLink::SaveEntries(bool bCrash)` → [`SaveEntries`](../../symbols/f9.md#sym-f9f20c0dae866acddeddea408f94d64d5b420ee1)
- [L162–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L162-L165) `inline void CRegLink::SetRegKey(PCTSTR pszRegKey)` → [`SetRegKey`](../../symbols/8e.md#sym-8ef659e3d4e0ad50189d2a0d6bd496d53cafaa40)
- [L170–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L170-L173) `inline PCTSTR CRegLink::GetRegKey(void) const` → [`GetRegKey`](../../symbols/e0.md#sym-e06607349e16b1e54836d5f83a3003659fea4635)
- [L180–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L180-L183) `inline bool operator==(const CLogLink& rLogLink1, const CLogLink& rLogLink2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L190–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L190-L193) `inline bool operator!=(const CLogLink& rLogLink1, const CLogLink& rLogLink2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)

### CLogLink::CLogLink — [L48–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L48-L51)

`inline CLogLink::CLogLink(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L50) **assignment_expression** `*m_szLogFileName = _T("<string>")`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L50) **call_expression** `_T("<string>")`

### CLogLink::CLogLink — [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L56-L59)

`inline CLogLink::CLogLink(PCTSTR pszLogFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L58) **call_expression** `GetCompleteLogFileName(m_szLogFileName, pszLogFileName, NULL)`

### CLogLink::~CLogLink — [L61–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L61-L63)

`inline CLogLink::~CLogLink(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CLogLink::GetLogFileName — [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L68-L71)

`inline PCTSTR CLogLink::GetLogFileName(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L70) **return_statement** `return m_szLogFileName;`

### CLogLink::SetLogFileName — [L76–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L76-L79)

`inline void CLogLink::SetLogFileName(PCTSTR pszLogFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L78) **call_expression** `GetCompleteLogFileName(m_szLogFileName, pszLogFileName, NULL)`

### CLogLink::GetLogType — [L84–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L84-L87)

`inline BUGTRAP_LOGTYPE CLogLink::GetLogType(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L86) **return_statement** `return BTLT_LOGFILE;`

### CLogLink::SaveEntries — [L92–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L92-L94)

`inline void CLogLink::SaveEntries(bool /*bCrash*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CRegLink::CRegLink — [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L120-L123)

`inline CRegLink::CRegLink(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L122) **assignment_expression** `*m_szRegKey = _T("<string>")`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L122) **call_expression** `_T("<string>")`

### CRegLink::CRegLink — [L128–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L128-L131)

`inline CRegLink::CRegLink(PCTSTR pszLogFileName) : CLogLink(pszLogFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L130) **assignment_expression** `*m_szRegKey = _T("<string>")`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L130) **call_expression** `_T("<string>")`

### CRegLink::CRegLink — [L137–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L137-L140)

`inline CRegLink::CRegLink(PCTSTR pszLogFileName, PCTSTR pszRegKey) : CLogLink(pszLogFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L139) **call_expression** `_tcscpy_s(m_szRegKey, countof(m_szRegKey), pszRegKey)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L139) **call_expression** `countof(m_szRegKey)`

### CRegLink::GetLogType — [L145–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L145-L148)

`inline BUGTRAP_LOGTYPE CRegLink::GetLogType(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L147) **return_statement** `return BTLT_REGEXPORT;`

### CRegLink::SaveEntries — [L153–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L153-L157)

`inline void CRegLink::SaveEntries(bool bCrash)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L155) **if_statement** `if (bCrash)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L156) **call_expression** `BT_ExportRegistryKey(m_szLogFileName, m_szRegKey)`

### CRegLink::SetRegKey — [L162–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L162-L165)

`inline void CRegLink::SetRegKey(PCTSTR pszRegKey)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L164) **call_expression** `_tcscpy_s(m_szRegKey, countof(m_szRegKey), pszRegKey)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L164) **call_expression** `countof(m_szRegKey)`

### CRegLink::GetRegKey — [L170–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L170-L173)

`inline PCTSTR CRegLink::GetRegKey(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L172) **return_statement** `return m_szRegKey;`

### operator== — [L180–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L180-L183)

`inline bool operator==(const CLogLink& rLogLink1, const CLogLink& rLogLink2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L182) **binary_expression** `_tcsicmp(rLogLink1.m_szLogFileName, rLogLink2.m_szLogFileName) == 0`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L182) **call_expression** `_tcsicmp(rLogLink1.m_szLogFileName, rLogLink2.m_szLogFileName)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L182) **return_statement** `return (_tcsicmp(rLogLink1.m_szLogFileName, rLogLink2.m_szLogFileName) == 0);`

### operator!= — [L190–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L190-L193)

`inline bool operator!=(const CLogLink& rLogLink1, const CLogLink& rLogLink2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L192) **binary_expression** `_tcsicmp(rLogLink1.m_szLogFileName, rLogLink2.m_szLogFileName) != 0`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L192) **call_expression** `_tcsicmp(rLogLink1.m_szLogFileName, rLogLink2.m_szLogFileName)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L192) **return_statement** `return (_tcsicmp(rLogLink1.m_szLogFileName, rLogLink2.m_szLogFileName) != 0);`

## Call-name cross-reference candidates
- [`BT_ExportRegistryKey`](../../symbols/13.md#sym-1391a0e7b1b3c2a96d45b36b7bbb137dd1adceb2): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L156)
- [`GetCompleteLogFileName`](../../symbols/64.md#sym-64bd95cdd62bd3762e8d6ad703da917a08cbc97c): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L58), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L78)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L50), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L122), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L130)
- [`_tcscpy_s`](../../symbols/3b.md#sym-3b69d618f68f917e3cce2d70eb3415063d90b8ea): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L139), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L164)
- [`_tcsicmp`](../../symbols/a7.md#sym-a76433e0f48f02a9bc75dc280d8221bd1011e14a): [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L182), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L192)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L139), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L164)

## Lexical fallback (review macro or parser coverage)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L39) `friend bool operator==(const CLogLink& rLogLink1, const CLogLink& rLogLink2);`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L41) `friend bool operator!=(const CLogLink& rLogLink1, const CLogLink& rLogLink2);`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L180) `inline bool operator==(const CLogLink& rLogLink1, const CLogLink& rLogLink2)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h#L190) `inline bool operator!=(const CLogLink& rLogLink1, const CLogLink& rLogLink2)`
