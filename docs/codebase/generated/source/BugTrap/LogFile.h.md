# RanSource/BugTrap/LogFile.h

Source: [RanSource/BugTrap/LogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h)

- Encoding: `utf-8-sig`; lines: 269
- Parsed function definitions: 17; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L16) `BugTrap.h` — relative-exact: [RanSource/BugTrap/BugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L18) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L19) `StrStream.h` — relative-exact: [RanSource/BugTrap/StrStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrStream.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L20) `Buffer.h` — relative-exact: [RanSource/BugTrap/Buffer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h)

## Types, fields, declarations, enumerators and macros
- [L25–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L25-L136) **class_specifier** `CLogFile`
- [L29–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L29-L35) **enum_specifier** `ENTRY_MODE`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L32) **enumerator** `EM_APPEND`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L34) **enumerator** `EM_INSERT`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L38) **declaration** `CLogFile(void);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L40) **declaration** `virtual ~CLogFile(void);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L42) **field_declaration** `PCTSTR GetLogFileName(void);`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L44) **field_declaration** `void SetLogFileName(PCTSTR pszLogFileName);`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L46) **field_declaration** `virtual DWORD GetLogSizeInEntries(void) const;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L48) **field_declaration** `virtual BOOL SetLogSizeInEntries(DWORD dwLogSizeInEntries);`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L50) **field_declaration** `virtual DWORD GetLogSizeInBytes(void) const;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L52) **field_declaration** `virtual BOOL SetLogSizeInBytes(DWORD dwLogSizeInBytes);`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L54) **field_declaration** `DWORD GetLogFlags(void) const;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L56) **field_declaration** `BOOL SetLogFlags(DWORD dwLogFlags);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L58) **field_declaration** `BUGTRAP_LOGLEVEL GetLogLevel(void) const;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L60) **field_declaration** `BOOL SetLogLevel(BUGTRAP_LOGLEVEL eLogLevel);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L62) **field_declaration** `DWORD GetLogEchoMode(void);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L64) **field_declaration** `BOOL SetLogEchoMode(DWORD dwLogEchoMode);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L66) **field_declaration** `void CaptureObject(void);`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L68) **field_declaration** `void ReleaseObject(void);`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L70) **field_declaration** `virtual BOOL LoadEntries(void) = 0;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L72) **field_declaration** `virtual BOOL SaveEntries(BOOL bCrash) = 0;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L74) **field_declaration** `virtual BOOL ClearEntries(void) = 0;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L76) **field_declaration** `virtual void Close(void) = 0;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L78) **field_declaration** `virtual BOOL WriteLogEntry(BUGTRAP_LOGLEVEL eLogLevel, ENTRY_MODE eEntryMode, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszEntry) = 0;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L80) **field_declaration** `BOOL WriteLogEntryF(BUGTRAP_LOGLEVEL eLogLevel, ENTRY_MODE eEntryMode, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszFormat, ...);`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L82) **field_declaration** `BOOL WriteLogEntryV(BUGTRAP_LOGLEVEL eLogLevel, ENTRY_MODE eEntryMode, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszFormat, va_list argList);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L86) **field_declaration** `virtual PCTSTR GetLogFileExtension(void) const = 0;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L88) **field_declaration** `PCTSTR GetEntryText(void) const;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L90) **field_declaration** `static PCTSTR GetLogLevelPrefix(BUGTRAP_LOGLEVEL eLogLevel);`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L92) **field_declaration** `static void GetTimeStatistics(const SYSTEMTIME* pSystemTime, PTSTR pszTimeStatistics, DWORD dwTimeStatisticsSize);`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L94) **field_declaration** `void FillEntryText(BUGTRAP_LOGLEVEL eLogLevel, const SYSTEMTIME* pSystemTime, PCTSTR pszEntry);`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L96) **field_declaration** `void WriteTextToConsole(HANDLE hConsole);`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L98) **field_declaration** `void WriteTextToDebugConsole(void);`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L100) **field_declaration** `HANDLE GetConsoleHandle(void) const;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L102) **field_declaration** `BOOL WriteLogEntryToConsole(BUGTRAP_LOGLEVEL eLogLevel, const SYSTEMTIME* pSystemTime, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszEntry);`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L106) **declaration** `CLogFile(const CLogFile& rLogFile);`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L108) **field_declaration** `CLogFile& operator=(const CLogFile& rLogFile);`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L110) **field_declaration** `BOOL CompleteLogFileName(PCTSTR pszLogFileName);`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L112) **field_declaration** `BOOL FormatBufferV(PCTSTR pszFormat, va_list argList);`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L114) **field_declaration** `BOOL FormatBufferF(PCTSTR pszFormat, ...);`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L117) **field_declaration** `TCHAR m_szLogFileName[MAX_PATH];`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L119) **field_declaration** `DWORD m_dwLogFlags;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L121) **field_declaration** `DWORD m_dwLogEchoMode;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L123) **field_declaration** `BUGTRAP_LOGLEVEL m_eLogLevel;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L125) **field_declaration** `CRITICAL_SECTION m_csLogFile;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L127) **field_declaration** `CStrStream m_StrStream;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L129) **field_declaration** `CDynamicBuffer<TCHAR> m_FormatBuffer;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L132) **field_declaration** `CDynamicBuffer<CHAR> m_ConsoleBufferA;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L134) **field_declaration** `CDynamicBuffer<WCHAR> m_ConsoleBufferW;`

## Conditional compilation and directives
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L130) `#ifndef _UNICODE`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L135) `#endif`

## Function list
- [L138–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L138-L141) `inline CLogFile::~CLogFile(void)` → [`~CLogFile`](../../symbols/19.md#sym-19685efd5164e6f9ccc08e053aa7970059773e7c)
- [L146–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L146-L149) `inline DWORD CLogFile::GetLogSizeInEntries(void) const` → [`GetLogSizeInEntries`](../../symbols/8b.md#sym-8bbf336aeed4df024fd62fce07a3911dee32d2b3)
- [L155–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L155-L158) `inline BOOL CLogFile::SetLogSizeInEntries(DWORD /*dwLogSizeInEntries*/)` → [`SetLogSizeInEntries`](../../symbols/7c.md#sym-7cf9ee7bb37f8bace8d40705c8670bf932f5ee6f)
- [L163–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L163-L166) `inline DWORD CLogFile::GetLogSizeInBytes(void) const` → [`GetLogSizeInBytes`](../../symbols/ae.md#sym-ae07c3eb31ce89dbae6da09013db79975bde62df)
- [L172–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L172-L175) `inline BOOL CLogFile::SetLogSizeInBytes(DWORD /*dwLogSizeInBytes*/)` → [`SetLogSizeInBytes`](../../symbols/33.md#sym-33db34abd24c16542bb58247c490aa32dc94baef)
- [L177–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L177-L180) `inline void CLogFile::CaptureObject(void)` → [`CaptureObject`](../../symbols/37.md#sym-37e707b81202ff680a4da2f4e396a3e2b69aba72)
- [L182–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L182-L185) `inline void CLogFile::ReleaseObject(void)` → [`ReleaseObject`](../../symbols/49.md#sym-49092bc0a9a82a31e48306924161b8eef5efa9dd)
- [L190–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L190-L193) `inline DWORD CLogFile::GetLogFlags(void) const` → [`GetLogFlags`](../../symbols/ce.md#sym-ce9183a62603ad7872eb349689ec5b533ab3ed2e)
- [L199–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L199-L203) `inline BOOL CLogFile::SetLogFlags(DWORD dwLogFlags)` → [`SetLogFlags`](../../symbols/01.md#sym-013fe8ccc88a314be66b941ce991030be7f248c5)
- [L208–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L208-L211) `inline BUGTRAP_LOGLEVEL CLogFile::GetLogLevel(void) const` → [`GetLogLevel`](../../symbols/c6.md#sym-c686c72c88e93fdf3bd56024576c363dcc6e8664)
- [L217–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L217-L221) `inline BOOL CLogFile::SetLogLevel(BUGTRAP_LOGLEVEL eLogLevel)` → [`SetLogLevel`](../../symbols/fb.md#sym-fb4fa2e84b566bb426940690d281607f63a898ed)
- [L226–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L226-L229) `inline DWORD CLogFile::GetLogEchoMode(void)` → [`GetLogEchoMode`](../../symbols/12.md#sym-12d74466622e82f1916d2e017860906f177c8942)
- [L235–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L235-L239) `inline BOOL CLogFile::SetLogEchoMode(DWORD dwLogEchoMode)` → [`SetLogEchoMode`](../../symbols/d1.md#sym-d131f0b45b88b70e289fa9f7e16a82ae0aeaf16d)
- [L241–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L241-L244) `inline void CLogFile::WriteTextToDebugConsole(void)` → [`WriteTextToDebugConsole`](../../symbols/90.md#sym-907fb40b7be0196990db4e184973ab988dc489a8)
- [L249–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L249-L252) `inline PCTSTR CLogFile::GetEntryText(void) const` → [`GetEntryText`](../../symbols/75.md#sym-75ddb6010414551f75b55b668512fef482b6330e)
- [L258–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L258-L261) `inline BOOL CLogFile::CompleteLogFileName(PCTSTR pszLogFileName)` → [`CompleteLogFileName`](../../symbols/08.md#sym-08cb03a4e3004357aa8fab10886f27d7d7f6f3e7)
- [L266–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L266-L269) `inline void CLogFile::SetLogFileName(PCTSTR pszLogFileName)` → [`SetLogFileName`](../../symbols/49.md#sym-498733b628f6927262c4604636d3042214dbe9c4)

### CLogFile::~CLogFile — [L138–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L138-L141)

`inline CLogFile::~CLogFile(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L140) **call_expression** `DeleteCriticalSection(&m_csLogFile)`

### CLogFile::GetLogSizeInEntries — [L146–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L146-L149)

`inline DWORD CLogFile::GetLogSizeInEntries(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L148) **return_statement** `return 0;`

### CLogFile::SetLogSizeInEntries — [L155–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L155-L158)

`inline BOOL CLogFile::SetLogSizeInEntries(DWORD /*dwLogSizeInEntries*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L157) **return_statement** `return FALSE;`

### CLogFile::GetLogSizeInBytes — [L163–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L163-L166)

`inline DWORD CLogFile::GetLogSizeInBytes(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L165) **return_statement** `return 0;`

### CLogFile::SetLogSizeInBytes — [L172–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L172-L175)

`inline BOOL CLogFile::SetLogSizeInBytes(DWORD /*dwLogSizeInBytes*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L174) **return_statement** `return FALSE;`

### CLogFile::CaptureObject — [L177–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L177-L180)

`inline void CLogFile::CaptureObject(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L179) **call_expression** `EnterCriticalSection(&m_csLogFile)`

### CLogFile::ReleaseObject — [L182–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L182-L185)

`inline void CLogFile::ReleaseObject(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L184) **call_expression** `LeaveCriticalSection(&m_csLogFile)`

### CLogFile::GetLogFlags — [L190–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L190-L193)

`inline DWORD CLogFile::GetLogFlags(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L192) **return_statement** `return m_dwLogFlags;`

### CLogFile::SetLogFlags — [L199–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L199-L203)

`inline BOOL CLogFile::SetLogFlags(DWORD dwLogFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L201) **assignment_expression** `m_dwLogFlags = dwLogFlags`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L202) **return_statement** `return TRUE;`

### CLogFile::GetLogLevel — [L208–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L208-L211)

`inline BUGTRAP_LOGLEVEL CLogFile::GetLogLevel(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L210) **return_statement** `return m_eLogLevel;`

### CLogFile::SetLogLevel — [L217–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L217-L221)

`inline BOOL CLogFile::SetLogLevel(BUGTRAP_LOGLEVEL eLogLevel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L219) **assignment_expression** `m_eLogLevel = eLogLevel`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L220) **return_statement** `return TRUE;`

### CLogFile::GetLogEchoMode — [L226–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L226-L229)

`inline DWORD CLogFile::GetLogEchoMode(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L228) **return_statement** `return m_dwLogEchoMode;`

### CLogFile::SetLogEchoMode — [L235–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L235-L239)

`inline BOOL CLogFile::SetLogEchoMode(DWORD dwLogEchoMode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L237) **assignment_expression** `m_dwLogEchoMode = dwLogEchoMode`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L238) **return_statement** `return TRUE;`

### CLogFile::WriteTextToDebugConsole — [L241–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L241-L244)

`inline void CLogFile::WriteTextToDebugConsole(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L243) **call_expression** `OutputDebugString(m_StrStream)`

### CLogFile::GetEntryText — [L249–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L249-L252)

`inline PCTSTR CLogFile::GetEntryText(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L251) **cast_expression** `(PCTSTR)m_StrStream`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L251) **return_statement** `return (PCTSTR)m_StrStream;`

### CLogFile::CompleteLogFileName — [L258–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L258-L261)

`inline BOOL CLogFile::CompleteLogFileName(PCTSTR pszLogFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L260) **call_expression** `GetCompleteLogFileName(m_szLogFileName, pszLogFileName, GetLogFileExtension())`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L260) **call_expression** `GetLogFileExtension()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L260) **return_statement** `return GetCompleteLogFileName(m_szLogFileName, pszLogFileName, GetLogFileExtension());`

### CLogFile::SetLogFileName — [L266–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L266-L269)

`inline void CLogFile::SetLogFileName(PCTSTR pszLogFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L268) **call_expression** `CompleteLogFileName(pszLogFileName)`

## Call-name cross-reference candidates
- [`CompleteLogFileName`](../../symbols/08.md#sym-08cb03a4e3004357aa8fab10886f27d7d7f6f3e7): [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L268)
- [`DeleteCriticalSection`](../../symbols/c3.md#sym-c3deb9ae3a4fb2f2a3808ba083cc20819f585670): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L140)
- [`EnterCriticalSection`](../../symbols/ee.md#sym-ee988a94ce06a903a7e15fdcee158be2b72bdbd0): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L179)
- [`GetCompleteLogFileName`](../../symbols/64.md#sym-64bd95cdd62bd3762e8d6ad703da917a08cbc97c): [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L260)
- [`GetLogFileExtension`](../../symbols/4c.md#sym-4cdee36abb7fa7862fa114029fded43f7d714635): [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L260)
- [`LeaveCriticalSection`](../../symbols/26.md#sym-262a4d36379fa349b233efe075332b0a78a9ed05): [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L184)
- [`OutputDebugString`](../../symbols/03.md#sym-037a300ae91301413bb50c4bdc2b20c810fb51b3): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L243)

## Lexical fallback (review macro or parser coverage)
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L70) `virtual BOOL LoadEntries(void) = 0;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L72) `virtual BOOL SaveEntries(BOOL bCrash) = 0;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L74) `virtual BOOL ClearEntries(void) = 0;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L76) `virtual void Close(void) = 0;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L78) `virtual BOOL WriteLogEntry(BUGTRAP_LOGLEVEL eLogLevel, ENTRY_MODE eEntryMode, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszEntry) = 0;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L86) `virtual PCTSTR GetLogFileExtension(void) const = 0;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L92) `static void GetTimeStatistics(const SYSTEMTIME* pSystemTime, PTSTR pszTimeStatistics, DWORD dwTimeStatisticsSize);`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L94) `void FillEntryText(BUGTRAP_LOGLEVEL eLogLevel, const SYSTEMTIME* pSystemTime, PCTSTR pszEntry);`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h#L102) `BOOL WriteLogEntryToConsole(BUGTRAP_LOGLEVEL eLogLevel, const SYSTEMTIME* pSystemTime, CRITICAL_SECTION& rcsConsoleAccess, PCTSTR pszEntry);`
