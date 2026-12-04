# RanSource/BugTrap/NetThunks.cpp

Source: [RanSource/BugTrap/NetThunks.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp)

- Encoding: `utf-8-sig`; lines: 695
- Parsed function definitions: 25; syntax errors: 45
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L1) `StdAfx.h` — relative-casefold: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L16) `NetThunks.h` — relative-exact: [RanSource/BugTrap/NetThunks.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h)

## Types, fields, declarations, enumerators and macros
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L19-L20) **preproc_def** `#define new DEBUG_NEW`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L92) **declaration** `static String^ GetMethodSignature(MethodBase^ method, bool addType)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L94) **declaration** `MemberTypes memberType = method->MemberType;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L115) **declaration** `int count = parameters->Length;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L116) **declaration** `int index = 0;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L133) **declaration** `static void GetStackTraceEntry(StackFrame^ stackFrame, CNetStackTrace::CNetStackTraceEntry& rEntry)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L145) **declaration** `pin_ptr<const wchar_t> wstrAssembly(PtrToStringChars(assemblyNameString));`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L150) **declaration** `int ilOffset = stackFrame->GetILOffset();`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L155) **declaration** `int nativeOffset = stackFrame->GetNativeOffset();`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L163) **declaration** `pin_ptr<const wchar_t> wstrType(PtrToStringChars(type->ToString()));`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L171) **declaration** `pin_ptr<const wchar_t> wstrMethod(PtrToStringChars(shortMethodSignature));`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L179) **declaration** `pin_ptr<const wchar_t> wstrMethodSignature(PtrToStringChars(fullMethodSignature));`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L187) **declaration** `pin_ptr<const wchar_t> wstrSourceFile(PtrToStringChars(fileName));`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L192) **declaration** `int lineNumber = stackFrame->GetFileLineNumber();`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L197) **declaration** `int columnNumber = stackFrame->GetFileColumnNumber();`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L380) **declaration** `static void GetAssemblyInfo(Assembly^ assembly, CNetAssemblies::CAssemblyInfo& rAssemblyInfo)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L389) **declaration** `pin_ptr<const wchar_t> wstrAssemblyName(PtrToStringChars(assemblyNameString));`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L397) **declaration** `pin_ptr<const wchar_t> wstrAssemblyVersion(PtrToStringChars(version->ToString()));`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L406) **declaration** `pin_ptr<const wchar_t> wstrFileVersion(PtrToStringChars(fileVersionString));`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L414) **declaration** `pin_ptr<const wchar_t> wstrCodeBase(PtrToStringChars(codeBase));`

## Conditional compilation and directives
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L18) `#ifdef _DEBUG`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L19) `#define new DEBUG_NEW`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L20) `#endif`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L22) `#ifdef _MANAGED`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L37) `#ifdef _DEBUG`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L39) `#endif`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L67) `#ifdef _DEBUG`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L69) `#endif`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L135) `#ifdef _DEBUG`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L137) `#endif`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L252) `#ifdef _DEBUG`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L254) `#endif`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L269) `#ifdef _DEBUG`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L271) `#endif`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L292) `#ifdef _DEBUG`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L294) `#endif`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L307) `#ifdef _DEBUG`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L309) `#endif`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L321) `#ifdef _DEBUG`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L323) `#endif`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L382) `#ifdef _DEBUG`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L384) `#endif`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L424) `#ifdef _DEBUG`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L426) `#endif`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L441) `#ifdef _DEBUG`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L443) `#endif`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L695) `#endif`

## Function list
- [L32–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L32-L60) `void GetThreadInfo(gcroot<Thread^> gcThread, DWORD& dwThreadID, PWSTR pszThreadName, DWORD dwThreadNameSize)` → [`GetThreadInfo`](../../symbols/e8.md#sym-e884d92c07a77e24e4b47d6f675ed2d5bbb550c8)
- [L62–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L62-L90) `void GetAppDomainInfo(DWORD& dwAppDomainID, PWSTR pszAppDomainName, DWORD dwAppDomainSize)` → [`GetAppDomainInfo`](../../symbols/4e.md#sym-4e43c0b9955db7b845a0c15da79f48b692b26974)
- [L213–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L213-L219) `gcroot<StackFrameEnumerator^> EnumStackFrames(void)` → [`EnumStackFrames`](../../symbols/c2.md#sym-c288350b79a634cb920ec48a27bfba084074c760)
- [L249–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L249-L256) `void InitStackTrace(gcroot<StackFrameEnumerator^> gcStackFrameEnumerator)` → [`InitStackTrace`](../../symbols/cb.md#sym-cb2e88f232ecf641a344e95323f8f4f8b2851734)
- [L258–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L258-L262) `bool GetFirstStackTraceEntry(gcroot<StackFrameEnumerator^> gcStackFrameEnumerator, CNetStackTrace::CNetStackTraceEntry& rEntry)` → [`GetFirstStackTraceEntry`](../../symbols/35.md#sym-359611331c837668241d05ba43528aa07e08405b)
- [L264–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L264-L283) `bool GetNextStackTraceEntry(gcroot<StackFrameEnumerator^> gcStackFrameEnumerator, CNetStackTrace::CNetStackTraceEntry& rEntry)` → [`GetNextStackTraceEntry`](../../symbols/3f.md#sym-3f423c8c85f1e43d6a6c70561d2942c9f04ff95f)
- [L285–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L285-L340) `bool GetErrorInfo(gcroot<StackFrameEnumerator^> gcStackFrameEnumerator, CNetStackTrace::CNetErrorInfo& rErrorInfo)` → [`GetErrorInfo`](../../symbols/5f.md#sym-5f60c892589bc348c4b47f20e5eb760cf90a96e9)
- [L342–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L342-L364) `void GetNetVersion(PWSTR pszNetVersion, DWORD dwNetVersionSize)` → [`GetNetVersion`](../../symbols/3e.md#sym-3e8b1135bfbf2eb50856472aad2c3ca618c676e3)
- [L366–378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L366-L378) `gcroot<AssemblyEnumerator^> EnumAssemblies(void)` → [`EnumAssemblies`](../../symbols/ea.md#sym-ea239faddb4d5cbab89efd2aecf359d6de2e46fe)
- [L421–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L421-L428) `void InitAssemblies(gcroot<AssemblyEnumerator^> gcAssemblyEnumerator)` → [`InitAssemblies`](../../symbols/97.md#sym-97ea103898bdef304fdb91c216242afa72874098)
- [L430–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L430-L434) `bool GetFirstAssembly(gcroot<AssemblyEnumerator^> gcAssemblyEnumerator, CNetAssemblies::CAssemblyInfo& rAssemblyInfo)` → [`GetFirstAssembly`](../../symbols/6a.md#sym-6a5231fcc5301b84218eb435ca7542fe2f53d0d1)
- [L436–455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L436-L455) `bool GetNextAssembly(gcroot<AssemblyEnumerator^> gcAssemblyEnumerator, CNetAssemblies::CAssemblyInfo& rAssemblyInfo)` → [`GetNextAssembly`](../../symbols/66.md#sym-667064a20c17de516cd8796140bf8fe1c569787e)
- [L457–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L457-L469) `bool ReadVersionInfo(void)` → [`ReadVersionInfo`](../../symbols/b4.md#sym-b4c28c582b99059d00931b336ccc5be61408aba3)
- [L471–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L471-L481) `void FireBeforeUnhandledExceptionEvent(void)` → [`FireBeforeUnhandledExceptionEvent`](../../symbols/9b.md#sym-9baec6f33b9d05aad56a7a5849ddb06b69133aeb)
- [L483–493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L483-L493) `void FireAfterUnhandledExceptionEvent(void)` → [`FireAfterUnhandledExceptionEvent`](../../symbols/75.md#sym-75c3008da7fc71608f8709b78f292a784b23e662)
- [L495–509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L495-L509) `void FlushTraceListeners(void)` → [`FlushTraceListeners`](../../symbols/9d.md#sym-9de7fff414cbdb39bf31e9bab5f08fb81a557807)
- [L511–514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L511-L514) `gcroot<Thread^> GetCurrentThread(void)` → [`GetCurrentThread`](../../symbols/a7.md#sym-a773ce8fd63234b6aa2ed71c87648ed0cbf9263a)
- [L520–532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L520-L532) `CNetStackTrace::CNetStackTraceEntry::CNetStackTraceEntry(void)` → [`CNetStackTraceEntry`](../../symbols/83.md#sym-83c5a5ae23ba1acc8c44bc1d589c73ec1c6114d7)
- [L534–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L534-L542) `CNetStackTrace::CNetErrorInfo::CNetErrorInfo(void)` → [`CNetErrorInfo`](../../symbols/b1.md#sym-b12603784091b790d85a522116d1d562f5f6298d)
- [L544–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L544-L589) `void CNetStackTrace::GetStackTraceString(const CNetStackTraceEntry& rEntry, CUTF8EncStream& rEncStream)` → [`GetStackTraceString`](../../symbols/d8.md#sym-d893b8b8094d2e43f3e5db1655795f7574a93fbd)
- [L591–595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L591-L595) `bool CNetStackTrace::GetFirstStackTraceString(CUTF8EncStream& rEncStream)` → [`GetFirstStackTraceString`](../../symbols/fd.md#sym-fdc8c8790fbf45d95d4e0f74b4f3c4942e5e5fe1)
- [L597–604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L597-L604) `bool CNetStackTrace::GetNextStackTraceString(CUTF8EncStream& rEncStream)` → [`GetNextStackTraceString`](../../symbols/67.md#sym-67fc72eee86953f887a3c41b22c704bbb110ace5)
- [L606–678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L606-L678) `void CNetStackTrace::GetErrorString(CStrStream& rStream)` → [`GetErrorString`](../../symbols/0a.md#sym-0af12959a759bbd4d81af7dd2691c5186d8b3383)
- [L680–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L680-L685) `void CNetStackTrace::GetErrorString(CUTF8EncStream& rEncStream)` → [`GetErrorString`](../../symbols/0a.md#sym-0af12959a759bbd4d81af7dd2691c5186d8b3383)
- [L687–693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L687-L693) `CNetAssemblies::CAssemblyInfo::CAssemblyInfo(void)` → [`CAssemblyInfo`](../../symbols/ae.md#sym-aeb9fc8f93db1dbf6478b4477d16ffa8af0cfcce)

### GetThreadInfo — [L32–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L32-L60)

`void GetThreadInfo(gcroot<Thread^> gcThread, DWORD& dwThreadID, PWSTR pszThreadName, DWORD dwThreadNameSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L32) **binary_expression** `Thread^`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L34) **try_statement** `try`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L36) **assignment_expression** `thread = gcThread`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L36) **binary_expression** `Thread^ thread = gcThread`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L38) **binary_expression** `thread != nullptr`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L38) **call_expression** `Debug::Assert(thread != nullptr)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L40) **assignment_expression** `dwThreadID = thread->ManagedThreadId`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L41) **binary_expression** `dwThreadNameSize > 0`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L41) **if_statement** `if (dwThreadNameSize > 0)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L43) **assignment_expression** `threadName = thread->Name`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L43) **binary_expression** `String^ threadName = thread->Name`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L44) **binary_expression** `threadName != nullptr`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L44) **if_statement** `if (threadName != nullptr)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L47) **call_expression** `wcscpy_s(pszThreadName, dwThreadNameSize, wstrThreadName)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L50) **assignment_expression** `*pszThreadName = L"<string>"`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L53) **catch_clause** `catch (Exception^ exception)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L55) **call_expression** `Debug::WriteLine(exception)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L56) **assignment_expression** `dwThreadID = MAXDWORD`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L57) **binary_expression** `dwThreadNameSize > 0`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L57) **if_statement** `if (dwThreadNameSize > 0)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L58) **assignment_expression** `*pszThreadName = L"<string>"`

### GetAppDomainInfo — [L62–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L62-L90)

`void GetAppDomainInfo(DWORD& dwAppDomainID, PWSTR pszAppDomainName, DWORD dwAppDomainSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L64) **try_statement** `try`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L66) **assignment_expression** `appDomain = AppDomain::CurrentDomain`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L66) **binary_expression** `AppDomain^ appDomain = AppDomain::CurrentDomain`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L68) **binary_expression** `appDomain != nullptr`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L68) **call_expression** `Debug::Assert(appDomain != nullptr)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L70) **assignment_expression** `dwAppDomainID = appDomain->Id`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L71) **binary_expression** `dwAppDomainSize > 0`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L71) **if_statement** `if (dwAppDomainSize > 0)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L73) **assignment_expression** `appDomainName = appDomain->FriendlyName`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L73) **binary_expression** `String^ appDomainName = appDomain->FriendlyName`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L74) **binary_expression** `appDomainName != nullptr`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L74) **if_statement** `if (appDomainName != nullptr)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L77) **call_expression** `wcscpy_s(pszAppDomainName, dwAppDomainSize, wstrAppDomainName)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L80) **assignment_expression** `*pszAppDomainName = L"<string>"`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L83) **catch_clause** `catch (Exception^ exception)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L85) **call_expression** `Debug::WriteLine(exception)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L86) **assignment_expression** `dwAppDomainID = MAXDWORD`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L87) **binary_expression** `dwAppDomainSize > 0`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L87) **if_statement** `if (dwAppDomainSize > 0)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L88) **assignment_expression** `*pszAppDomainName = L"<string>"`

### EnumStackFrames — [L213–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L213-L219)

`gcroot<StackFrameEnumerator^> EnumStackFrames(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L213) **binary_expression** `StackFrameEnumerator^`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L215) **call_expression** `IsNetException()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L215) **if_statement** `if (IsNetException())`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L216) **call_expression** `EnumStackFrames(ExceptionHandler::Exception)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L216) **return_statement** `return EnumStackFrames(ExceptionHandler::Exception);`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L218) **call_expression** `EnumStackFrames(Thread::CurrentThread)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L218) **return_statement** `return EnumStackFrames(Thread::CurrentThread);`

### InitStackTrace — [L249–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L249-L256)

`void InitStackTrace(gcroot<StackFrameEnumerator^> gcStackFrameEnumerator)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L249) **binary_expression** `StackFrameEnumerator^`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L251) **assignment_expression** `stackFrameEnumerator = gcStackFrameEnumerator`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L251) **binary_expression** `StackFrameEnumerator^ stackFrameEnumerator = gcStackFrameEnumerator`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L253) **binary_expression** `stackFrameEnumerator != nullptr`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L253) **call_expression** `Debug::Assert(stackFrameEnumerator != nullptr)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L255) **call_expression** `stackFrameEnumerator->InitStackTrace()`

### GetFirstStackTraceEntry — [L258–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L258-L262)

`bool GetFirstStackTraceEntry(gcroot<StackFrameEnumerator^> gcStackFrameEnumerator, CNetStackTrace::CNetStackTraceEntry& rEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L258) **binary_expression** `StackFrameEnumerator^`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L260) **call_expression** `InitStackTrace(gcStackFrameEnumerator)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L261) **call_expression** `GetNextStackTraceEntry(gcStackFrameEnumerator, rEntry)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L261) **return_statement** `return GetNextStackTraceEntry(gcStackFrameEnumerator, rEntry);`

### GetNextStackTraceEntry — [L264–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L264-L283)

`bool GetNextStackTraceEntry(gcroot<StackFrameEnumerator^> gcStackFrameEnumerator, CNetStackTrace::CNetStackTraceEntry& rEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L264) **binary_expression** `StackFrameEnumerator^`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L266) **try_statement** `try`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L268) **assignment_expression** `stackFrameEnumerator = gcStackFrameEnumerator`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L268) **binary_expression** `StackFrameEnumerator^ stackFrameEnumerator = gcStackFrameEnumerator`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L270) **binary_expression** `stackFrameEnumerator != nullptr`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L270) **call_expression** `Debug::Assert(stackFrameEnumerator != nullptr)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L272) **assignment_expression** `stackFrame = stackFrameEnumerator->GetNextStackTraceEntry()`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L272) **binary_expression** `StackFrame^ stackFrame = stackFrameEnumerator->GetNextStackTraceEntry()`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L272) **call_expression** `stackFrameEnumerator->GetNextStackTraceEntry()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L273) **binary_expression** `stackFrame == nullptr`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L273) **if_statement** `if (stackFrame == nullptr)`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L274) **return_statement** `return false;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L275) **call_expression** `GetStackTraceEntry(stackFrame, rEntry)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L276) **return_statement** `return true;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L278) **catch_clause** `catch (Exception^ exception)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L280) **call_expression** `Debug::WriteLine(exception)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L281) **return_statement** `return false;`

### GetErrorInfo — [L285–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L285-L340)

`bool GetErrorInfo(gcroot<StackFrameEnumerator^> gcStackFrameEnumerator, CNetStackTrace::CNetErrorInfo& rErrorInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L285) **binary_expression** `StackFrameEnumerator^`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L287) **try_statement** `try`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L289) **call_expression** `GetFirstStackTraceEntry(gcStackFrameEnumerator, rErrorInfo)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L289) **if_statement** `if (! GetFirstStackTraceEntry(gcStackFrameEnumerator, rErrorInfo))`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L289) **unary_expression** `! GetFirstStackTraceEntry(gcStackFrameEnumerator, rErrorInfo)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L290) **return_statement** `return false;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L291) **assignment_expression** `exception = ExceptionHandler::Exception`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L291) **binary_expression** `Exception^ exception = ExceptionHandler::Exception`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L293) **binary_expression** `exception != nullptr`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L293) **call_expression** `Debug::Assert(exception != nullptr)`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L295) **assignment_expression** `type = exception->GetType()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L295) **binary_expression** `Type^ type = exception->GetType()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L295) **call_expression** `exception->GetType()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L296) **call_expression** `PtrToStringChars(type->Name)`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L296) **init_declarator** `wstrException(PtrToStringChars(type->Name))`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L297) **call_expression** `countof(rErrorInfo.m_szException)`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L297) **call_expression** `wcscpy_s(rErrorInfo.m_szException, countof(rErrorInfo.m_szException), wstrException)`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L298) **assignment_expression** `message = exception->Message`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L298) **binary_expression** `String^ message = exception->Message`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L299) **binary_expression** `message != nullptr`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L299) **if_statement** `if (message != nullptr)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L302) **call_expression** `countof(rErrorInfo.m_szMessage)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L302) **call_expression** `wcscpy_s(rErrorInfo.m_szMessage, countof(rErrorInfo.m_szMessage), wstrMessage)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L305) **assignment_expression** `*rErrorInfo.m_szMessage = L"<string>"`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L306) **assignment_expression** `process = Process::GetCurrentProcess()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L306) **binary_expression** `Process^ process = Process::GetCurrentProcess()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L306) **call_expression** `Process::GetCurrentProcess()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L308) **binary_expression** `process != nullptr`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L308) **call_expression** `Debug::Assert(process != nullptr)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L310) **call_expression** `_ultow_s(process->Id, rErrorInfo.m_szProcessID, countof(rErrorInfo.m_szProcessID))`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L310) **call_expression** `countof(rErrorInfo.m_szProcessID)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L312) **assignment_expression** `processName = Path::GetFileName(process->MainModule->ModuleName)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L312) **binary_expression** `String^ processName = Path::GetFileName(process->MainModule->ModuleName)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L312) **call_expression** `Path::GetFileName(process->MainModule->ModuleName)`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L313) **binary_expression** `processName != nullptr`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L313) **if_statement** `if (processName != nullptr)`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L316) **call_expression** `countof(rErrorInfo.m_szProcessName)`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L316) **call_expression** `wcscpy_s(rErrorInfo.m_szProcessName, countof(rErrorInfo.m_szProcessName), wstrProcessName)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L319) **assignment_expression** `*rErrorInfo.m_szProcessName = L"<string>"`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L320) **assignment_expression** `appDomain = AppDomain::CurrentDomain`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L320) **binary_expression** `AppDomain^ appDomain = AppDomain::CurrentDomain`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L322) **binary_expression** `appDomain != nullptr`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L322) **call_expression** `Debug::Assert(appDomain != nullptr)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L324) **assignment_expression** `appDomainName = appDomain->FriendlyName`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L324) **binary_expression** `String^ appDomainName = appDomain->FriendlyName`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L325) **binary_expression** `appDomainName != nullptr`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L325) **if_statement** `if (appDomainName != nullptr)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L328) **call_expression** `countof(rErrorInfo.m_szAppDomainName)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L328) **call_expression** `wcscpy_s(rErrorInfo.m_szAppDomainName, countof(rErrorInfo.m_szAppDomainName), wstrAppDomainName)`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L331) **assignment_expression** `*rErrorInfo.m_szAppDomainName = L"<string>"`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L332) **call_expression** `_ultow_s(appDomain->Id, rErrorInfo.m_szAppDomainID, countof(rErrorInfo.m_szAppDomainID))`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L332) **call_expression** `countof(rErrorInfo.m_szAppDomainID)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L333) **return_statement** `return true;`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L335) **catch_clause** `catch (Exception^ exception)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L337) **call_expression** `Debug::WriteLine(exception)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L338) **return_statement** `return false;`

### GetNetVersion — [L342–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L342-L364)

`void GetNetVersion(PWSTR pszNetVersion, DWORD dwNetVersionSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L344) **try_statement** `try`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L346) **binary_expression** `dwNetVersionSize > 0`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L346) **if_statement** `if (dwNetVersionSize > 0)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L348) **assignment_expression** `version = Environment::Version`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L348) **binary_expression** `Version^ version = Environment::Version`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L349) **binary_expression** `version != nullptr`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L349) **if_statement** `if (version != nullptr)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L351) **call_expression** `PtrToStringChars(version->ToString())`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L351) **call_expression** `version->ToString()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L351) **init_declarator** `wstrNetVersion(PtrToStringChars(version->ToString()))`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L352) **call_expression** `wcscpy_s(pszNetVersion, dwNetVersionSize, wstrNetVersion)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L355) **assignment_expression** `*pszNetVersion = L"<string>"`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L358) **catch_clause** `catch (Exception^ exception)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L360) **call_expression** `Debug::WriteLine(exception)`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L361) **binary_expression** `dwNetVersionSize > 0`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L361) **if_statement** `if (dwNetVersionSize > 0)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L362) **assignment_expression** `*pszNetVersion = L"<string>"`

### EnumAssemblies — [L366–378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L366-L378)

`gcroot<AssemblyEnumerator^> EnumAssemblies(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L366) **binary_expression** `AssemblyEnumerator^`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L368) **assignment_expression** `assemblyEnumerator = nullptr`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L368) **binary_expression** `AssemblyEnumerator^ assemblyEnumerator = nullptr`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L369) **try_statement** `try`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L371) **assignment_expression** `assemblyEnumerator = gcnew AssemblyEnumerator()`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L371) **call_expression** `AssemblyEnumerator()`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L373) **catch_clause** `catch (Exception^ exception)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L375) **call_expression** `Debug::WriteLine(exception)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L377) **binary_expression** `AssemblyEnumerator^`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L377) **call_expression** `gcroot<AssemblyEnumerator^>(assemblyEnumerator)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L377) **return_statement** `return gcroot<AssemblyEnumerator^>(assemblyEnumerator);`

### InitAssemblies — [L421–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L421-L428)

`void InitAssemblies(gcroot<AssemblyEnumerator^> gcAssemblyEnumerator)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L421) **binary_expression** `AssemblyEnumerator^`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L423) **assignment_expression** `assemblyEnumerator = gcAssemblyEnumerator`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L423) **binary_expression** `AssemblyEnumerator^ assemblyEnumerator = gcAssemblyEnumerator`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L425) **binary_expression** `assemblyEnumerator != nullptr`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L425) **call_expression** `Debug::Assert(assemblyEnumerator != nullptr)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L427) **call_expression** `assemblyEnumerator->InitAssemblies()`

### GetFirstAssembly — [L430–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L430-L434)

`bool GetFirstAssembly(gcroot<AssemblyEnumerator^> gcAssemblyEnumerator, CNetAssemblies::CAssemblyInfo& rAssemblyInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L430) **binary_expression** `AssemblyEnumerator^`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L432) **call_expression** `InitAssemblies(gcAssemblyEnumerator)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L433) **call_expression** `GetNextAssembly(gcAssemblyEnumerator, rAssemblyInfo)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L433) **return_statement** `return GetNextAssembly(gcAssemblyEnumerator, rAssemblyInfo);`

### GetNextAssembly — [L436–455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L436-L455)

`bool GetNextAssembly(gcroot<AssemblyEnumerator^> gcAssemblyEnumerator, CNetAssemblies::CAssemblyInfo& rAssemblyInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L436) **binary_expression** `AssemblyEnumerator^`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L438) **try_statement** `try`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L440) **assignment_expression** `assemblyEnumerator = gcAssemblyEnumerator`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L440) **binary_expression** `AssemblyEnumerator^ assemblyEnumerator = gcAssemblyEnumerator`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L442) **binary_expression** `assemblyEnumerator != nullptr`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L442) **call_expression** `Debug::Assert(assemblyEnumerator != nullptr)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L444) **assignment_expression** `assembly = assemblyEnumerator->GetNextAssembly()`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L444) **binary_expression** `Assembly^ assembly = assemblyEnumerator->GetNextAssembly()`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L444) **call_expression** `assemblyEnumerator->GetNextAssembly()`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L445) **binary_expression** `assembly == nullptr`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L445) **if_statement** `if (assembly == nullptr)`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L446) **return_statement** `return false;`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L447) **call_expression** `GetAssemblyInfo(assembly, rAssemblyInfo)`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L448) **return_statement** `return true;`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L450) **catch_clause** `catch (Exception^ exception)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L452) **call_expression** `Debug::WriteLine(exception)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L453) **return_statement** `return false;`

### ReadVersionInfo — [L457–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L457-L469)

`bool ReadVersionInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L459) **try_statement** `try`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L461) **call_expression** `ExceptionHandler::ReadVersionInfo()`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L462) **return_statement** `return true;`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L464) **catch_clause** `catch (Exception^ exception)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L466) **call_expression** `Debug::WriteLine(exception)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L467) **return_statement** `return false;`

### FireBeforeUnhandledExceptionEvent — [L471–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L471-L481)

`void FireBeforeUnhandledExceptionEvent(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L473) **try_statement** `try`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L475) **call_expression** `ExceptionHandler::FireBeforeUnhandledExceptionEvent()`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L477) **catch_clause** `catch (Exception^ exception)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L479) **call_expression** `Debug::WriteLine(exception)`

### FireAfterUnhandledExceptionEvent — [L483–493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L483-L493)

`void FireAfterUnhandledExceptionEvent(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L485) **try_statement** `try`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L487) **call_expression** `ExceptionHandler::FireAfterUnhandledExceptionEvent()`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L489) **catch_clause** `catch (Exception^ exception)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L491) **call_expression** `Debug::WriteLine(exception)`

### FlushTraceListeners — [L495–509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L495-L509)

`void FlushTraceListeners(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L497) **try_statement** `try`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L499) **call_expression** `Trace::Close()`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L500) **call_expression** `Trace::Listeners->Clear()`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L501) **call_expression** `Debug::Close()`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L502) **call_expression** `Debug::Listeners->Clear()`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L503) **call_expression** `Debug::Listeners->Add(gcnew DefaultTraceListener())`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L503) **call_expression** `DefaultTraceListener()`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L505) **catch_clause** `catch (Exception^ exception)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L507) **call_expression** `Debug::WriteLine(exception)`

### GetCurrentThread — [L511–514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L511-L514)

`gcroot<Thread^> GetCurrentThread(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L511) **binary_expression** `Thread^`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L513) **binary_expression** `Thread^`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L513) **call_expression** `gcroot<Thread^>(Thread::CurrentThread)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L513) **return_statement** `return gcroot<Thread^>(Thread::CurrentThread);`

### CNetStackTrace::CNetStackTraceEntry::CNetStackTraceEntry — [L520–532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L520-L532)

`CNetStackTrace::CNetStackTraceEntry::CNetStackTraceEntry(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L522) **assignment_expression** `*m_szAssembly = L"<string>"`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L523) **assignment_expression** `*m_szILOffset = L"<string>"`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L524) **assignment_expression** `*m_szNativeOffset = L"<string>"`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L525) **assignment_expression** `*m_szType = L"<string>"`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L526) **assignment_expression** `*m_szMethod = L"<string>"`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L527) **assignment_expression** `*m_szMethodSignature = L"<string>"`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L528) **assignment_expression** `*m_szSourceFile = L"<string>"`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L529) **assignment_expression** `*m_szLineNumber = L"<string>"`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L530) **assignment_expression** `*m_szColumnNumber = L"<string>"`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L531) **assignment_expression** `*m_szLineInfo = L"<string>"`

### CNetStackTrace::CNetErrorInfo::CNetErrorInfo — [L534–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L534-L542)

`CNetStackTrace::CNetErrorInfo::CNetErrorInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L536) **assignment_expression** `*m_szException = L"<string>"`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L537) **assignment_expression** `*m_szMessage = L"<string>"`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L538) **assignment_expression** `*m_szAppDomainName = L"<string>"`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L539) **assignment_expression** `*m_szAppDomainID = L"<string>"`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L540) **assignment_expression** `*m_szProcessName = L"<string>"`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L541) **assignment_expression** `*m_szProcessID = L"<string>"`

### CNetStackTrace::GetStackTraceString — [L544–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L544-L589)

`void CNetStackTrace::GetStackTraceString(const CNetStackTraceEntry& rEntry, CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L546) **if_statement** `if (*rEntry.m_szAssembly)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L548) **call_expression** `rEncStream.WriteByte("<string>")`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L549) **call_expression** `rEncStream.WriteUTF8Bin(rEntry.m_szAssembly)`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L550) **call_expression** `rEncStream.WriteByte("<string>")`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L553) **binary_expression** `*rEntry.m_szILOffset \|\| *rEntry.m_szNativeOffset`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L553) **if_statement** `if (*rEntry.m_szILOffset \|\| *rEntry.m_szNativeOffset)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L555) **call_expression** `rEncStream.WriteAscii("<string>")`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L556) **if_statement** `if (*rEntry.m_szILOffset)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L558) **call_expression** `rEncStream.WriteAscii("<string>")`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L559) **call_expression** `rEncStream.WriteUTF8Bin(rEntry.m_szILOffset)`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L562) **if_statement** `if (*rEntry.m_szNativeOffset)`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L564) **if_statement** `if (*rEntry.m_szILOffset)`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L565) **call_expression** `rEncStream.WriteByte("<string>")`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L566) **call_expression** `rEncStream.WriteAscii("<string>")`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L567) **call_expression** `rEncStream.WriteUTF8Bin(rEntry.m_szNativeOffset)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L571) **if_statement** `if (*rEntry.m_szMethodSignature)`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L573) **call_expression** `rEncStream.WriteAscii("<string>")`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L574) **call_expression** `rEncStream.WriteUTF8Bin(rEntry.m_szMethodSignature)`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L577) **if_statement** `if (*rEntry.m_szSourceFile)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L579) **call_expression** `rEncStream.WriteAscii("<string>")`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L580) **call_expression** `rEncStream.WriteUTF8Bin(rEntry.m_szSourceFile)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L581) **call_expression** `rEncStream.WriteByte("<string>")`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L584) **if_statement** `if (*rEntry.m_szLineInfo)`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L586) **call_expression** `rEncStream.WriteAscii("<string>")`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L587) **call_expression** `rEncStream.WriteUTF8Bin(rEntry.m_szLineInfo)`

### CNetStackTrace::GetFirstStackTraceString — [L591–595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L591-L595)

`bool CNetStackTrace::GetFirstStackTraceString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L593) **call_expression** `InitStackTrace()`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L594) **call_expression** `GetNextStackTraceString(rEncStream)`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L594) **return_statement** `return GetNextStackTraceString(rEncStream);`

### CNetStackTrace::GetNextStackTraceString — [L597–604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L597-L604)

`bool CNetStackTrace::GetNextStackTraceString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L600) **call_expression** `GetNextStackTraceEntry(Entry)`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L600) **if_statement** `if (! GetNextStackTraceEntry(Entry))`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L600) **unary_expression** `! GetNextStackTraceEntry(Entry)`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L601) **return_statement** `return false;`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L602) **call_expression** `GetStackTraceString(Entry, rEncStream)`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L603) **return_statement** `return true;`

### CNetStackTrace::GetErrorString — [L606–678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L606-L678)

`void CNetStackTrace::GetErrorString(CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L609) **call_expression** `GetErrorInfo(ErrorInfo)`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L609) **if_statement** `if (! GetErrorInfo(ErrorInfo))`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L609) **unary_expression** `! GetErrorInfo(ErrorInfo)`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L611) **binary_expression** `rStream << L"<string>"`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L612) **return_statement** `return;`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L615) **binary_expression** `*ErrorInfo.m_szAppDomainName && _wcsicmp(ErrorInfo.m_szAppDomainName, ErrorInfo.m_szProcessName) != 0`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L615) **binary_expression** `_wcsicmp(ErrorInfo.m_szAppDomainName, ErrorInfo.m_szProcessName) != 0`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L615) **call_expression** `_wcsicmp(ErrorInfo.m_szAppDomainName, ErrorInfo.m_szProcessName)`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L615) **if_statement** `if (*ErrorInfo.m_szAppDomainName && _wcsicmp(ErrorInfo.m_szAppDomainName, ErrorInfo.m_szProcessName) != 0)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L617) **binary_expression** `rStream << L"<string>"`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L618) **binary_expression** `rStream << ErrorInfo.m_szAppDomainName`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L619) **binary_expression** `rStream << L"<string>"`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L622) **binary_expression** `rStream << ErrorInfo.m_szProcessName`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L623) **binary_expression** `rStream << L"<string>"`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L624) **binary_expression** `rStream << ErrorInfo.m_szException`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L626) **init_declarator** `wszStandardExceptionPrefix[] = L"<string>"`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L627) **binary_expression** `countof(wszStandardExceptionPrefix) - 1`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L627) **call_expression** `countof(wszStandardExceptionPrefix)`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L627) **init_declarator** `dwStandardExceptionPrefixLength = countof(wszStandardExceptionPrefix) - 1`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L628) **binary_expression** `*ErrorInfo.m_szMessage && wcsncmp(ErrorInfo.m_szMessage, wszStandardExceptionPrefix, dwStandardExceptionPrefixLength) != 0`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L628) **binary_expression** `wcsncmp(ErrorInfo.m_szMessage, wszStandardExceptionPrefix, dwStandardExceptionPrefixLength) != 0`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L628) **call_expression** `wcsncmp(ErrorInfo.m_szMessage, wszStandardExceptionPrefix, dwStandardExceptionPrefixLength)`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L628) **if_statement** `if (*ErrorInfo.m_szMessage && wcsncmp(ErrorInfo.m_szMessage, wszStandardExceptionPrefix, dwStandardExceptionPrefixLength) != 0)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L630) **binary_expression** `rStream << L"<string>"`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L631) **binary_expression** `rStream << ErrorInfo.m_szMessage`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L632) **binary_expression** `rStream << L"<string>"`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L635) **if_statement** `if (*ErrorInfo.m_szAssembly)`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L637) **binary_expression** `rStream << L"<string>"`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L638) **binary_expression** `rStream << ErrorInfo.m_szAssembly`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L639) **binary_expression** `rStream << L"<string>"`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L642) **binary_expression** `*ErrorInfo.m_szILOffset \|\| *ErrorInfo.m_szNativeOffset`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L642) **if_statement** `if (*ErrorInfo.m_szILOffset \|\| *ErrorInfo.m_szNativeOffset)`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L644) **binary_expression** `rStream << L"<string>"`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L645) **if_statement** `if (*ErrorInfo.m_szILOffset)`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L647) **binary_expression** `rStream << L"<string>"`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L648) **binary_expression** `rStream << ErrorInfo.m_szILOffset`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L651) **if_statement** `if (*ErrorInfo.m_szNativeOffset)`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L653) **if_statement** `if (*ErrorInfo.m_szILOffset)`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L654) **binary_expression** `rStream << L"<string>"`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L655) **binary_expression** `rStream << L"<string>"`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L656) **binary_expression** `rStream << ErrorInfo.m_szNativeOffset`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L660) **if_statement** `if (*ErrorInfo.m_szMethodSignature)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L662) **binary_expression** `rStream << _T("<string>")`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L662) **call_expression** `_T("<string>")`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L663) **binary_expression** `rStream << ErrorInfo.m_szMethodSignature`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L666) **if_statement** `if (*ErrorInfo.m_szSourceFile)`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L668) **binary_expression** `rStream << L"<string>"`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L669) **binary_expression** `rStream << ErrorInfo.m_szSourceFile`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L670) **binary_expression** `rStream << L"<string>"`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L672) **if_statement** `if (*ErrorInfo.m_szLineInfo)`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L674) **binary_expression** `rStream << L"<string>"`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L675) **binary_expression** `rStream << ErrorInfo.m_szLineInfo`

### CNetStackTrace::GetErrorString — [L680–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L680-L685)

`void CNetStackTrace::GetErrorString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L682) **init_declarator** `Stream(1024)`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L683) **call_expression** `GetErrorString(Stream)`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L684) **call_expression** `rEncStream.WriteUTF8Bin(Stream)`

### CNetAssemblies::CAssemblyInfo::CAssemblyInfo — [L687–693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L687-L693)

`CNetAssemblies::CAssemblyInfo::CAssemblyInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L689) **assignment_expression** `*m_szName = L"<string>"`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L690) **assignment_expression** `*m_szVersion = L"<string>"`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L691) **assignment_expression** `*m_szFileVersion = L"<string>"`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L692) **assignment_expression** `*m_szCodeBase = L"<string>"`

## Global, member initializer and inline expression evidence
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L92) **binary_expression** `MethodBase^ method`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L92) **init_declarator** `GetMethodSignature(MethodBase^ method, bool addType)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L94) **init_declarator** `memberType = method->MemberType`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L95) **binary_expression** `(unsigned)(memberType & (MemberTypes::Constructor \| MemberTypes::Method)) == 0`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L95) **binary_expression** `MemberTypes::Constructor \| MemberTypes::Method`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L95) **binary_expression** `memberType & (MemberTypes::Constructor \| MemberTypes::Method)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L95) **cast_expression** `(unsigned)(memberType & (MemberTypes::Constructor \| MemberTypes::Method))`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L95) **if_statement** `if ((unsigned)(memberType & (MemberTypes::Constructor \| MemberTypes::Method)) == 0)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L96) **return_statement** `return nullptr;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L97) **assignment_expression** `signature = gcnew StringBuilder()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L97) **binary_expression** `StringBuilder^ signature = gcnew StringBuilder()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L97) **call_expression** `StringBuilder()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L98) **binary_expression** `(unsigned)(memberType & MemberTypes::Method) != 0`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L98) **binary_expression** `memberType & MemberTypes::Method`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L98) **cast_expression** `(unsigned)(memberType & MemberTypes::Method)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L98) **if_statement** `if ((unsigned)(memberType & MemberTypes::Method) != 0)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L100) **binary_expression** `MethodInfo^`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L100) **call_expression** `safe_cast<MethodInfo^>(method)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L100) **call_expression** `signature->Append((safe_cast<MethodInfo^>(method))->ReturnType)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L101) **call_expression** `signature->Append(L"<string>")`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L103) **if_statement** `if (addType)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L105) **assignment_expression** `type = method->DeclaringType`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L105) **binary_expression** `Type^ type = method->DeclaringType`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L106) **binary_expression** `type != nullptr`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L106) **if_statement** `if (type != nullptr)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L108) **call_expression** `signature->Append(type)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L109) **call_expression** `signature->Append(L"<string>")`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L112) **call_expression** `signature->Append(method->Name)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L113) **call_expression** `signature->Append(L"<string>")`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L114) **assignment_expression** `parameters = method->GetParameters()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L114) **binary_expression** `ParameterInfo^`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L114) **binary_expression** `array<ParameterInfo^>^ parameters = method->GetParameters()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L114) **call_expression** `method->GetParameters()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L115) **init_declarator** `count = parameters->Length`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L116) **binary_expression** `index < count`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L116) **for_statement** `for (int index = 0; index < count; ++index)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L116) **init_declarator** `index = 0`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L116) **update_expression** `++index`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L118) **assignment_expression** `parameter = parameters[index]`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L118) **binary_expression** `ParameterInfo^ parameter = parameters[index]`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L119) **binary_expression** `index > 0`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L119) **if_statement** `if (index > 0)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L120) **call_expression** `signature->Append(L"<string>")`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L121) **call_expression** `signature->Append(parameter->ParameterType)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L122) **assignment_expression** `paramName = parameter->Name`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L122) **binary_expression** `String^ paramName = parameter->Name`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L123) **binary_expression** `paramName != nullptr`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L123) **if_statement** `if (paramName != nullptr)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L125) **call_expression** `signature->Append(L"<string>")`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L126) **call_expression** `signature->Append(paramName)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L129) **call_expression** `signature->Append(L"<string>")`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L130) **call_expression** `signature->ToString()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L130) **return_statement** `return signature->ToString();`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L133) **binary_expression** `CNetStackTrace::CNetStackTraceEntry& rEntry`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L133) **binary_expression** `StackFrame^ stackFrame`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L133) **init_declarator** `GetStackTraceEntry(StackFrame^ stackFrame, CNetStackTrace::CNetStackTraceEntry& rEntry)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L136) **binary_expression** `stackFrame != nullptr`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L136) **call_expression** `Debug::Assert(stackFrame != nullptr)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L138) **assignment_expression** `method = stackFrame->GetMethod()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L138) **binary_expression** `MethodBase^ method = stackFrame->GetMethod()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L138) **call_expression** `stackFrame->GetMethod()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L139) **assignment_expression** `module = method->Module`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L139) **binary_expression** `Module^ module = method->Module`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L140) **assignment_expression** `assembly = module->Assembly`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L140) **binary_expression** `Assembly^ assembly = module->Assembly`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L141) **assignment_expression** `assemblyName = assembly != nullptr ? assembly->GetName() : nullptr`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L141) **binary_expression** `AssemblyName^ assemblyName = assembly != nullptr ? assembly->GetName() : nullptr`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L141) **binary_expression** `assembly != nullptr`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L141) **call_expression** `assembly->GetName()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L141) **conditional_expression** `assembly != nullptr ? assembly->GetName() : nullptr`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L142) **assignment_expression** `assemblyNameString = assemblyName != nullptr ? assemblyName->Name : nullptr`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L142) **binary_expression** `String^ assemblyNameString = assemblyName != nullptr ? assemblyName->Name : nullptr`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L142) **binary_expression** `assemblyName != nullptr`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L142) **conditional_expression** `assemblyName != nullptr ? assemblyName->Name : nullptr`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L143) **binary_expression** `assemblyNameString != nullptr`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L143) **if_statement** `if (assemblyNameString != nullptr)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L146) **call_expression** `countof(rEntry.m_szAssembly)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L146) **call_expression** `wcscpy_s(rEntry.m_szAssembly, countof(rEntry.m_szAssembly), wstrAssembly)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L149) **assignment_expression** `*rEntry.m_szAssembly = L"<string>"`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L150) **call_expression** `stackFrame->GetILOffset()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L150) **init_declarator** `ilOffset = stackFrame->GetILOffset()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L151) **binary_expression** `ilOffset != StackFrame::OFFSET_UNKNOWN`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L151) **if_statement** `if (ilOffset != StackFrame::OFFSET_UNKNOWN)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L152) **call_expression** `_ui64tow_s(ilOffset, rEntry.m_szILOffset, countof(rEntry.m_szILOffset), 10)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L152) **call_expression** `countof(rEntry.m_szILOffset)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L154) **assignment_expression** `*rEntry.m_szILOffset = L"<string>"`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L155) **call_expression** `stackFrame->GetNativeOffset()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L155) **init_declarator** `nativeOffset = stackFrame->GetNativeOffset()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L156) **binary_expression** `nativeOffset != StackFrame::OFFSET_UNKNOWN`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L156) **if_statement** `if (nativeOffset != StackFrame::OFFSET_UNKNOWN)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L157) **call_expression** `_ui64tow_s(nativeOffset, rEntry.m_szNativeOffset, countof(rEntry.m_szNativeOffset), 10)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L157) **call_expression** `countof(rEntry.m_szNativeOffset)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L159) **assignment_expression** `*rEntry.m_szNativeOffset = L"<string>"`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L160) **assignment_expression** `type = method->DeclaringType`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L160) **binary_expression** `Type^ type = method->DeclaringType`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L161) **binary_expression** `type != nullptr`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L161) **if_statement** `if (type != nullptr)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L163) **call_expression** `PtrToStringChars(type->ToString())`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L163) **call_expression** `type->ToString()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L163) **init_declarator** `wstrType(PtrToStringChars(type->ToString()))`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L164) **call_expression** `countof(rEntry.m_szType)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L164) **call_expression** `wcscpy_s(rEntry.m_szType, countof(rEntry.m_szType), wstrType)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L167) **assignment_expression** `*rEntry.m_szType = L"<string>"`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L168) **assignment_expression** `shortMethodSignature = GetMethodSignature(method, false)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L168) **binary_expression** `String^ shortMethodSignature = GetMethodSignature(method, false)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L168) **call_expression** `GetMethodSignature(method, false)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L169) **binary_expression** `shortMethodSignature != nullptr`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L169) **if_statement** `if (shortMethodSignature != nullptr)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L172) **call_expression** `countof(rEntry.m_szMethod)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L172) **call_expression** `wcscpy_s(rEntry.m_szMethod, countof(rEntry.m_szMethod), wstrMethod)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L175) **assignment_expression** `*rEntry.m_szMethod = L"<string>"`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L176) **assignment_expression** `fullMethodSignature = GetMethodSignature(method, true)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L176) **binary_expression** `String^ fullMethodSignature = GetMethodSignature(method, true)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L176) **call_expression** `GetMethodSignature(method, true)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L177) **binary_expression** `fullMethodSignature != nullptr`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L177) **if_statement** `if (fullMethodSignature != nullptr)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L180) **call_expression** `countof(rEntry.m_szMethodSignature)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L180) **call_expression** `wcscpy_s(rEntry.m_szMethodSignature, countof(rEntry.m_szMethodSignature), wstrMethodSignature)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L183) **assignment_expression** `*rEntry.m_szMethodSignature = L"<string>"`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L184) **assignment_expression** `fileName = stackFrame->GetFileName()`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L184) **binary_expression** `String^ fileName = stackFrame->GetFileName()`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L184) **call_expression** `stackFrame->GetFileName()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L185) **binary_expression** `fileName != nullptr`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L185) **if_statement** `if (fileName != nullptr)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L188) **call_expression** `countof(rEntry.m_szSourceFile)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L188) **call_expression** `wcscpy_s(rEntry.m_szSourceFile, countof(rEntry.m_szSourceFile), wstrSourceFile)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L191) **assignment_expression** `*rEntry.m_szSourceFile = L"<string>"`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L192) **call_expression** `stackFrame->GetFileLineNumber()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L192) **init_declarator** `lineNumber = stackFrame->GetFileLineNumber()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L193) **binary_expression** `lineNumber != 0`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L193) **if_statement** `if (lineNumber != 0)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L194) **call_expression** `_ultow_s(lineNumber, rEntry.m_szLineNumber, countof(rEntry.m_szLineNumber))`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L194) **call_expression** `countof(rEntry.m_szLineNumber)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L196) **assignment_expression** `*rEntry.m_szLineNumber = L"<string>"`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L197) **call_expression** `stackFrame->GetFileColumnNumber()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L197) **init_declarator** `columnNumber = stackFrame->GetFileColumnNumber()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L198) **binary_expression** `columnNumber != 0`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L198) **if_statement** `if (columnNumber != 0)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L199) **call_expression** `_ultow_s(columnNumber, rEntry.m_szColumnNumber, countof(rEntry.m_szColumnNumber))`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L199) **call_expression** `countof(rEntry.m_szColumnNumber)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L201) **assignment_expression** `*rEntry.m_szColumnNumber = L"<string>"`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L202) **binary_expression** `lineNumber != 0`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L202) **if_statement** `if (lineNumber != 0)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L204) **binary_expression** `columnNumber != 0`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L204) **if_statement** `if (columnNumber != 0)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L205) **call_expression** `countof(rEntry.m_szLineInfo)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L205) **call_expression** `swprintf_s(rEntry.m_szLineInfo, countof(rEntry.m_szLineInfo), L"<string>", lineNumber, columnNumber)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L207) **call_expression** `countof(rEntry.m_szLineInfo)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L207) **call_expression** `swprintf_s(rEntry.m_szLineInfo, countof(rEntry.m_szLineInfo), L"<string>", lineNumber)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L210) **assignment_expression** `*rEntry.m_szLineInfo = L"<string>"`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L221) **binary_expression** `Exception^`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L221) **call_expression** `EnumStackFrames(gcroot<Exception^> exception)`
- [L221–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L221-L223) **binary_expression** `StackFrameEnumerator^> EnumStackFrames(gcroot<Exception^> exception) { StackFrameEnumerator`
- [L221–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L221-L223) **binary_expression** `StackFrameEnumerator^> EnumStackFrames(gcroot<Exception^> exception) { StackFrameEnumerator^ stackFrameEnumerator = nullptr`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L223) **assignment_expression** `stackFrameEnumerator = nullptr`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L224) **try_statement** `try`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L226) **assignment_expression** `stackFrameEnumerator = gcnew StackFrameEnumerator(exception)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L226) **call_expression** `StackFrameEnumerator(exception)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L228) **catch_clause** `catch (Exception^ exception2)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L230) **call_expression** `Debug::WriteLine(exception2)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L232) **binary_expression** `StackFrameEnumerator^`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L232) **call_expression** `gcroot<StackFrameEnumerator^>(stackFrameEnumerator)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L232) **return_statement** `return gcroot<StackFrameEnumerator^>(stackFrameEnumerator);`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L235) **binary_expression** `Thread^`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L235) **call_expression** `EnumStackFrames(gcroot<Thread^> thread)`
- [L235–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L235-L237) **binary_expression** `StackFrameEnumerator^> EnumStackFrames(gcroot<Thread^> thread) { StackFrameEnumerator`
- [L235–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L235-L237) **binary_expression** `StackFrameEnumerator^> EnumStackFrames(gcroot<Thread^> thread) { StackFrameEnumerator^ stackFrameEnumerator = nullptr`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L237) **assignment_expression** `stackFrameEnumerator = nullptr`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L238) **try_statement** `try`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L240) **assignment_expression** `stackFrameEnumerator = gcnew StackFrameEnumerator(thread)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L240) **call_expression** `StackFrameEnumerator(thread)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L242) **catch_clause** `catch (Exception^ exception)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L244) **call_expression** `Debug::WriteLine(exception)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L246) **binary_expression** `StackFrameEnumerator^`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L246) **call_expression** `gcroot<StackFrameEnumerator^>(stackFrameEnumerator)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L246) **return_statement** `return gcroot<StackFrameEnumerator^>(stackFrameEnumerator);`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L380) **binary_expression** `Assembly^ assembly`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L380) **binary_expression** `CNetAssemblies::CAssemblyInfo& rAssemblyInfo`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L380) **init_declarator** `GetAssemblyInfo(Assembly^ assembly, CNetAssemblies::CAssemblyInfo& rAssemblyInfo)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L383) **binary_expression** `assembly != nullptr`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L383) **call_expression** `Debug::Assert(assembly != nullptr)`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L385) **assignment_expression** `assemblyName = assembly->GetName()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L385) **binary_expression** `AssemblyName^ assemblyName = assembly->GetName()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L385) **call_expression** `assembly->GetName()`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L386) **assignment_expression** `assemblyNameString = assemblyName != nullptr ? assemblyName->Name : nullptr`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L386) **binary_expression** `String^ assemblyNameString = assemblyName != nullptr ? assemblyName->Name : nullptr`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L386) **binary_expression** `assemblyName != nullptr`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L386) **conditional_expression** `assemblyName != nullptr ? assemblyName->Name : nullptr`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L387) **binary_expression** `assemblyNameString != nullptr`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L387) **if_statement** `if (assemblyNameString != nullptr)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L390) **call_expression** `countof(rAssemblyInfo.m_szName)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L390) **call_expression** `wcscpy_s(rAssemblyInfo.m_szName, countof(rAssemblyInfo.m_szName), wstrAssemblyName)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L393) **assignment_expression** `*rAssemblyInfo.m_szName = L"<string>"`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L394) **assignment_expression** `version = assemblyName != nullptr ? assemblyName->Version : nullptr`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L394) **binary_expression** `Version^ version = assemblyName != nullptr ? assemblyName->Version : nullptr`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L394) **binary_expression** `assemblyName != nullptr`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L394) **conditional_expression** `assemblyName != nullptr ? assemblyName->Version : nullptr`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L395) **binary_expression** `version != nullptr`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L395) **if_statement** `if (version != nullptr)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L397) **call_expression** `PtrToStringChars(version->ToString())`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L397) **call_expression** `version->ToString()`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L397) **init_declarator** `wstrAssemblyVersion(PtrToStringChars(version->ToString()))`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L398) **call_expression** `countof(rAssemblyInfo.m_szVersion)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L398) **call_expression** `wcscpy_s(rAssemblyInfo.m_szVersion, countof(rAssemblyInfo.m_szVersion), wstrAssemblyVersion)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L401) **assignment_expression** `*rAssemblyInfo.m_szVersion = L"<string>"`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L402) **assignment_expression** `fileVersion = FileVersionInfo::GetVersionInfo(assembly->Location)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L402) **binary_expression** `FileVersionInfo^ fileVersion = FileVersionInfo::GetVersionInfo(assembly->Location)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L402) **call_expression** `FileVersionInfo::GetVersionInfo(assembly->Location)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L403) **assignment_expression** `fileVersionString = fileVersion != nullptr ? fileVersion->FileVersion : nullptr`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L403) **binary_expression** `String^ fileVersionString = fileVersion != nullptr ? fileVersion->FileVersion : nullptr`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L403) **binary_expression** `fileVersion != nullptr`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L403) **conditional_expression** `fileVersion != nullptr ? fileVersion->FileVersion : nullptr`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L404) **binary_expression** `fileVersionString != nullptr`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L404) **if_statement** `if (fileVersionString != nullptr)`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L407) **call_expression** `countof(rAssemblyInfo.m_szFileVersion)`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L407) **call_expression** `wcscpy_s(rAssemblyInfo.m_szFileVersion, countof(rAssemblyInfo.m_szFileVersion), wstrFileVersion)`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L410) **assignment_expression** `*rAssemblyInfo.m_szFileVersion = L"<string>"`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L411) **assignment_expression** `codeBase = assemblyName->CodeBase`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L411) **binary_expression** `String^ codeBase = assemblyName->CodeBase`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L412) **binary_expression** `codeBase != nullptr`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L412) **if_statement** `if (codeBase != nullptr)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L415) **call_expression** `countof(rAssemblyInfo.m_szCodeBase)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L415) **call_expression** `wcscpy_s(rAssemblyInfo.m_szCodeBase, countof(rAssemblyInfo.m_szCodeBase), wstrCodeBase)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L418) **assignment_expression** `*rAssemblyInfo.m_szCodeBase = L"<string>"`

## Call-name cross-reference candidates
- [`Add`](../../symbols/61.md#sym-61cc55aa0453184734c3fa0b621eda6fa874bd83): [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L503)
- [`Append`](../../symbols/6b.md#sym-6b3a602280be24f5c0e41945a5a73a105b0c54c4): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L100), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L101), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L108), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L109), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L112), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L113), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L120), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L121), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L125), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L126), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L129)
- [`AssemblyEnumerator`](../../symbols/a6.md#sym-a60310f0ade985c203474f2b4afcf4c7b9d8dea2): [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L371)
- [`Assert`](../../symbols/41.md#sym-4141add45a26459c4bd39909388482311f6fe29a): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L38), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L68), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L136), [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L253), [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L270), [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L293), [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L308), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L322), [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L383), [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L425), [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L442)
- [`Clear`](../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d): [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L500), [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L502)
- [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a): [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L499), [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L501)
- [`DefaultTraceListener`](../../symbols/94.md#sym-942e796e42da83d6e4a38204869ca839055d5c92): [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L503)
- [`EnumStackFrames`](../../symbols/c2.md#sym-c288350b79a634cb920ec48a27bfba084074c760): [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L216), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L218), [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L221), [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L235)
- [`FireAfterUnhandledExceptionEvent`](../../symbols/75.md#sym-75c3008da7fc71608f8709b78f292a784b23e662): [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L487)
- [`FireBeforeUnhandledExceptionEvent`](../../symbols/9b.md#sym-9baec6f33b9d05aad56a7a5849ddb06b69133aeb): [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L475)
- [`GetAssemblyInfo`](../../symbols/41.md#sym-41cd343e6bc7147b76f8e6bb515476cc2f47db13): [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L447)
- [`GetCurrentProcess`](../../symbols/b4.md#sym-b4de6817d3b22d785568d6480b613c4b2520729a): [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L306)
- [`GetErrorInfo`](../../symbols/5f.md#sym-5f60c892589bc348c4b47f20e5eb760cf90a96e9): [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L609)
- [`GetErrorString`](../../symbols/0a.md#sym-0af12959a759bbd4d81af7dd2691c5186d8b3383): [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L683)
- [`GetFileColumnNumber`](../../symbols/82.md#sym-82c52a11858a30ec5c455058dd8fe722fdda0b0c): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L197)
- [`GetFileLineNumber`](../../symbols/3a.md#sym-3a280642e2ac7d311af239f5cb858ba6f3839cdc): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L192)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L184), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L312)
- [`GetFirstStackTraceEntry`](../../symbols/35.md#sym-359611331c837668241d05ba43528aa07e08405b): [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L289)
- [`GetILOffset`](../../symbols/8c.md#sym-8cc20d565c63fbf1160189a6b1a040275affd5e8): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L150)
- [`GetMethod`](../../symbols/4c.md#sym-4ce08d2147c514f9c8e1f83d384369ec8986bc3b): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L138)
- [`GetMethodSignature`](../../symbols/cd.md#sym-cd77cb14bbc73bf4fa8df808498b6369902cf529): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L168), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L176)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L141), [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L385)
- [`GetNativeOffset`](../../symbols/9d.md#sym-9db63920f85865b27859b723c21bc5575c1ccc0e): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L155)
- [`GetNextAssembly`](../../symbols/66.md#sym-667064a20c17de516cd8796140bf8fe1c569787e): [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L433), [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L444)
- [`GetNextStackTraceEntry`](../../symbols/3f.md#sym-3f423c8c85f1e43d6a6c70561d2942c9f04ff95f): [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L261), [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L272), [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L600)
- [`GetNextStackTraceString`](../../symbols/67.md#sym-67fc72eee86953f887a3c41b22c704bbb110ace5): [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L594)
- [`GetParameters`](../../symbols/a2.md#sym-a2b9e674d4c786fcdc6e1435511597c6a21aaf85): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L114)
- [`GetStackTraceEntry`](../../symbols/bc.md#sym-bc393d8c135ce0bf814cb052c85450dcfe5ec664): [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L275)
- [`GetStackTraceString`](../../symbols/d8.md#sym-d893b8b8094d2e43f3e5db1655795f7574a93fbd): [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L602)
- [`GetType`](../../symbols/8c.md#sym-8c906d9e0e2439238b3263e087aee3d98fa86dea): [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L295)
- [`GetVersionInfo`](../../symbols/f9.md#sym-f9334446e362280d1fabd19f5d875828cb585ef4): [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L402)
- [`InitAssemblies`](../../symbols/97.md#sym-97ea103898bdef304fdb91c216242afa72874098): [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L427), [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L432)
- [`InitStackTrace`](../../symbols/cb.md#sym-cb2e88f232ecf641a344e95323f8f4f8b2851734): [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L255), [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L260), [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L593)
- [`IsNetException`](../../symbols/02.md#sym-0234f77214885f2d8e2120a891efa5a76aa56125): [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L215)
- [`PtrToStringChars`](../../symbols/e6.md#sym-e61cba70b4c0f352a9c7b6907d898eb7f9451a81): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L163), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L296), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L351), [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L397)
- [`ReadVersionInfo`](../../symbols/b4.md#sym-b4c28c582b99059d00931b336ccc5be61408aba3): [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L461)
- [`StackFrameEnumerator`](../../symbols/0a.md#sym-0a845cdb8a8303f3714b73ed6d1c7b5f35a523f5): [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L226), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L240)
- [`StringBuilder`](../../symbols/d8.md#sym-d8722e7c9e74dd4282c8ddb6aafb6678ffcf1c49): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L97)
- [`ToString`](../../symbols/1d.md#sym-1dbc7385badbfda548fb27e2160a33cf32c0f545): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L130), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L163), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L351), [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L397)
- [`WriteAscii`](../../symbols/a5.md#sym-a5a2b81709cc493163e2b66dea8a7c956467a8b6): [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L555), [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L558), [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L566), [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L573), [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L579), [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L586)
- [`WriteByte`](../../symbols/49.md#sym-49e5dfd437195309bc8234a1bc98376f93470ae4): [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L548), [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L550), [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L565), [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L581)
- [`WriteLine`](../../symbols/83.md#sym-8313d69fcea3af33fc0edbe164bf1533d8ffa1fe): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L55), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L85), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L230), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L244), [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L280), [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L337), [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L360), [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L375), [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L452), [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L466), [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L479), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L491), [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L507)
- [`WriteUTF8Bin`](../../symbols/dc.md#sym-dc5ff8ef8a9da4837cdd7b8a29f03a844da515d8): [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L549), [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L559), [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L567), [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L574), [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L580), [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L587), [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L684)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L662)
- [`_ui64tow_s`](../../symbols/4d.md#sym-4d2f7dbbfac44d0c57a3dc42048b98c87317b4e9): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L152), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L157)
- [`_ultow_s`](../../symbols/91.md#sym-918967ec66e829f8157d3b576c65daa06a7b6c0e): [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L194), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L199), [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L310), [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L332)
- [`_wcsicmp`](../../symbols/51.md#sym-51f40aa23a7086a111a276c63680313731b9a76c): [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L615)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L146), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L152), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L157), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L164), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L172), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L180), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L188), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L194), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L199), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L205), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L207), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L297), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L302), [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L310), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L316), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L328), [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L332), [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L390), [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L398), [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L407), [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L415), [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L627)
- [`gcroot`](../../symbols/ac.md#sym-ac7e7902b6c552fe024c1d5536fb4b82eab6dd21): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L232), [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L246), [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L377), [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L513)
- [`safe_cast`](../../symbols/a8.md#sym-a87afb849380caa2898be4041a19bbe030ff24bd): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L100)
- [`swprintf_s`](../../symbols/1a.md#sym-1aad918c05a85727909461f9a0f7e40340b49fd6): [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L205), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L207)
- [`wcscpy_s`](../../symbols/40.md#sym-40b1c4c86d0958417cc408143bfce39edfe31ac1): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L47), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L77), [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L146), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L164), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L172), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L180), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L188), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L297), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L302), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L316), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L328), [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L352), [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L390), [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L398), [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L407), [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L415)
- [`wcsncmp`](../../symbols/db.md#sym-db311038ddf67c0689b2c505a155bf8e2ea94f24): [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L628)

## Lexical fallback (review macro or parser coverage)
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L49) `else`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L79) `else`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L148) `else`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L153) `else`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L158) `else`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L166) `else`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L174) `else`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L182) `else`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L190) `else`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L195) `else`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L200) `else`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L206) `else`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L209) `else`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L217) `else`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L304) `else`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L318) `else`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L330) `else`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L354) `else`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L392) `else`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L400) `else`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L409) `else`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L417) `else`

## Parser issue locations
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L32) identifier
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L53) ERROR
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L83) ERROR
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L92) ERROR
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L92) ERROR
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L97) ERROR
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L100) identifier
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L114) identifier
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L213) identifier
- [L221–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L221-L222) ERROR
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L221) identifier
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L221) ERROR
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L226) ERROR
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L228) ERROR
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L232) identifier
- [L235–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L235-L236) ERROR
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L235) identifier
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L235) ERROR
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L240) ERROR
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L242) ERROR
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L246) identifier
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L247) ERROR
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L249) identifier
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L258) identifier
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L264) identifier
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L278) ERROR
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L285) identifier
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L335) ERROR
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L358) ERROR
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L366) identifier
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L371) ERROR
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L373) ERROR
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L377) identifier
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L421) identifier
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L430) identifier
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L436) identifier
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L450) ERROR
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L464) ERROR
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L477) ERROR
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L489) ERROR
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L503) ERROR
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L505) ERROR
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L511) identifier
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L513) identifier
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp#L516) ERROR
