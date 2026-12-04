# RanSource/BugTrap/BTTrace.h

Source: [RanSource/BugTrap/BTTrace.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h)

- Encoding: `utf-8-sig`; lines: 250
- Parsed function definitions: 36; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L16-L17) **preproc_def** `#define _BTTRACE_H_`
- [L29–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L29-L248) **class_specifier** `BTTrace`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L240) **declaration** `BTTrace(const BTTrace& rTrace);`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L242) **field_declaration** `BTTrace& operator=(const BTTrace& rTrace);`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L245) **field_declaration** `INT_PTR m_iHandle;`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L247) **field_declaration** `BUGTRAP_LOGLEVEL m_eDefaultLogLevel;`

## Conditional compilation and directives
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L15) `#ifndef _BTTRACE_H_`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L16) `#define _BTTRACE_H_`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L20) `#ifndef _BUGTRAP_H_`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L22) `#endif`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L24) `#ifndef __cplusplus`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L26) `#endif`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L250) `#endif`

## Function list
- [L32–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L32-L34) `BTTrace(void)` → [`BTTrace`](../../symbols/8e.md#sym-8ed376a0ed5cff967573efe9ac40dba79834e515)
- [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L37-L40) `BTTrace(INT_PTR iHandle)` → [`BTTrace`](../../symbols/8e.md#sym-8ed376a0ed5cff967573efe9ac40dba79834e515)
- [L43–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L43-L46) `BTTrace(LPCTSTR pszLogFileName, BUGTRAP_LOGFORMAT eLogFormat)` → [`BTTrace`](../../symbols/8e.md#sym-8ed376a0ed5cff967573efe9ac40dba79834e515)
- [L49–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L49-L51) `~BTTrace(void)` → [`~BTTrace`](../../symbols/4f.md#sym-4f73a5b1e69ccb37d753c88dc682878cf8ba89c1)
- [L54–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L54-L57) `INT_PTR Open(LPCTSTR pszLogFileName, BUGTRAP_LOGFORMAT eLogFormat)` → [`Open`](../../symbols/cf.md#sym-cf9b77061f7b3126b49d50a6fa68f7ca8c26b7a3)
- [L60–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L60-L62) `void Attach(INT_PTR iHandle)` → [`Attach`](../../symbols/1a.md#sym-1afff0157ce3602cca97d4aee826ff3bb0a1d284)
- [L65–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L65-L68) `void Detach(void)` → [`Detach`](../../symbols/3a.md#sym-3a095fef14a405d511c23851e4cbef7c3d327c1e)
- [L71–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L71-L80) `BOOL Close(void)` → [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a)
- [L83–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L83-L85) `BUGTRAP_LOGLEVEL GetDefaultLogLevel(void) const` → [`GetDefaultLogLevel`](../../symbols/23.md#sym-23e963c00bb2f0b4734344155f61bab609c3a46e)
- [L88–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L88-L90) `void SetDefaultLogLevel(BUGTRAP_LOGLEVEL eDefaultLogLevel)` → [`SetDefaultLogLevel`](../../symbols/c8.md#sym-c84dcfebbb0af2ca4f95b1bfaa54ad2758017166)
- [L93–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L93-L95) `BOOL Flush(void) const` → [`Flush`](../../symbols/7c.md#sym-7c936d7c5a91dca9198671c84f6c29001e1635e0)
- [L98–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L98-L100) `INT_PTR GetHandle(void) const` → [`GetHandle`](../../symbols/f6.md#sym-f6cac1ff3bd5667a781defd792d03f079330aca3)
- [L103–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L103-L105) `LPCTSTR GetFileName(void) const` → [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f)
- [L108–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L108-L110) `DWORD GetLogSizeInEntries(void) const` → [`GetLogSizeInEntries`](../../symbols/8b.md#sym-8bbf336aeed4df024fd62fce07a3911dee32d2b3)
- [L113–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L113-L115) `BOOL SetLogSizeInEntries(DWORD dwSize) const` → [`SetLogSizeInEntries`](../../symbols/7c.md#sym-7cf9ee7bb37f8bace8d40705c8670bf932f5ee6f)
- [L118–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L118-L120) `DWORD GetLogSizeInBytes(void) const` → [`GetLogSizeInBytes`](../../symbols/ae.md#sym-ae07c3eb31ce89dbae6da09013db79975bde62df)
- [L123–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L123-L125) `BOOL SetLogSizeInBytes(DWORD dwSize) const` → [`SetLogSizeInBytes`](../../symbols/33.md#sym-33db34abd24c16542bb58247c490aa32dc94baef)
- [L128–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L128-L130) `DWORD GetLogFlags(void) const` → [`GetLogFlags`](../../symbols/ce.md#sym-ce9183a62603ad7872eb349689ec5b533ab3ed2e)
- [L133–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L133-L135) `BOOL SetLogFlags(DWORD dwLogFlags) const` → [`SetLogFlags`](../../symbols/01.md#sym-013fe8ccc88a314be66b941ce991030be7f248c5)
- [L138–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L138-L140) `BUGTRAP_LOGLEVEL GetLogLevel(void) const` → [`GetLogLevel`](../../symbols/c6.md#sym-c686c72c88e93fdf3bd56024576c363dcc6e8664)
- [L143–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L143-L145) `BOOL SetLogLevel(BUGTRAP_LOGLEVEL eLogLevel) const` → [`SetLogLevel`](../../symbols/fb.md#sym-fb4fa2e84b566bb426940690d281607f63a898ed)
- [L148–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L148-L150) `DWORD GetLogEchoMode(void) const` → [`GetLogEchoMode`](../../symbols/12.md#sym-12d74466622e82f1916d2e017860906f177c8942)
- [L153–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L153-L155) `BOOL SetLogEchoMode(DWORD dwLogEchoMode) const` → [`SetLogEchoMode`](../../symbols/d1.md#sym-d131f0b45b88b70e289fa9f7e16a82ae0aeaf16d)
- [L158–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L158-L160) `BOOL Clear(void) const` → [`Clear`](../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d)
- [L163–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L163-L169) `BOOL InsertF(BUGTRAP_LOGLEVEL eLogLevel, LPCTSTR pszFormat, ...) const` → [`InsertF`](../../symbols/ab.md#sym-ab17b11c23a08701a3a5a4c0330bf21bffb64a3d)
- [L172–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L172-L178) `BOOL InsertF(LPCTSTR pszFormat, ...) const` → [`InsertF`](../../symbols/ab.md#sym-ab17b11c23a08701a3a5a4c0330bf21bffb64a3d)
- [L181–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L181-L183) `BOOL InsertV(BUGTRAP_LOGLEVEL eLogLevel, LPCTSTR pszFormat, va_list argList) const` → [`InsertV`](../../symbols/c4.md#sym-c448c5bcdb69761354f52ba719eaf695fcb93cc9)
- [L186–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L186-L188) `BOOL InsertV(LPCTSTR pszFormat, va_list argList) const` → [`InsertV`](../../symbols/c4.md#sym-c448c5bcdb69761354f52ba719eaf695fcb93cc9)
- [L191–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L191-L193) `BOOL Insert(BUGTRAP_LOGLEVEL eLogLevel, LPCTSTR pszEntry) const` → [`Insert`](../../symbols/95.md#sym-95802daab3a23990338179f72248350c1434cf39)
- [L196–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L196-L198) `BOOL Insert(LPCTSTR pszEntry) const` → [`Insert`](../../symbols/95.md#sym-95802daab3a23990338179f72248350c1434cf39)
- [L201–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L201-L207) `BOOL AppendF(BUGTRAP_LOGLEVEL eLogLevel, LPCTSTR pszFormat, ...) const` → [`AppendF`](../../symbols/c3.md#sym-c387bc6e7b7b195f0ea6e53b4d1bdd7f4702f9f2)
- [L210–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L210-L216) `BOOL AppendF(LPCTSTR pszFormat, ...) const` → [`AppendF`](../../symbols/c3.md#sym-c387bc6e7b7b195f0ea6e53b4d1bdd7f4702f9f2)
- [L219–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L219-L221) `BOOL AppendV(BUGTRAP_LOGLEVEL eLogLevel, LPCTSTR pszFormat, va_list argList) const` → [`AppendV`](../../symbols/46.md#sym-469aa36c8f40bc32329a3abf82455e310dc94d2b)
- [L224–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L224-L226) `BOOL AppendV(LPCTSTR pszFormat, va_list argList) const` → [`AppendV`](../../symbols/46.md#sym-469aa36c8f40bc32329a3abf82455e310dc94d2b)
- [L229–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L229-L231) `BOOL Append(BUGTRAP_LOGLEVEL eLogLevel, LPCTSTR pszEntry) const` → [`Append`](../../symbols/6b.md#sym-6b3a602280be24f5c0e41945a5a73a105b0c54c4)
- [L234–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L234-L236) `BOOL Append(LPCTSTR pszEntry) const` → [`Append`](../../symbols/6b.md#sym-6b3a602280be24f5c0e41945a5a73a105b0c54c4)

### BTTrace — [L32–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L32-L34)

`BTTrace(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L33) **call_expression** `Detach()`

### BTTrace — [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L37-L40)

`BTTrace(INT_PTR iHandle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L38) **assignment_expression** `m_eDefaultLogLevel = BTLL_INFO`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L39) **assignment_expression** `m_iHandle = iHandle`

### BTTrace — [L43–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L43-L46)

`BTTrace(LPCTSTR pszLogFileName, BUGTRAP_LOGFORMAT eLogFormat)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L44) **assignment_expression** `m_eDefaultLogLevel = BTLL_INFO`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L45) **assignment_expression** `m_iHandle = BT_OpenLogFile(pszLogFileName, eLogFormat)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L45) **call_expression** `BT_OpenLogFile(pszLogFileName, eLogFormat)`

### ~BTTrace — [L49–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L49-L51)

`~BTTrace(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L50) **call_expression** `Close()`

### Open — [L54–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L54-L57)

`INT_PTR Open(LPCTSTR pszLogFileName, BUGTRAP_LOGFORMAT eLogFormat)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L55) **call_expression** `Close()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L56) **assignment_expression** `m_iHandle = BT_OpenLogFile(pszLogFileName, eLogFormat)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L56) **call_expression** `BT_OpenLogFile(pszLogFileName, eLogFormat)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L56) **return_statement** `return (m_iHandle = BT_OpenLogFile(pszLogFileName, eLogFormat));`

### Attach — [L60–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L60-L62)

`void Attach(INT_PTR iHandle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L61) **assignment_expression** `m_iHandle = iHandle`

### Detach — [L65–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L65-L68)

`void Detach(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L66) **assignment_expression** `m_eDefaultLogLevel = BTLL_INFO`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L67) **assignment_expression** `m_iHandle = NULL`

### Close — [L71–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L71-L80)

`BOOL Close(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L73) **binary_expression** `m_iHandle != NULL`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L73) **if_statement** `if (m_iHandle != NULL)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L74) **assignment_expression** `bResult = BT_CloseLogFile(m_iHandle)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L74) **call_expression** `BT_CloseLogFile(m_iHandle)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L75) **call_expression** `Detach()`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L77) **assignment_expression** `bResult = FALSE`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L79) **return_statement** `return bResult;`

### GetDefaultLogLevel — [L83–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L83-L85)

`BUGTRAP_LOGLEVEL GetDefaultLogLevel(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L84) **return_statement** `return m_eDefaultLogLevel;`

### SetDefaultLogLevel — [L88–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L88-L90)

`void SetDefaultLogLevel(BUGTRAP_LOGLEVEL eDefaultLogLevel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L89) **assignment_expression** `m_eDefaultLogLevel = eDefaultLogLevel`

### Flush — [L93–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L93-L95)

`BOOL Flush(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L94) **call_expression** `BT_FlushLogFile(m_iHandle)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L94) **return_statement** `return BT_FlushLogFile(m_iHandle);`

### GetHandle — [L98–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L98-L100)

`INT_PTR GetHandle(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L99) **return_statement** `return m_iHandle;`

### GetFileName — [L103–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L103-L105)

`LPCTSTR GetFileName(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L104) **call_expression** `BT_GetLogFileName(m_iHandle)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L104) **return_statement** `return BT_GetLogFileName(m_iHandle);`

### GetLogSizeInEntries — [L108–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L108-L110)

`DWORD GetLogSizeInEntries(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L109) **call_expression** `BT_GetLogSizeInEntries(m_iHandle)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L109) **return_statement** `return BT_GetLogSizeInEntries(m_iHandle);`

### SetLogSizeInEntries — [L113–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L113-L115)

`BOOL SetLogSizeInEntries(DWORD dwSize) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L114) **call_expression** `BT_SetLogSizeInEntries(m_iHandle, dwSize)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L114) **return_statement** `return BT_SetLogSizeInEntries(m_iHandle, dwSize);`

### GetLogSizeInBytes — [L118–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L118-L120)

`DWORD GetLogSizeInBytes(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L119) **call_expression** `BT_GetLogSizeInBytes(m_iHandle)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L119) **return_statement** `return BT_GetLogSizeInBytes(m_iHandle);`

### SetLogSizeInBytes — [L123–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L123-L125)

`BOOL SetLogSizeInBytes(DWORD dwSize) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L124) **call_expression** `BT_SetLogSizeInBytes(m_iHandle, dwSize)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L124) **return_statement** `return BT_SetLogSizeInBytes(m_iHandle, dwSize);`

### GetLogFlags — [L128–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L128-L130)

`DWORD GetLogFlags(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L129) **call_expression** `BT_GetLogFlags(m_iHandle)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L129) **return_statement** `return BT_GetLogFlags(m_iHandle);`

### SetLogFlags — [L133–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L133-L135)

`BOOL SetLogFlags(DWORD dwLogFlags) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L134) **call_expression** `BT_SetLogFlags(m_iHandle, dwLogFlags)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L134) **return_statement** `return BT_SetLogFlags(m_iHandle, dwLogFlags);`

### GetLogLevel — [L138–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L138-L140)

`BUGTRAP_LOGLEVEL GetLogLevel(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L139) **call_expression** `BT_GetLogLevel(m_iHandle)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L139) **return_statement** `return BT_GetLogLevel(m_iHandle);`

### SetLogLevel — [L143–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L143-L145)

`BOOL SetLogLevel(BUGTRAP_LOGLEVEL eLogLevel) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L144) **call_expression** `BT_SetLogLevel(m_iHandle, eLogLevel)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L144) **return_statement** `return BT_SetLogLevel(m_iHandle, eLogLevel);`

### GetLogEchoMode — [L148–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L148-L150)

`DWORD GetLogEchoMode(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L149) **call_expression** `BT_GetLogEchoMode(m_iHandle)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L149) **return_statement** `return BT_GetLogEchoMode(m_iHandle);`

### SetLogEchoMode — [L153–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L153-L155)

`BOOL SetLogEchoMode(DWORD dwLogEchoMode) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L154) **call_expression** `BT_SetLogEchoMode(m_iHandle, dwLogEchoMode)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L154) **return_statement** `return BT_SetLogEchoMode(m_iHandle, dwLogEchoMode);`

### Clear — [L158–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L158-L160)

`BOOL Clear(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L159) **call_expression** `BT_ClearLog(m_iHandle)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L159) **return_statement** `return BT_ClearLog(m_iHandle);`

### InsertF — [L163–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L163-L169)

`BOOL InsertF(BUGTRAP_LOGLEVEL eLogLevel, LPCTSTR pszFormat, ...) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L165) **call_expression** `va_start(argList, pszFormat)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L166) **call_expression** `BT_InsLogEntryV(m_iHandle, eLogLevel, pszFormat, argList)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L166) **init_declarator** `bResult = BT_InsLogEntryV(m_iHandle, eLogLevel, pszFormat, argList)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L167) **call_expression** `va_end(argList)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L168) **return_statement** `return bResult;`

### InsertF — [L172–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L172-L178)

`BOOL InsertF(LPCTSTR pszFormat, ...) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L174) **call_expression** `va_start(argList, pszFormat)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L175) **call_expression** `BT_InsLogEntryV(m_iHandle, m_eDefaultLogLevel, pszFormat, argList)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L175) **init_declarator** `bResult = BT_InsLogEntryV(m_iHandle, m_eDefaultLogLevel, pszFormat, argList)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L176) **call_expression** `va_end(argList)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L177) **return_statement** `return bResult;`

### InsertV — [L181–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L181-L183)

`BOOL InsertV(BUGTRAP_LOGLEVEL eLogLevel, LPCTSTR pszFormat, va_list argList) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L182) **call_expression** `BT_InsLogEntryV(m_iHandle, eLogLevel, pszFormat, argList)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L182) **return_statement** `return BT_InsLogEntryV(m_iHandle, eLogLevel, pszFormat, argList);`

### InsertV — [L186–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L186-L188)

`BOOL InsertV(LPCTSTR pszFormat, va_list argList) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L187) **call_expression** `BT_InsLogEntryV(m_iHandle, m_eDefaultLogLevel, pszFormat, argList)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L187) **return_statement** `return BT_InsLogEntryV(m_iHandle, m_eDefaultLogLevel, pszFormat, argList);`

### Insert — [L191–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L191-L193)

`BOOL Insert(BUGTRAP_LOGLEVEL eLogLevel, LPCTSTR pszEntry) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L192) **call_expression** `BT_InsLogEntry(m_iHandle, eLogLevel, pszEntry)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L192) **return_statement** `return BT_InsLogEntry(m_iHandle, eLogLevel, pszEntry);`

### Insert — [L196–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L196-L198)

`BOOL Insert(LPCTSTR pszEntry) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L197) **call_expression** `BT_InsLogEntry(m_iHandle, m_eDefaultLogLevel, pszEntry)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L197) **return_statement** `return BT_InsLogEntry(m_iHandle, m_eDefaultLogLevel, pszEntry);`

### AppendF — [L201–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L201-L207)

`BOOL AppendF(BUGTRAP_LOGLEVEL eLogLevel, LPCTSTR pszFormat, ...) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L203) **call_expression** `va_start(argList, pszFormat)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L204) **call_expression** `BT_AppLogEntryV(m_iHandle, eLogLevel, pszFormat, argList)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L204) **init_declarator** `bResult = BT_AppLogEntryV(m_iHandle, eLogLevel, pszFormat, argList)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L205) **call_expression** `va_end(argList)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L206) **return_statement** `return bResult;`

### AppendF — [L210–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L210-L216)

`BOOL AppendF(LPCTSTR pszFormat, ...) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L212) **call_expression** `va_start(argList, pszFormat)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L213) **call_expression** `BT_AppLogEntryV(m_iHandle, m_eDefaultLogLevel, pszFormat, argList)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L213) **init_declarator** `bResult = BT_AppLogEntryV(m_iHandle, m_eDefaultLogLevel, pszFormat, argList)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L214) **call_expression** `va_end(argList)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L215) **return_statement** `return bResult;`

### AppendV — [L219–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L219-L221)

`BOOL AppendV(BUGTRAP_LOGLEVEL eLogLevel, LPCTSTR pszFormat, va_list argList) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L220) **call_expression** `BT_AppLogEntryV(m_iHandle, eLogLevel, pszFormat, argList)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L220) **return_statement** `return BT_AppLogEntryV(m_iHandle, eLogLevel, pszFormat, argList);`

### AppendV — [L224–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L224-L226)

`BOOL AppendV(LPCTSTR pszFormat, va_list argList) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L225) **call_expression** `BT_AppLogEntryV(m_iHandle, m_eDefaultLogLevel, pszFormat, argList)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L225) **return_statement** `return BT_AppLogEntryV(m_iHandle, m_eDefaultLogLevel, pszFormat, argList);`

### Append — [L229–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L229-L231)

`BOOL Append(BUGTRAP_LOGLEVEL eLogLevel, LPCTSTR pszEntry) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L230) **call_expression** `BT_AppLogEntry(m_iHandle, eLogLevel, pszEntry)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L230) **return_statement** `return BT_AppLogEntry(m_iHandle, eLogLevel, pszEntry);`

### Append — [L234–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L234-L236)

`BOOL Append(LPCTSTR pszEntry) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L235) **call_expression** `BT_AppLogEntry(m_iHandle, m_eDefaultLogLevel, pszEntry)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L235) **return_statement** `return BT_AppLogEntry(m_iHandle, m_eDefaultLogLevel, pszEntry);`

## Call-name cross-reference candidates
- [`BT_AppLogEntry`](../../symbols/83.md#sym-835caf7acf12d1449467b9335d54d39c4fe6651a): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L230), [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L235)
- [`BT_AppLogEntryV`](../../symbols/4d.md#sym-4d34e69a3e47c0e17f85d8bc097ca95ff4d8a453): [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L204), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L213), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L220), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L225)
- [`BT_ClearLog`](../../symbols/71.md#sym-71779b9c1bc79be9c46b41a405eea7449f596cec): [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L159)
- [`BT_CloseLogFile`](../../symbols/36.md#sym-3673feb91878a3ad03b86b2798ce1fd03e73f35e): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L74)
- [`BT_FlushLogFile`](../../symbols/bc.md#sym-bc0b4c34372355c5604859ee34dc92bbcb971bba): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L94)
- [`BT_GetLogEchoMode`](../../symbols/60.md#sym-604b2c6b3d7c875bc3f493e15efac3c2b50d06be): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L149)
- [`BT_GetLogFileName`](../../symbols/c4.md#sym-c45a7e8d774e1764d86eb983921c0026e6f326c8): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L104)
- [`BT_GetLogFlags`](../../symbols/60.md#sym-603dc05dd9c1544bf053e1da26feb485f713eff7): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L129)
- [`BT_GetLogLevel`](../../symbols/18.md#sym-182dc1a1262b85a8a59511cfee8733b3773d634d): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L139)
- [`BT_GetLogSizeInBytes`](../../symbols/ca.md#sym-ca6b58c028e9c0e419e9f1fddb0e6ae1dfba5612): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L119)
- [`BT_GetLogSizeInEntries`](../../symbols/c4.md#sym-c42cd61b8bc2a08fcd04c72e1c0e5882b6a1acc8): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L109)
- [`BT_InsLogEntry`](../../symbols/a0.md#sym-a01c691d98a7b0969e39915e468882dc07c155dc): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L192), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L197)
- [`BT_InsLogEntryV`](../../symbols/6a.md#sym-6a5fccd0424cbc22a1b53a1e2fa21d2872f67854): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L166), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L175), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L182), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L187)
- [`BT_OpenLogFile`](../../symbols/1e.md#sym-1e008c6599219cc2483d731820332c570feece40): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L45), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L56)
- [`BT_SetLogEchoMode`](../../symbols/47.md#sym-47f87cd3c920e5f2aa3385a041f71444c1e3d1eb): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L154)
- [`BT_SetLogFlags`](../../symbols/01.md#sym-01fec6f1ff44c4f819e6677e22482061adf3859d): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L134)
- [`BT_SetLogLevel`](../../symbols/3e.md#sym-3ec93bf0950ca4e8a9db955d0aab90b0aa66fc21): [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L144)
- [`BT_SetLogSizeInBytes`](../../symbols/f7.md#sym-f738cb756bddb981a0bee0787291a4caf03a8f13): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L124)
- [`BT_SetLogSizeInEntries`](../../symbols/7d.md#sym-7dec3489c179270efc666f546b4f6236e6a1388c): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L114)
- [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L50), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L55)
- [`Detach`](../../symbols/3a.md#sym-3a095fef14a405d511c23851e4cbef7c3d327c1e): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L33), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L75)
- [`va_end`](../../symbols/5a.md#sym-5a3ba1f41fca8224bf489cd8b80fbede9b391857): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L167), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L176), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L205), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L214)
- [`va_start`](../../symbols/de.md#sym-de59d14e3fe43a9f2e74cffa7e24dd9a0320e01d): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L165), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L174), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L203), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L212)

## Lexical fallback (review macro or parser coverage)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L25) `#error C++ compiler is required`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h#L76) `} else {`
