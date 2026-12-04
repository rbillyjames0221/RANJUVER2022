# RanSource/BugTrap/NetThunks.h

Source: [RanSource/BugTrap/NetThunks.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h)

- Encoding: `utf-8-sig`; lines: 206
- Parsed function definitions: 2; syntax errors: 46
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L18) `Encoding.h` — relative-exact: [RanSource/BugTrap/Encoding.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L20) `SymEngineNet.h` — relative-exact: [RanSource/BugTrap/SymEngineNet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h)

## Types, fields, declarations, enumerators and macros
- [L24–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L24-L71) **class_specifier** `CNetStackTrace`
- [L27–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L27-L40) **struct_specifier** `CNetStackTraceEntry`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L29) **declaration** `CNetStackTraceEntry(void);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L30) **field_declaration** `WCHAR m_szAssembly[MAX_PATH];`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L31) **field_declaration** `WCHAR m_szILOffset[32];`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L32) **field_declaration** `WCHAR m_szNativeOffset[32];`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L33) **field_declaration** `WCHAR m_szType[256];`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L34) **field_declaration** `WCHAR m_szMethod[256];`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L35) **field_declaration** `WCHAR m_szMethodSignature[256];`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L36) **field_declaration** `WCHAR m_szSourceFile[MAX_PATH];`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L37) **field_declaration** `WCHAR m_szLineNumber[16];`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L38) **field_declaration** `WCHAR m_szColumnNumber[16];`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L39) **field_declaration** `WCHAR m_szLineInfo[64];`
- [L42–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L42-L51) **struct_specifier** `CNetErrorInfo`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L44) **declaration** `CNetErrorInfo(void);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L45) **field_declaration** `WCHAR m_szException[128];`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L46) **field_declaration** `WCHAR m_szMessage[256];`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L47) **field_declaration** `WCHAR m_szAppDomainName[MAX_PATH];`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L48) **field_declaration** `WCHAR m_szAppDomainID[16];`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L49) **field_declaration** `WCHAR m_szProcessName[MAX_PATH];`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L50) **field_declaration** `WCHAR m_szProcessID[16];`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L53) **declaration** `CNetStackTrace(void);`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L54) **declaration** `CNetStackTrace(gcroot<Exception^> exception);`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L55) **declaration** `CNetStackTrace(gcroot<Thread^> thread);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L56) **field_declaration** `void InitStackTrace(void);`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L57) **field_declaration** `bool GetFirstStackTraceEntry(CNetStackTraceEntry& rEntry);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L58) **field_declaration** `bool GetNextStackTraceEntry(CNetStackTraceEntry& rEntry);`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L59) **field_declaration** `bool GetFirstStackTraceString(CUTF8EncStream& rEncStream);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L60) **field_declaration** `bool GetNextStackTraceString(CUTF8EncStream& rEncStream);`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L61) **field_declaration** `bool GetErrorInfo(CNetErrorInfo& rErrorInfo);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L62) **field_declaration** `void GetErrorString(CStrStream& rStream);`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L63) **field_declaration** `void GetErrorString(CUTF8EncStream& rEncStream);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L66) **declaration** `CNetStackTrace(const CNetStackTrace& rStackTrace);`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L67) **field_declaration** `CNetStackTrace& operator=(const CNetStackTrace& rStackTrace);`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L68) **field_declaration** `void GetStackTraceString(const CNetStackTraceEntry& rEntry, CUTF8EncStream& rEncStream);`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L70) **field_declaration** `gcroot<StackFrameEnumerator^> m_gcStackFrameEnumerator;`
- [L73–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L73-L92) **class_specifier** `CNetAssemblies`
- [L76–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L76-L83) **struct_specifier** `CAssemblyInfo`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L78) **declaration** `CAssemblyInfo(void);`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L79) **field_declaration** `WCHAR m_szName[MAX_PATH];`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L80) **field_declaration** `WCHAR m_szVersion[64];`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L81) **field_declaration** `WCHAR m_szFileVersion[64];`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L82) **field_declaration** `WCHAR m_szCodeBase[MAX_PATH];`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L85) **declaration** `CNetAssemblies(void);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L86) **field_declaration** `void InitAssemblies(void);`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L87) **field_declaration** `bool GetFirstAssembly(CNetAssemblies::CAssemblyInfo& rAssemblyInfo);`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L88) **field_declaration** `bool GetNextAssembly(CNetAssemblies::CAssemblyInfo& rAssemblyInfo);`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L91) **field_declaration** `gcroot<AssemblyEnumerator^> m_gcAssemblyEnumerator;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L104) **declaration** `void GetThreadInfo(gcroot<Thread^> gcThread, DWORD& dwThreadID, PWSTR pszThreadName, DWORD dwThreadNameSize);`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L106) **declaration** `void GetAppDomainInfo(DWORD& dwAppDomainID, PWSTR pszAppDomainName, DWORD dwAppDomainSize);`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L113) **declaration** `gcroot<StackFrameEnumerator^> EnumStackFrames(void);`

## Conditional compilation and directives
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L17) `#ifdef _MANAGED`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L206) `#endif`

## Function list
- [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L99-L102) `inline bool IsNetException(void)` → [`IsNetException`](../../symbols/02.md#sym-0234f77214885f2d8e2120a891efa5a76aa56125)
- [L108–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L108-L111) `inline void GetThreadInfo(DWORD& dwThreadID, PWSTR pszThreadName, DWORD dwThreadNameSize)` → [`GetThreadInfo`](../../symbols/e8.md#sym-e884d92c07a77e24e4b47d6f675ed2d5bbb550c8)

### IsNetException — [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L99-L102)

`inline bool IsNetException(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L101) **binary_expression** `ExceptionHandler::Exception != nullptr`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L101) **return_statement** `return (ExceptionHandler::Exception != nullptr);`

### GetThreadInfo — [L108–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L108-L111)

`inline void GetThreadInfo(DWORD& dwThreadID, PWSTR pszThreadName, DWORD dwThreadNameSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L110) **call_expression** `GetThreadInfo(Thread::CurrentThread, dwThreadID, pszThreadName, dwThreadNameSize)`

## Global, member initializer and inline expression evidence
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L54) **binary_expression** `Exception^`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L55) **binary_expression** `Thread^`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L70) **binary_expression** `StackFrameEnumerator^`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L91) **binary_expression** `AssemblyEnumerator^`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L104) **binary_expression** `Thread^`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L113) **binary_expression** `StackFrameEnumerator^`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L115) **binary_expression** `Exception^`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L115) **call_expression** `EnumStackFrames(gcroot<Exception^> exception)`
- [L115–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L115-L117) **binary_expression** `StackFrameEnumerator^> EnumStackFrames(gcroot<Exception^> exception); gcroot<StackFrameEnumerator`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L117) **binary_expression** `gcroot<StackFrameEnumerator`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L121) **binary_expression** `StackFrameEnumerator^> gcStackFrameEnumerator`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L123) **binary_expression** `StackFrameEnumerator^> gcStackFrameEnumerator`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L125) **binary_expression** `StackFrameEnumerator^> gcStackFrameEnumerator`
- [L125–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L125-L129) **binary_expression** `CNetStackTrace::CNetErrorInfo& rErrorInfo); void GetNetVersion(PWSTR pszNetVersion, DWORD dwNetVersionSize); gcroot<AssemblyEnumerator`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L127) **call_expression** `GetNetVersion(PWSTR pszNetVersion, DWORD dwNetVersionSize)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L129) **binary_expression** `gcroot<AssemblyEnumerator`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L133) **binary_expression** `AssemblyEnumerator^> gcAssemblyEnumerator`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L135) **binary_expression** `AssemblyEnumerator^> gcAssemblyEnumerator`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L152) **call_expression** `NetThunks::EnumStackFrames()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L152) **call_expression** `m_gcStackFrameEnumerator(NetThunks::EnumStackFrames())`
- [L156–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L156-L157) **binary_expression** `Exception^> exception) : m_gcStackFrameEnumerator(NetThunks::EnumStackFrames(exception))`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L157) **call_expression** `NetThunks::EnumStackFrames(exception)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L157) **call_expression** `m_gcStackFrameEnumerator(NetThunks::EnumStackFrames(exception))`
- [L161–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L161-L162) **binary_expression** `Thread^> thread) : m_gcStackFrameEnumerator(NetThunks::EnumStackFrames(thread))`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L162) **call_expression** `NetThunks::EnumStackFrames(thread)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L162) **call_expression** `m_gcStackFrameEnumerator(NetThunks::EnumStackFrames(thread))`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L168) **call_expression** `NetThunks::InitStackTrace(m_gcStackFrameEnumerator)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L171) **binary_expression** `CNetStackTraceEntry& rEntry`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L171) **call_expression** `CNetStackTrace::GetFirstStackTraceEntry(CNetStackTraceEntry& rEntry)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L173) **call_expression** `NetThunks::GetFirstStackTraceEntry(m_gcStackFrameEnumerator, rEntry)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L173) **return_statement** `return NetThunks::GetFirstStackTraceEntry(m_gcStackFrameEnumerator, rEntry);`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L176) **binary_expression** `CNetStackTraceEntry& rEntry`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L176) **call_expression** `CNetStackTrace::GetNextStackTraceEntry(CNetStackTraceEntry& rEntry)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L178) **call_expression** `NetThunks::GetNextStackTraceEntry(m_gcStackFrameEnumerator, rEntry)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L178) **return_statement** `return NetThunks::GetNextStackTraceEntry(m_gcStackFrameEnumerator, rEntry);`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L181) **binary_expression** `CNetErrorInfo& rErrorInfo`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L181) **call_expression** `CNetStackTrace::GetErrorInfo(CNetErrorInfo& rErrorInfo)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L183) **call_expression** `NetThunks::GetErrorInfo(m_gcStackFrameEnumerator, rErrorInfo)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L183) **return_statement** `return NetThunks::GetErrorInfo(m_gcStackFrameEnumerator, rErrorInfo);`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L187) **call_expression** `NetThunks::EnumAssemblies()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L187) **call_expression** `m_gcAssemblyEnumerator(NetThunks::EnumAssemblies())`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L193) **call_expression** `NetThunks::InitAssemblies(m_gcAssemblyEnumerator)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L196) **binary_expression** `CNetAssemblies::CAssemblyInfo& rAssemblyInfo`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L196) **call_expression** `CNetAssemblies::GetFirstAssembly(CNetAssemblies::CAssemblyInfo& rAssemblyInfo)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L198) **call_expression** `NetThunks::GetFirstAssembly(m_gcAssemblyEnumerator, rAssemblyInfo)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L198) **return_statement** `return NetThunks::GetFirstAssembly(m_gcAssemblyEnumerator, rAssemblyInfo);`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L201) **binary_expression** `CNetAssemblies::CAssemblyInfo& rAssemblyInfo`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L201) **call_expression** `CNetAssemblies::GetNextAssembly(CNetAssemblies::CAssemblyInfo& rAssemblyInfo)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L203) **call_expression** `NetThunks::GetNextAssembly(m_gcAssemblyEnumerator, rAssemblyInfo)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L203) **return_statement** `return NetThunks::GetNextAssembly(m_gcAssemblyEnumerator, rAssemblyInfo);`

## Call-name cross-reference candidates
- [`EnumAssemblies`](../../symbols/ea.md#sym-ea239faddb4d5cbab89efd2aecf359d6de2e46fe): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L187)
- [`EnumStackFrames`](../../symbols/c2.md#sym-c288350b79a634cb920ec48a27bfba084074c760): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L115), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L152), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L157), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L162)
- [`GetErrorInfo`](../../symbols/5f.md#sym-5f60c892589bc348c4b47f20e5eb760cf90a96e9): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L181), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L183)
- [`GetFirstAssembly`](../../symbols/6a.md#sym-6a5231fcc5301b84218eb435ca7542fe2f53d0d1): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L196), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L198)
- [`GetFirstStackTraceEntry`](../../symbols/35.md#sym-359611331c837668241d05ba43528aa07e08405b): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L171), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L173)
- [`GetNetVersion`](../../symbols/3e.md#sym-3e8b1135bfbf2eb50856472aad2c3ca618c676e3): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L127)
- [`GetNextAssembly`](../../symbols/66.md#sym-667064a20c17de516cd8796140bf8fe1c569787e): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L201), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L203)
- [`GetNextStackTraceEntry`](../../symbols/3f.md#sym-3f423c8c85f1e43d6a6c70561d2942c9f04ff95f): [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L176), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L178)
- [`GetThreadInfo`](../../symbols/e8.md#sym-e884d92c07a77e24e4b47d6f675ed2d5bbb550c8): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L110)
- [`InitAssemblies`](../../symbols/97.md#sym-97ea103898bdef304fdb91c216242afa72874098): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L193)
- [`InitStackTrace`](../../symbols/cb.md#sym-cb2e88f232ecf641a344e95323f8f4f8b2851734): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L168)
- [`m_gcAssemblyEnumerator`](../../symbols/44.md#sym-446b4f76c70bc9231113274c29508acfdf9e9268): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L187)
- [`m_gcStackFrameEnumerator`](../../symbols/04.md#sym-049b126cff2af2f1bf150816701a59d3e4c0365e): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L152), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L157), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L162)

## Parser issue locations
- [L1–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L1-L207) ERROR
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L54) identifier
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L55) identifier
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L70) identifier
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L91) identifier
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L104) identifier
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L113) identifier
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L115) ERROR
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L115) identifier
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L115) ERROR
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L117) ERROR
- [L117–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L117-L119) ERROR
- [L119–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L119-L121) ERROR
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L121) ERROR
- [L121–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L121-L123) ERROR
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L123) ERROR
- [L123–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L123-L125) ERROR
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L125) ERROR
- [L125–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L125-L127) ERROR
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L127) ERROR
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L127) ERROR
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L129) ERROR
- [L129–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L129-L131) ERROR
- [L131–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L131-L133) ERROR
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L133) ERROR
- [L133–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L133-L135) ERROR
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L135) ERROR
- [L135–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L135-L137) ERROR
- [L137–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L137-L139) ERROR
- [L139–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L139-L141) ERROR
- [L141–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L141-L143) ERROR
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L143) ERROR
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L145) ERROR
- [L145–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L145-L151) ERROR
- [L151–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L151-L156) ERROR
- [L156–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L156-L161) ERROR
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L156) ERROR
- [L161–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L161-L166) ERROR
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L161) ERROR
- [L166–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L166-L186) ERROR
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L166) ERROR
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L168) ERROR
- [L186–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L186-L191) ERROR
- [L191–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L191-L201) ERROR
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L191) ERROR
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h#L193) ERROR
