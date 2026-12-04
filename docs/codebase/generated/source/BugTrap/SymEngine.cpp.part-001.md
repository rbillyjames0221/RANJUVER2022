# RanSource/BugTrap/SymEngine.cpp — part 1

[Back to file index](SymEngine.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L17) `SymEngine.h` — relative-exact: [RanSource/BugTrap/SymEngine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L18) `BugTrap.h` — relative-exact: [RanSource/BugTrap/BugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L19) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L20) `TextFormat.h` — relative-exact: [RanSource/BugTrap/TextFormat.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L21) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L22) `MemStream.h` — relative-exact: [RanSource/BugTrap/MemStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L23) `FileStream.h` — relative-exact: [RanSource/BugTrap/FileStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h)


## Types, fields, declarations, enumerators and macros
- [L26–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L26-L27) **preproc_def** `#define new DEBUG_NEW`
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L30-L31) **preproc_def** `#define MAX_FRAME_COUNT 1000`
- [L32–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L32-L33) **preproc_def** `#define MAX_INNER_ERROR_COUNT 10`
- [L35–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L35-L36) **preproc_def** `#define IMAGE_FILE_MACHINE_TYPE IMAGE_FILE_MACHINE_I386`
- [L37–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L37-L38) **preproc_def** `#define IMAGE_FILE_MACHINE_TYPE IMAGE_FILE_MACHINE_AMD64`
- [L2353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2353) **declaration** `static const CHAR szAppMsg[] = "<string>";`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2354) **declaration** `static const CHAR szVersionMsg[] = "<string>";`
- [L2355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2355) **declaration** `static const CHAR szComputerNameMsg[] = "<string>";`
- [L2356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2356) **declaration** `static const CHAR szComputerIPMsg[] = "<string>";`
- [L2357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2357) **declaration** `static const CHAR szUserNameMsg[] = "<string>";`
- [L2358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2358) **declaration** `static const CHAR szDateTimeMsg[] = "<string>";`
- [L2359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2359) **declaration** `static const CHAR szDividerMsg[] = "<string>";`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2360) **declaration** `static const CHAR szErrorMsg[] = "<string>";`
- [L2361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2361) **declaration** `static const CHAR szCommandLineMsg[] = "<string>";`
- [L2362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2362) **declaration** `static const CHAR szCurrentDirMsg[] = "<string>";`
- [L2363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2363) **declaration** `static const CHAR szEnvironmentMsg[] = "<string>";`
- [L2364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2364) **declaration** `static const CHAR szInterruptedStateMsg[] = "<string>";`
- [L2365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2365) **declaration** `static const CHAR szUserMsg[] = "<string>";`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2366) **declaration** `static const CHAR szSysErrorMsg[] = "<string>";`
- [L2367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2367) **declaration** `static const CHAR szCOMErrorMsg[] = "<string>";`
- [L2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2368) **declaration** `static const CHAR szRegistersMsg[] = "<string>";`
- [L2369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2369) **declaration** `static const CHAR szCpuMsg[] = "<string>";`
- [L2370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2370) **declaration** `static const CHAR szOSMsg[] = "<string>";`
- [L2371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2371) **declaration** `static const CHAR szMemMsg[] = "<string>";`
- [L2372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2372) **declaration** `static const CHAR szNewLine[] = "<string>";`
- [L2375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2375) **declaration** `bool bNativeInfo = m_pNetStackTrace == NULL \|\| (g_dwFlags & BTF_NATIVEINFO) != 0;`
- [L2392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2392) **declaration** `TCHAR szComputerName[MAX_COMPUTERNAME_LENGTH + 1];`
- [L2393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2393) **declaration** `DWORD dwSize = countof(szComputerName);`
- [L2402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2402) **declaration** `CMemStream MemStream(1024);`
- [L2403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2403) **declaration** `CUTF8EncStream TmpEncStream(&MemStream);`
- [L2415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2415) **declaration** `TCHAR szUserName[UNLEN + 1];`
- [L2424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2424) **declaration** `TCHAR szDateTime[64];`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2504) **declaration** `DWORD dwCurrentThreadID = GetCurrentThreadId();`
- [L2513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2513) **declaration** `PCTSTR pszCommandLine = GetCommandLine();`
- [L2519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2519) **declaration** `TCHAR szCurrentDirectory[MAX_PATH];`
- [L2616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2616) **declaration** `BOOL bResult = GetErrorInfo(rXmlWriter, m_pNetStackTrace, NetThunks::GetNetException(), 0);`
- [L2623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2623) **declaration** `CErrorInfo ErrorInfo;`
- [L2796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2796) **declaration** `static const TCHAR szInterruptedState[] = _T("<string>");`
- [L2799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2799) **declaration** `bool bNativeInfo = m_pNetStackTrace == NULL \|\| (g_dwFlags & BTF_NATIVEINFO) != 0;`
- [L2804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2804) **declaration** `TCHAR szDateTime[64];`
- [L2806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2806) **declaration** `TCHAR szHeader[256];`
- [L2819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2819) **declaration** `TCHAR szComputerName[MAX_COMPUTERNAME_LENGTH + 1];`
- [L2820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2820) **declaration** `DWORD dwSize = countof(szComputerName);`
- [L2827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2827) **declaration** `TCHAR szUserName[UNLEN + 1];`
- [L2833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2833) **declaration** `TCHAR szTimeStamp[64];`
- [L2870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2870) **declaration** `DWORD dwCurrentThreadID = GetCurrentThreadId();`
- [L2880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2880) **declaration** `PCTSTR pszCommandLine = GetCommandLine();`
- [L2884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2884) **declaration** `TCHAR szCurrentDirectory[MAX_PATH];`


## Conditional compilation and directives
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L25) `#ifdef _DEBUG`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L26) `#define new DEBUG_NEW`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L27) `#endif`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L30) `#define MAX_FRAME_COUNT 1000`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L32) `#define MAX_INNER_ERROR_COUNT 10`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L34) `#if defined _M_IX86`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L35) `#define IMAGE_FILE_MACHINE_TYPE IMAGE_FILE_MACHINE_I386`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L36) `#elif defined _M_X64`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L37) `#define IMAGE_FILE_MACHINE_TYPE IMAGE_FILE_MACHINE_AMD64`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L38) `#else`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L40) `#endif`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L112) `#ifdef _MANAGED`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L114) `#endif`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L156) `#if defined _M_IX86`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L173) `#elif defined _M_X64`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L190) `#else`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L192) `#endif`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L208) `#ifdef _MANAGED`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L210) `#endif`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L222) `#ifdef _MANAGED`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L225) `#endif`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L248) `#ifdef _MANAGED`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L250) `#endif`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L305) `#ifdef _MANAGED`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L307) `#endif`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L502) `#ifdef _MANAGED`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L509) `#endif`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L529) `#define CONVERT_EXCEPTION_CODE_TO_STRING(exception) \`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L559) `#undef CONVERT_EXCEPTION_CODE_TO_STRING`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L729) `#ifdef _MANAGED`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L733) `#endif`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L800) `#ifdef _MANAGED`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L894) `#endif`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L905) `#define CONVERT_REGISTER_VALUE_TO_STRING(reg, digits) \`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L908) `#if defined _M_IX86`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L925) `#elif defined _M_X64`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L942) `#else`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L944) `#endif`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L946) `#undef CONVERT_REGISTER_VALUE_TO_STRING`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L960) `#if defined _M_IX86`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L986) `#elif defined _M_X64`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1014) `#else`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1016) `#endif`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1024) `#if defined _M_IX86`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1026) `#elif defined _M_X64`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1028) `#else`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1030) `#endif`
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1319) `#ifdef _MANAGED`
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1321) `#endif`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1332) `#ifdef _MANAGED`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1341) `#else`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1348) `#endif`
- [L1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1428) `#if defined _M_IX86`
- [L1438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1438) `#elif defined _M_X64`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1448) `#else`
- [L1450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1450) `#endif`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1459) `#if defined _M_IX86`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1516) `#elif defined _M_X64`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1518) `#else`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1520) `#endif`
- [L1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1697) `#ifdef _MANAGED`
- [L1790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1790) `#endif`
- [L1831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1831) `#if defined _WIN64`
- [L1833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1833) `#elif defined _WIN32`
- [L1835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1835) `#endif`
- [L1873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1873) `#if defined _WIN64`
- [L1875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1875) `#elif defined _WIN32`
- [L1877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1877) `#endif`
- [L2012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2012) `#ifdef _MANAGED`
- [L2102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2102) `#endif`
- [L2300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2300) `#ifdef _UNICODE`
- [L2304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2304) `#else`
- [L2306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2306) `#endif`
- [L2374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2374) `#ifdef _MANAGED`
- [L2376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2376) `#endif`
- [L2430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2430) `#ifdef _MANAGED`
- [L2432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2432) `#endif`
- [L2468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2468) `#ifdef _MANAGED`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2470) `#endif`
- [L2492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2492) `#ifdef _MANAGED`
- [L2501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2501) `#endif`
- [L2509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2509) `#ifdef _MANAGED`
- [L2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2511) `#endif`
- [L2531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2531) `#ifdef _MANAGED`
- [L2535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2535) `#endif`
- [L2538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2538) `#ifdef _MANAGED`
- [L2540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2540) `#endif`
- [L2543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2543) `#ifdef _MANAGED`
- [L2603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2603) `#endif`
- [L2612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2612) `#ifdef _MANAGED`
- [L2622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2622) `#endif`
- [L2645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2645) `#ifdef _MANAGED`
- [L2648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2648) `#endif`
- [L2660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2660) `#if defined _M_IX86`
- [L2677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2677) `#elif defined _M_X64`
- [L2694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2694) `#else`
- [L2696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2696) `#endif`
- [L2767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2767) `#ifdef _MANAGED`
- [L2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2769) `#endif`
- [L2798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2798) `#ifdef _MANAGED`
- [L2800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2800) `#endif`
- [L2844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2844) `#ifdef _MANAGED`
- [L2846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2846) `#endif`
- [L2855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2855) `#ifdef _MANAGED`
- [L2866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2866) `#endif`
- [L2876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2876) `#ifdef _MANAGED`
- [L2878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2878) `#endif`
- [L2890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2890) `#ifdef _MANAGED`
- [L2894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2894) `#endif`
- [L2897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2897) `#ifdef _MANAGED`
- [L2899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2899) `#endif`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2914) `#ifdef _UNICODE`
- [L2918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2918) `#else`
- [L2920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2920) `#endif`
- [L3039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3039) `#ifdef _UNICODE`
- [L3043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3043) `#else`
- [L3045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3045) `#endif`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3195) `#if defined _WIN64`
- [L3198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3198) `#elif defined _WIN32`
- [L3201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3201) `#endif`
- [L3211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3211) `#ifdef _UNICODE`
- [L3213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3213) `#else`
- [L3215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3215) `#endif`
- [L3240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3240) `#ifdef _UNICODE`
- [L3242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3242) `#else`
- [L3244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3244) `#endif`
- [L3311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3311) `#ifdef _UNICODE`
- [L3315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3315) `#else`
- [L3317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3317) `#endif`


## Function list
- [L42–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L42-L49) `CSymEngine::CEngineParams::CEngineParams(void)` → [`CEngineParams`](../../symbols/b2.md#sym-b26a92bcbce13fee604dab7728c23d13e5faa334)
- [L55–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L55-L64) `CSymEngine::CEngineParams::CEngineParams(PEXCEPTION_POINTERS pExceptionPointers, EXCEPTION_TYPE eExceptionType)` → [`CEngineParams`](../../symbols/b2.md#sym-b26a92bcbce13fee604dab7728c23d13e5faa334)
- [L66–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L66-L72) `void CSymEngine::CEngineParams::MakeScreenShot(void)` → [`MakeScreenShot`](../../symbols/9c.md#sym-9c4765b61f36df41d599ade7d452a7eafccc33d4)
- [L74–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L74-L85) `CSymEngine::CStackTraceEntry::CStackTraceEntry(void)` → [`CStackTraceEntry`](../../symbols/d4.md#sym-d44b9991dbc90db6ab7d00b5fa7c643ca1f864e0)
- [L87–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L87-L92) `CSymEngine::CErrorInfo::CErrorInfo(void)` → [`CErrorInfo`](../../symbols/5d.md#sym-5ddd3363173c0c3d61bf7ff6fce5976663d8c685)
- [L94–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L94-L98) `CSymEngine::CCpusInfo::CCpusInfo(void)` → [`CCpusInfo`](../../symbols/68.md#sym-68fc12bfb9602e06fcbb02f8e8059c1387b5de29)
- [L100–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L100-L105) `CSymEngine::CCpuInfo::CCpuInfo(void)` → [`CCpuInfo`](../../symbols/a0.md#sym-a07489a3c180296cf03d0d50e2715ae3c2148497)
- [L107–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L107-L115) `CSymEngine::COsInfo::COsInfo(void)` → [`COsInfo`](../../symbols/50.md#sym-50614a4993242ba6ac6b858300cc1b4ebe6d423d)
- [L117–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L117-L124) `CSymEngine::CMemInfo::CMemInfo(void)` → [`CMemInfo`](../../symbols/d4.md#sym-d438dc6e87874a0d2c7b906bc9efd974373b3829)
- [L129–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L129-L141) `void CSymEngine::CSysErrorInfo::CopyData(const CSysErrorInfo& rErrorInfo)` → [`CopyData`](../../symbols/cb.md#sym-cbd3515637da2a89b9b5808f5dbd9ab00e3bbb4d)
- [L147–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L147-L152) `CSymEngine::CSysErrorInfo& CSymEngine::CSysErrorInfo::operator=(const CSysErrorInfo& rErrorInfo)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L154–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L154-L193) `CSymEngine::CRegistersValues::CRegistersValues(void)` → [`CRegistersValues`](../../symbols/a9.md#sym-a94a107cd57d3956d98b96f6b2c51a8fa4264fd6)
- [L198–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L198-L211) `void CSymEngine::SetEngineParameters(const CEngineParams& rParams)` → [`SetEngineParameters`](../../symbols/43.md#sym-43d31915b18f11960976cca338485981dab51865)
- [L213–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L213-L226) `void CSymEngine::ResetEngineParameters(void)` → [`ResetEngineParameters`](../../symbols/b6.md#sym-b6ddf72fd4303a35b4e5cdcf0c95a19b381d325f)
- [L231–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L231-L301) `CSymEngine::CSymEngine(const CEngineParams& rParams)` → [`CSymEngine`](../../symbols/e9.md#sym-e9f1e1db18af521484c5d89f970d70cc59ae806b)
- [L303–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L303-L312) `CSymEngine::~CSymEngine(void)` → [`~CSymEngine`](../../symbols/9d.md#sym-9d58e2183bc29a73983a1077b24e95a9fc9d4d77)
- [L314–413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L314-L413) `CSymEngine::CScreenShot::CScreenShot(void)` → [`CScreenShot`](../../symbols/00.md#sym-006917821a3411359dbe3d1ecf02b799b7917b00)
- [L419–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L419-L448) `BOOL CSymEngine::CScreenShot::WriteScreenShot(PCTSTR pszFileName)` → [`WriteScreenShot`](../../symbols/02.md#sym-0246f332a9078fb747c521cffa10e955f87b5cd3)
- [L453–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L453-L521) `BOOL CSymEngine::AdjustExceptionStackFrame(void)` → [`AdjustExceptionStackFrame`](../../symbols/10.md#sym-108023e7a0ee58351d9a2597d5260e9647d7c20f)
- [L527–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L527-L560) `PCTSTR CSymEngine::ConvertExceptionCodeToString(DWORD dwException)` → [`ConvertExceptionCodeToString`](../../symbols/43.md#sym-43414498c8cd7ce5046d19d3230af761e83c461e)
- [L565–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L565-L577) `void CSymEngine::GetSysErrorInfo(CSysErrorInfo& rErrorInfo)` → [`GetSysErrorInfo`](../../symbols/41.md#sym-41cf66c2fcaa8115be530d9873d2073eee06f982)
- [L582–595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L582-L595) `void CSymEngine::GetSysErrorString(CUTF8EncStream& rEncStream)` → [`GetSysErrorString`](../../symbols/04.md#sym-041a4c7c5f6254b35982fe5c551002a714a02ccc)
- [L601–647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L601-L647) `BOOL CSymEngine::GetComErrorInfo(CComErrorInfo& rErrorInfo)` → [`GetComErrorInfo`](../../symbols/93.md#sym-936801bdf7a83392557a919507b33dec50382caf)
- [L652–702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L652-L702) `void CSymEngine::GetComErrorString(CUTF8EncStream& rEncStream)` → [`GetComErrorString`](../../symbols/53.md#sym-53ec6f62c59f5ab193a9990764a696caa90c4ef3)
- [L708–737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L708-L737) `BOOL CSymEngine::GetErrorInfo(CErrorInfo& rErrorInfo)` → [`GetErrorInfo`](../../symbols/5f.md#sym-5f60c892589bc348c4b47f20e5eb760cf90a96e9)
- [L743–786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L743-L786) `BOOL CSymEngine::GetWin32ErrorString(CStrStream& rStream)` → [`GetWin32ErrorString`](../../symbols/16.md#sym-16b68f3eedb6c2aed9e81b312adb118fd84e3256)
- [L792–798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L792-L798) `BOOL CSymEngine::GetWin32ErrorString(CUTF8EncStream& rEncStream)` → [`GetWin32ErrorString`](../../symbols/16.md#sym-16b68f3eedb6c2aed9e81b312adb118fd84e3256)
- [L806–812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L806-L812) `BOOL CSymEngine::GetNetErrorString(CStrStream& rStream)` → [`GetNetErrorString`](../../symbols/4b.md#sym-4b0dcd4692e08f1a5e7d51f82dfc007c79552b04)
- [L818–824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L818-L824) `BOOL CSymEngine::GetNetErrorString(CUTF8EncStream& rEncStream)` → [`GetNetErrorString`](../../symbols/4b.md#sym-4b0dcd4692e08f1a5e7d51f82dfc007c79552b04)
- [L830–854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L830-L854) `BOOL CSymEngine::GetNetErrorStringEx(CStrStream& rStream)` → [`GetNetErrorStringEx`](../../symbols/70.md#sym-70aa5f3e97b5c9675e699fe0620aaf4b86951a31)
- [L860–866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L860-L866) `BOOL CSymEngine::GetNetErrorStringEx(CUTF8EncStream& rEncStream)` → [`GetNetErrorStringEx`](../../symbols/70.md#sym-70aa5f3e97b5c9675e699fe0620aaf4b86951a31)
- [L872–880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L872-L880) `BOOL CSymEngine::GetErrorString(CStrStream& rStream)` → [`GetErrorString`](../../symbols/0a.md#sym-0af12959a759bbd4d81af7dd2691c5186d8b3383)
- [L886–892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L886-L892) `BOOL CSymEngine::GetErrorString(CUTF8EncStream& rEncStream)` → [`GetErrorString`](../../symbols/0a.md#sym-0af12959a759bbd4d81af7dd2691c5186d8b3383)
- [L899–947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L899-L947) `void CSymEngine::GetRegistersValues(CRegistersValues& rRegVals)` → [`GetRegistersValues`](../../symbols/35.md#sym-357cacaf4ea0344d21435480ba5d0c77f4d72d60)
- [L953–1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L953-L1017) `void CSymEngine::GetRegistersString(PTSTR pszRegString, DWORD dwRegStringSize)` → [`GetRegistersString`](../../symbols/5d.md#sym-5d1637be442d41e0ce6981bd29a44149d5c0a9ee)
- [L1022–1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1022-L1033) `void CSymEngine::GetRegistersString(CUTF8EncStream& rEncStream)` → [`GetRegistersString`](../../symbols/5d.md#sym-5d1637be442d41e0ce6981bd29a44149d5c0a9ee)
- [L1038–1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1038-L1064) `void CSymEngine::GetCpusInfo(CCpusInfo& rCpusInfo)` → [`GetCpusInfo`](../../symbols/28.md#sym-28589fca827e67e782b366186883abd7400f1c0c)
- [L1071–1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1071-L1108) `BOOL CSymEngine::GetCpuInfo(DWORD dwCpuNum, CCpuInfo& rCpuInfo)` → [`GetCpuInfo`](../../symbols/1d.md#sym-1d6d2aba6b1857e9e15b58778a4fabf37fd74564)
- [L1113–1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1113-L1136) `void CSymEngine::GetCpuString(CStrStream& rStream)` → [`GetCpuString`](../../symbols/ae.md#sym-ae1863ea7f4a272100ab5dfa181b606515ed2356)
- [L1141–1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1141-L1146) `void CSymEngine::GetCpuString(CUTF8EncStream& rEncStream)` → [`GetCpuString`](../../symbols/ae.md#sym-ae1863ea7f4a272100ab5dfa181b606515ed2356)
- [L1151–1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1151-L1322) `void CSymEngine::GetOsInfo(COsInfo& rOsInfo)` → [`GetOsInfo`](../../symbols/ff.md#sym-ff73f34ee6c766f7fa52cdc46a4bcf800020ce4d)
- [L1328–1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1328-L1349) `void CSymEngine::GetOsString(PTSTR pszOSString, DWORD dwOSStringSize)` → [`GetOsString`](../../symbols/4b.md#sym-4bba20fa717ba4b52d5fb67fccff8f63837727d6)
- [L1354–1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1354-L1359) `void CSymEngine::GetOsString(CUTF8EncStream& rEncStream)` → [`GetOsString`](../../symbols/4b.md#sym-4bba20fa717ba4b52d5fb67fccff8f63837727d6)
- [L1364–1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1364-L1373) `void CSymEngine::GetMemInfo(CMemInfo& rMemInfo)` → [`GetMemInfo`](../../symbols/22.md#sym-223f83dfa954ef6fee1ed84cda3efb2a93bbb1c5)
- [L1379–1394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1379-L1394) `void CSymEngine::GetMemString(PTSTR pszMemString, DWORD dwMemStringSize)` → [`GetMemString`](../../symbols/ab.md#sym-ab21bfd68dfe215b8488d06d4d7c906dd491bce3)
- [L1399–1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1399-L1404) `void CSymEngine::GetMemString(CUTF8EncStream& rEncStream)` → [`GetMemString`](../../symbols/ab.md#sym-ab21bfd68dfe215b8488d06d4d7c906dd491bce3)
- [L1411–1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1411-L1419) `void CSymEngine::SafeCopy(PVOID pDestination, PVOID pSource, DWORD dwSize)` → [`SafeCopy`](../../symbols/97.md#sym-970140b0710db34be331d528c6a1b85e95e4d654)
- [L1425–1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1425-L1451) `void CSymEngine::InitStackFrame(LPSTACKFRAME64 pStackFrame, const CONTEXT* pContext)` → [`InitStackFrame`](../../symbols/12.md#sym-126c3aab3f293c6665eb64063cd30c7e57c5e4d1)
- [L1457–1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1457-L1522) `BOOL CSymEngine::GetCurrentThreadContext(PCONTEXT pContext)` → [`GetCurrentThreadContext`](../../symbols/68.md#sym-6815613c1ecfd557ccf8e7cc14a471c5ecdddfb4)
- [L1528–1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1528-L1551) `BOOL CSymEngine::InitStackTrace(LPSTACKFRAME64 pStackFrame)` → [`InitStackTrace`](../../symbols/cb.md#sym-cb2e88f232ecf641a344e95323f8f4f8b2851734)
- [L1557–1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1557-L1588) `BOOL CSymEngine::InitStackTrace(HANDLE hThread)` → [`InitStackTrace`](../../symbols/cb.md#sym-cb2e88f232ecf641a344e95323f8f4f8b2851734)
- [L1594–1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1594-L1633) `BOOL CSymEngine::GetNextWin32StackTraceString(CUTF8EncStream& rEncStream)` → [`GetNextWin32StackTraceString`](../../symbols/39.md#sym-39e88da1c29e651651a1db5eadf403fb9b90c0a8)
- [L1638–1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1638-L1652) `void CSymEngine::GetEnvironmentStrings(CStrStream& rStream)` → [`GetEnvironmentStrings`](../../symbols/01.md#sym-016e592aec8cc78138d73223311a41bf40db18c0)
- [L1657–1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1657-L1685) `void CSymEngine::GetEnvironmentStrings(CXmlWriter& rXmlWriter)` → [`GetEnvironmentStrings`](../../symbols/01.md#sym-016e592aec8cc78138d73223311a41bf40db18c0)
- [L1690–1695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1690-L1695) `void CSymEngine::GetEnvironmentStrings(CUTF8EncStream& rEncStream)` → [`GetEnvironmentStrings`](../../symbols/01.md#sym-016e592aec8cc78138d73223311a41bf40db18c0)
- [L1702–1752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1702-L1752) `void CSymEngine::GetAssemblyList(CUTF8EncStream& rEncStream)` → [`GetAssemblyList`](../../symbols/1d.md#sym-1df7aabc52186dddc92d1269e52a64ac77acc101)
- [L1757–1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1757-L1788) `void CSymEngine::GetAssemblyList(CXmlWriter& rXmlWriter)` → [`GetAssemblyList`](../../symbols/1d.md#sym-1df7aabc52186dddc92d1269e52a64ac77acc101)
- [L1797–1847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1797-L1847) `void CSymEngine::GetModuleList(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess, CEnumProcess::CProcessEntry& rProcEntry)` → [`GetModuleList`](../../symbols/a7.md#sym-a7369c50130892d552a0713b20ea602662cb6fe7)
- [L1854–1887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1854-L1887) `void CSymEngine::GetModuleList(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess, CEnumProcess::CProcessEntry& rProcEntry)` → [`GetModuleList`](../../symbols/a7.md#sym-a7369c50130892d552a0713b20ea602662cb6fe7)
- [L1893–1914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1893-L1914) `void CSymEngine::GetProcessList(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess)` → [`GetProcessList`](../../symbols/4c.md#sym-4cc5a8e3d58c761fae5e4ce7afbd8057fc93a1ae)
- [L1920–1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1920-L1938) `void CSymEngine::GetProcessList(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess)` → [`GetProcessList`](../../symbols/4c.md#sym-4cc5a8e3d58c761fae5e4ce7afbd8057fc93a1ae)
- [L1945–1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1945-L1970) `void CSymEngine::GetWin32StackTrace(CUTF8EncStream& rEncStream, DWORD dwThreadID, HANDLE hThread, PCSTR pszThreadStatus)` → [`GetWin32StackTrace`](../../symbols/e5.md#sym-e5d899076ca3588f1550dce1c4c282fc79483632)
- [L1978–2010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1978-L2010) `void CSymEngine::GetWin32StackTrace(CXmlWriter& rXmlWriter, DWORD dwThreadID, HANDLE hThread, PCTSTR pszThreadStatus)` → [`GetWin32StackTrace`](../../symbols/e5.md#sym-e5d899076ca3588f1550dce1c4c282fc79483632)
- [L2017–2056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2017-L2056) `void CSymEngine::GetNetStackTrace(CUTF8EncStream& rEncStream)` → [`GetNetStackTrace`](../../symbols/6c.md#sym-6cbf7db44cd83f2a5b190317802f65c351f653e2)
- [L2061–2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2061-L2100) `void CSymEngine::GetNetStackTrace(CXmlWriter& rXmlWriter)` → [`GetNetStackTrace`](../../symbols/6c.md#sym-6cbf7db44cd83f2a5b190317802f65c351f653e2)
- [L2108–2148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2108-L2148) `void CSymEngine::GetWin32ThreadsList(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess)` → [`GetWin32ThreadsList`](../../symbols/8f.md#sym-8fe78465f67d1300f538327ab1b771577b52bf6b)
- [L2154–2193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2154-L2193) `void CSymEngine::GetWin32ThreadsList(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess)` → [`GetWin32ThreadsList`](../../symbols/8f.md#sym-8fe78465f67d1300f538327ab1b771577b52bf6b)
- [L2201–2230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2201-L2230) `BOOL CSymEngine::GetVersionString(PCTSTR pszModuleName, PTSTR pszVersionString, DWORD dwVersionStringSize)` → [`GetVersionString`](../../symbols/73.md#sym-739540d0b090d1ea6ea00181a5c48cd6c62041a0)
- [L2235–2264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2235-L2264) `void CSymEngine::GetComputerIPs(CStrStream& rStream)` → [`GetComputerIPs`](../../symbols/22.md#sym-2299c1414fa38d218e53d1736566fcb59d4d328b)
- [L2269–2274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2269-L2274) `void CSymEngine::GetComputerIPs(CUTF8EncStream& rEncStream)` → [`GetComputerIPs`](../../symbols/22.md#sym-2299c1414fa38d218e53d1736566fcb59d4d328b)
- [L2279–2315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2279-L2315) `void CSymEngine::GetComputerIPs(CXmlWriter& rXmlWriter)` → [`GetComputerIPs`](../../symbols/22.md#sym-2299c1414fa38d218e53d1736566fcb59d4d328b)
- [L2321–2330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2321-L2330) `void CSymEngine::GetDateTime(PTSTR pszDateTime, DWORD dwDateTimeSize)` → [`GetDateTime`](../../symbols/b6.md#sym-b67144669d4f7365ced9c8716f76b3f85bb692e2)
- [L2336–2344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2336-L2344) `void CSymEngine::GetTimeStamp(PTSTR pszTimeStamp, DWORD dwTimeStampSize)` → [`GetTimeStamp`](../../symbols/26.md#sym-26ad5a9fbea04feadd0260865d9182fe47208c8b)
- [L2552–2601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2552-L2601) `BOOL CSymEngine::GetErrorInfo(CXmlWriter& rXmlWriter, CNetStackTrace* pNetStackTrace, gcroot<Exception^> exception, DWORD dwNestedErrorLevel)` → [`GetErrorInfo`](../../symbols/5f.md#sym-5f60c892589bc348c4b47f20e5eb760cf90a96e9)
- [L2654–2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2654-L2698) `void CSymEngine::GetRegistersInfo(CXmlWriter& rXmlWriter)` → [`GetRegistersInfo`](../../symbols/d8.md#sym-d8fba45940bfcdf02c48996b7bac2aa1135a739d)
- [L2703–2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2703-L2712) `void CSymEngine::GetSysErrorInfo(CXmlWriter& rXmlWriter)` → [`GetSysErrorInfo`](../../symbols/41.md#sym-41cf66c2fcaa8115be530d9873d2073eee06f982)
- [L2717–2727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2717-L2727) `void CSymEngine::GetComErrorInfo(CXmlWriter& rXmlWriter)` → [`GetComErrorInfo`](../../symbols/93.md#sym-936801bdf7a83392557a919507b33dec50382caf)
- [L2732–2754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2732-L2754) `void CSymEngine::GetCpusInfo(CXmlWriter& rXmlWriter)` → [`GetCpusInfo`](../../symbols/28.md#sym-28589fca827e67e782b366186883abd7400f1c0c)
- [L2759–2771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2759-L2771) `void CSymEngine::GetOsInfo(CXmlWriter& rXmlWriter)` → [`GetOsInfo`](../../symbols/ff.md#sym-ff73f34ee6c766f7fa52cdc46a4bcf800020ce4d)
- [L2776–2787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2776-L2787) `void CSymEngine::GetMemInfo(CXmlWriter& rXmlWriter)` → [`GetMemInfo`](../../symbols/22.md#sym-223f83dfa954ef6fee1ed84cda3efb2a93bbb1c5)
- [L2911–2961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2911-L2961) `BOOL CSymEngine::AddFileToArchive(zipFile hZipFile, PCTSTR pszFilePath, PCTSTR pszFileName)` → [`AddFileToArchive`](../../symbols/76.md#sym-76cf2809ba53cb462557b1ac2aa1d0afcfaba860)
- [L2967–2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2967-L2992) `BOOL CSymEngine::WriteDump(PCTSTR pszFileName)` → [`WriteDump`](../../symbols/81.md#sym-81f0b6e72df4616a164b3fa333845c98e02f3c9e)
- [L3000–3029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3000-L3029) `BOOL CSymEngine::WriteReportFiles(PCTSTR pszFolderName, CEnumProcess* pEnumProcess)` → [`WriteReportFiles`](../../symbols/19.md#sym-19abab9cba141421b693154152a88527114d7e26)
- [L3036–3093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3036-L3093) `BOOL CSymEngine::ArchiveReportFiles(PCTSTR pszReportFolder, PCTSTR pszArchiveFileName)` → [`ArchiveReportFiles`](../../symbols/79.md#sym-79e94892709e32537a27bfb3b02d5e7b922f368f)
- [L3101–3109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3101-L3109) `BOOL CSymEngine::WriteReportArchive(PCTSTR pszArchiveFileName, CEnumProcess* pEnumProcess)` → [`WriteReportArchive`](../../symbols/0a.md#sym-0accd458b80b068f5fac22938673cfbd58e7e8f8)
- [L3116–3132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3116-L3132) `void CSymEngine::GetReportFileName(PCTSTR pszExtension, PTSTR pszFileName, DWORD dwBufferSize) const` → [`GetReportFileName`](../../symbols/e4.md#sym-e4e1de21540b3307ade6baf4a2984cf86218584c)
- [L3140–3162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3140-L3162) `BOOL CSymEngine::WriteLog(PCTSTR pszFileName, CEnumProcess* pEnumProcess)` → [`WriteLog`](../../symbols/99.md#sym-990e582d9d942fb693535d761017c566be1326b2)
- [L3168–3266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3168-L3266) `BOOL CSymEngine::GetNextStackTraceEntry(CStackTraceEntry& rEntry)` → [`GetNextStackTraceEntry`](../../symbols/3f.md#sym-3f423c8c85f1e43d6a6c70561d2942c9f04ff95f)
- [L3272–3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3272-L3286) `BOOL CSymEngine::CheckStackTrace(HMODULE hModule)` → [`CheckStackTrace`](../../symbols/b8.md#sym-b8de8c455bacdf9dcc016715f270b7ff1bacc60c)
- [L3294–3299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3294-L3299) `BOOL CSymEngine::WriteReport(PCTSTR pszFileName, CEnumProcess* pEnumProcess)` → [`WriteReport`](../../symbols/2f.md#sym-2f78e4c1b51465e926a5511df97a49769fc7cc4b)
- [L3306–3325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3306-L3325) `BOOL CSymEngine::AppendFileToReport(PCTSTR pszArchiveFileName, PCTSTR pszFileName)` → [`AppendFileToReport`](../../symbols/bd.md#sym-bd8026a310e0b1d4cef85430aa80d2e7ef7483f4)
- [L3332–3337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3332-L3337) `BOOL CSymEngine::GetFirstWin32StackTraceString(CUTF8EncStream& rEncStream, HANDLE hThread)` → [`GetFirstWin32StackTraceString`](../../symbols/95.md#sym-95b2402aac4eabc71dabcfbd2b9bf25da85a15fa)
- [L3344–3349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3344-L3349) `BOOL CSymEngine::GetFirstStackTraceEntry(CStackTraceEntry& rEntry, HANDLE hThread)` → [`GetFirstStackTraceEntry`](../../symbols/35.md#sym-359611331c837668241d05ba43528aa07e08405b)
- [L3354–3365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3354-L3365) `PCTSTR CSymEngine::GetLogFileExtension(void)` → [`GetLogFileExtension`](../../symbols/4c.md#sym-4cdee36abb7fa7862fa114029fded43f7d714635)
- [L3370–3373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3370-L3373) `PCTSTR CSymEngine::GetReportFileExtension(void)` → [`GetReportFileExtension`](../../symbols/54.md#sym-546fc39f21ed0c2b6eeddfb2f623093211ad3271)


### CSymEngine::CEngineParams::CEngineParams — [L42–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L42-L49)

`CSymEngine::CEngineParams::CEngineParams(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L44) **call_expression** `GetLocalTime(&m_DateTime)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L45) **assignment_expression** `m_pExceptionPointers = NULL`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L46) **assignment_expression** `m_eExceptionType = NO_EXCEPTION`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L47) **assignment_expression** `m_dwLastError = NOERROR`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L48) **call_expression** `MakeScreenShot()`


### CSymEngine::CEngineParams::CEngineParams — [L55–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L55-L64)

`CSymEngine::CEngineParams::CEngineParams(PEXCEPTION_POINTERS pExceptionPointers, EXCEPTION_TYPE eExceptionType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L57) **binary_expression** `eExceptionType != NO_EXCEPTION`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L57) **binary_expression** `pExceptionPointers != NULL`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L57) **binary_expression** `pExceptionPointers != NULL && eExceptionType != NO_EXCEPTION`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L57) **call_expression** `_ASSERTE(pExceptionPointers != NULL && eExceptionType != NO_EXCEPTION)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L58) **assignment_expression** `m_dwLastError = GetLastError()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L58) **call_expression** `GetLastError()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L59) **call_expression** `GetLocalTime(&m_DateTime)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L60) **assignment_expression** `m_pExceptionPointers = pExceptionPointers`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L61) **assignment_expression** `m_eExceptionType = eExceptionType`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L62) **call_expression** `::GetErrorInfo(0, &m_pErrorInfo)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L63) **call_expression** `MakeScreenShot()`


### CSymEngine::CEngineParams::MakeScreenShot — [L66–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L66-L72)

`void CSymEngine::CEngineParams::MakeScreenShot(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L68) **binary_expression** `(g_dwFlags & (BTF_DETAILEDMODE \| BTF_SCREENCAPTURE)) == (BTF_DETAILEDMODE \| BTF_SCREENCAPTURE)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L68) **binary_expression** `BTF_DETAILEDMODE \| BTF_SCREENCAPTURE`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L68) **binary_expression** `g_dwFlags & (BTF_DETAILEDMODE \| BTF_SCREENCAPTURE)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L68) **if_statement** `if ((g_dwFlags & (BTF_DETAILEDMODE \| BTF_SCREENCAPTURE)) == (BTF_DETAILEDMODE \| BTF_SCREENCAPTURE))`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L69) **assignment_expression** `m_pScreenShot = new CScreenShot()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L69) **new_expression** `new CScreenShot()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L71) **assignment_expression** `m_pScreenShot = NULL`


### CSymEngine::CStackTraceEntry::CStackTraceEntry — [L74–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L74-L85)

`CSymEngine::CStackTraceEntry::CStackTraceEntry(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L76) **assignment_expression** `*m_szModule = _T("<string>")`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L76) **call_expression** `_T("<string>")`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L77) **assignment_expression** `*m_szAddress = _T("<string>")`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L77) **call_expression** `_T("<string>")`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L78) **assignment_expression** `*m_szFunctionName = _T("<string>")`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L78) **call_expression** `_T("<string>")`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L79) **assignment_expression** `*m_szFunctionOffset = _T("<string>")`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L79) **call_expression** `_T("<string>")`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L80) **assignment_expression** `*m_szFunctionInfo = _T("<string>")`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L80) **call_expression** `_T("<string>")`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L81) **assignment_expression** `*m_szSourceFile = _T("<string>")`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L81) **call_expression** `_T("<string>")`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L82) **assignment_expression** `*m_szLineNumber = _T("<string>")`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L82) **call_expression** `_T("<string>")`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L83) **assignment_expression** `*m_szLineOffset = _T("<string>")`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L83) **call_expression** `_T("<string>")`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L84) **assignment_expression** `*m_szLineInfo = _T("<string>")`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L84) **call_expression** `_T("<string>")`


### CSymEngine::CErrorInfo::CErrorInfo — [L87–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L87-L92)

`CSymEngine::CErrorInfo::CErrorInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L89) **assignment_expression** `m_pszWhat = NULL`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L90) **assignment_expression** `*m_szProcessName = _T("<string>")`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L90) **call_expression** `_T("<string>")`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L91) **assignment_expression** `*m_szProcessID = _T("<string>")`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L91) **call_expression** `_T("<string>")`


### CSymEngine::CCpusInfo::CCpusInfo — [L94–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L94-L98)

`CSymEngine::CCpusInfo::CCpusInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L96) **assignment_expression** `m_pszCpuArch = NULL`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L97) **assignment_expression** `m_dwNumCpus = 0`


### CSymEngine::CCpuInfo::CCpuInfo — [L100–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L100-L105)

`CSymEngine::CCpuInfo::CCpuInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L102) **assignment_expression** `*m_szCpuId = _T("<string>")`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L102) **call_expression** `_T("<string>")`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L103) **assignment_expression** `*m_szCpuSpeed = _T("<string>")`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L103) **call_expression** `_T("<string>")`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L104) **assignment_expression** `*m_szCpuDescription = _T("<string>")`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L104) **call_expression** `_T("<string>")`


### CSymEngine::COsInfo::COsInfo — [L107–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L107-L115)

`CSymEngine::COsInfo::COsInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L109) **assignment_expression** `m_pszWinVersion = NULL`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L110) **assignment_expression** `*m_szSPVersion = _T("<string>")`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L110) **call_expression** `_T("<string>")`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L111) **assignment_expression** `*m_szBuildNumber = _T("<string>")`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L111) **call_expression** `_T("<string>")`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L113) **assignment_expression** `*m_szNetVersion = _T("<string>")`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L113) **call_expression** `_T("<string>")`


### CSymEngine::CMemInfo::CMemInfo — [L117–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L117-L124)

`CSymEngine::CMemInfo::CMemInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L119) **assignment_expression** `*m_szMemoryLoad = _T("<string>")`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L119) **call_expression** `_T("<string>")`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L120) **assignment_expression** `*m_szTotalPhys = _T("<string>")`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L120) **call_expression** `_T("<string>")`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L121) **assignment_expression** `*m_szAvailPhys = _T("<string>")`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L121) **call_expression** `_T("<string>")`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L122) **assignment_expression** `*m_szTotalPageFile = _T("<string>")`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L122) **call_expression** `_T("<string>")`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L123) **assignment_expression** `*m_szAvailPageFile = _T("<string>")`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L123) **call_expression** `_T("<string>")`


### CSymEngine::CSysErrorInfo::CopyData — [L129–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L129-L141)

`void CSymEngine::CSysErrorInfo::CopyData(const CSysErrorInfo& rErrorInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L131) **call_expression** `_tcscpy_s(m_szErrorCode, countof(m_szErrorCode), rErrorInfo.m_szErrorCode)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L131) **call_expression** `countof(m_szErrorCode)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L132) **if_statement** `if (rErrorInfo.m_pszMessageBuffer)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L134) **binary_expression** `_tcslen(rErrorInfo.m_pszMessageBuffer) + 1`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L134) **call_expression** `_tcslen(rErrorInfo.m_pszMessageBuffer)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L134) **init_declarator** `nMessageSize = _tcslen(rErrorInfo.m_pszMessageBuffer) + 1`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L135) **assignment_expression** `m_pszMessageBuffer = (PTSTR)LocalAlloc(LMEM_FIXED, nMessageSize)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L135) **call_expression** `LocalAlloc(LMEM_FIXED, nMessageSize)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L135) **cast_expression** `(PTSTR)LocalAlloc(LMEM_FIXED, nMessageSize)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L136) **if_statement** `if (m_pszMessageBuffer)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L137) **call_expression** `_tcscpy_s(m_pszMessageBuffer, nMessageSize, rErrorInfo.m_pszMessageBuffer)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L140) **assignment_expression** `m_pszMessageBuffer = NULL`


### CSymEngine::CSysErrorInfo::operator= — [L147–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L147-L152)

`CSymEngine::CSysErrorInfo& CSymEngine::CSysErrorInfo::operator=(const CSysErrorInfo& rErrorInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L149) **call_expression** `FreeData()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L150) **call_expression** `CopyData(rErrorInfo)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L151) **return_statement** `return *this;`


### CSymEngine::CRegistersValues::CRegistersValues — [L154–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L154-L193)

`CSymEngine::CRegistersValues::CRegistersValues(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L157) **assignment_expression** `*m_szEax = _T("<string>")`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L157) **call_expression** `_T("<string>")`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L158) **assignment_expression** `*m_szEbx = _T("<string>")`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L158) **call_expression** `_T("<string>")`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L159) **assignment_expression** `*m_szEcx = _T("<string>")`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L159) **call_expression** `_T("<string>")`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L160) **assignment_expression** `*m_szEdx = _T("<string>")`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L160) **call_expression** `_T("<string>")`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L161) **assignment_expression** `*m_szEsi = _T("<string>")`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L161) **call_expression** `_T("<string>")`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L162) **assignment_expression** `*m_szEdi = _T("<string>")`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L162) **call_expression** `_T("<string>")`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L163) **assignment_expression** `*m_szEsp = _T("<string>")`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L163) **call_expression** `_T("<string>")`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L164) **assignment_expression** `*m_szEbp = _T("<string>")`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L164) **call_expression** `_T("<string>")`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L165) **assignment_expression** `*m_szEip = _T("<string>")`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L165) **call_expression** `_T("<string>")`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L166) **assignment_expression** `*m_szSegCs = _T("<string>")`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L166) **call_expression** `_T("<string>")`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L167) **assignment_expression** `*m_szSegDs = _T("<string>")`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L167) **call_expression** `_T("<string>")`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L168) **assignment_expression** `*m_szSegSs = _T("<string>")`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L168) **call_expression** `_T("<string>")`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L169) **assignment_expression** `*m_szSegEs = _T("<string>")`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L169) **call_expression** `_T("<string>")`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L170) **assignment_expression** `*m_szSegFs = _T("<string>")`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L170) **call_expression** `_T("<string>")`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L171) **assignment_expression** `*m_szSegGs = _T("<string>")`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L171) **call_expression** `_T("<string>")`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L172) **assignment_expression** `*m_szEFlags = _T("<string>")`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L172) **call_expression** `_T("<string>")`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L174) **assignment_expression** `*m_szRax = _T("<string>")`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L174) **call_expression** `_T("<string>")`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L175) **assignment_expression** `*m_szRbx = _T("<string>")`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L175) **call_expression** `_T("<string>")`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L176) **assignment_expression** `*m_szRcx = _T("<string>")`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L176) **call_expression** `_T("<string>")`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L177) **assignment_expression** `*m_szRdx = _T("<string>")`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L177) **call_expression** `_T("<string>")`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L178) **assignment_expression** `*m_szRsi = _T("<string>")`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L178) **call_expression** `_T("<string>")`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L179) **assignment_expression** `*m_szRdi = _T("<string>")`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L179) **call_expression** `_T("<string>")`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L180) **assignment_expression** `*m_szRsp = _T("<string>")`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L180) **call_expression** `_T("<string>")`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L181) **assignment_expression** `*m_szRbp = _T("<string>")`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L181) **call_expression** `_T("<string>")`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L182) **assignment_expression** `*m_szRip = _T("<string>")`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L182) **call_expression** `_T("<string>")`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L183) **assignment_expression** `*m_szSegCs = _T("<string>")`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L183) **call_expression** `_T("<string>")`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L184) **assignment_expression** `*m_szSegDs = _T("<string>")`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L184) **call_expression** `_T("<string>")`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L185) **assignment_expression** `*m_szSegSs = _T("<string>")`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L185) **call_expression** `_T("<string>")`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L186) **assignment_expression** `*m_szSegEs = _T("<string>")`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L186) **call_expression** `_T("<string>")`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L187) **assignment_expression** `*m_szSegFs = _T("<string>")`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L187) **call_expression** `_T("<string>")`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L188) **assignment_expression** `*m_szSegGs = _T("<string>")`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L188) **call_expression** `_T("<string>")`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L189) **assignment_expression** `*m_szEFlags = _T("<string>")`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L189) **call_expression** `_T("<string>")`


### CSymEngine::SetEngineParameters — [L198–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L198-L211)

`void CSymEngine::SetEngineParameters(const CEngineParams& rParams)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L200) **assignment_expression** `m_pExceptionPointers = rParams.m_pExceptionPointers`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L201) **assignment_expression** `m_dwLastError = rParams.m_dwLastError`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L202) **assignment_expression** `m_DateTime = rParams.m_DateTime`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L203) **assignment_expression** `m_eExceptionType = rParams.m_eExceptionType`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L204) **assignment_expression** `m_dwExceptionAddress = m_pExceptionPointers != NULL ? (DWORD64)m_pExceptionPointers->ExceptionRecord->ExceptionAddress : MAXULONG_PTR`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L204) **binary_expression** `m_pExceptionPointers != NULL`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L204) **cast_expression** `(DWORD64)m_pExceptionPointers->ExceptionRecord->ExceptionAddress`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L204) **conditional_expression** `m_pExceptionPointers != NULL ? (DWORD64)m_pExceptionPointers->ExceptionRecord->ExceptionAddress : MAXULONG_PTR`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L205) **assignment_expression** `m_pScreenShot = rParams.m_pScreenShot`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L206) **assignment_expression** `m_pErrorInfo = rParams.m_pErrorInfo`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L207) **call_expression** `AdjustExceptionStackFrame()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L209) **assignment_expression** `m_pNetStackTrace = new CNetStackTrace()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L209) **new_expression** `new CNetStackTrace()`


### CSymEngine::ResetEngineParameters — [L213–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L213-L226)

`void CSymEngine::ResetEngineParameters(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L215) **assignment_expression** `m_pExceptionPointers = NULL`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L216) **assignment_expression** `m_dwLastError = NOERROR`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L217) **assignment_expression** `m_eExceptionType = NO_EXCEPTION`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L218) **assignment_expression** `m_dwExceptionAddress = MAXULONG_PTR`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L219) **assignment_expression** `m_pScreenShot = NULL`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L220) **assignment_expression** `m_pErrorInfo = NULL`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L221) **call_expression** `GetLocalTime(&m_DateTime)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L223) **delete_expression** `delete m_pNetStackTrace`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L224) **assignment_expression** `m_pNetStackTrace = NULL`


### CSymEngine::CSymEngine — [L231–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L231-L301)

`CSymEngine::CSymEngine(const CEngineParams& rParams)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L233) **call_expression** `_T("<string>")`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L233) **init_declarator** `szKernelDll[] = _T("<string>")`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L234) **assignment_expression** `m_hKernelDll = GetModuleHandle(szKernelDll)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L234) **call_expression** `GetModuleHandle(szKernelDll)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L235) **assignment_expression** `FOpenThread = m_hKernelDll ? (PFOpenThread)GetProcAddress(m_hKernelDll, "<string>") : NULL`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L235) **call_expression** `GetProcAddress(m_hKernelDll, "<string>")`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L235) **cast_expression** `(PFOpenThread)GetProcAddress(m_hKernelDll, "<string>")`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L235) **conditional_expression** `m_hKernelDll ? (PFOpenThread)GetProcAddress(m_hKernelDll, "<string>") : NULL`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L237) **call_expression** `_T("<string>")`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L237) **init_declarator** `szDbgHelpDll[] = _T("<string>")`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L239) **call_expression** `GetModuleFileName(g_hInstance, szDbgHelpPath, countof(szDbgHelpPath))`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L239) **call_expression** `countof(szDbgHelpPath)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L240) **call_expression** `PathRemoveFileSpec(szDbgHelpPath)`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L241) **call_expression** `PathAppend(szDbgHelpPath, szDbgHelpDll)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L243) **assignment_expression** `m_hDbgHelpDll = LoadLibrary(szDbgHelpPath)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L243) **call_expression** `LoadLibrary(szDbgHelpPath)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L244) **binary_expression** `m_hDbgHelpDll == NULL`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L244) **if_statement** `if (m_hDbgHelpDll == NULL)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L245) **assignment_expression** `m_hDbgHelpDll = LoadLibrary(szDbgHelpDll)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L245) **call_expression** `LoadLibrary(szDbgHelpDll)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L247) **assignment_expression** `m_hSymProcess = NULL`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L249) **assignment_expression** `m_pNetStackTrace = NULL`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L252) **binary_expression** `m_hDbgHelpDll != NULL`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L252) **if_statement** `if (m_hDbgHelpDll != NULL)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L254) **assignment_expression** `FSymGetOptions = (PFSymGetOptions)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L254) **call_expression** `GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L254) **cast_expression** `(PFSymGetOptions)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L255) **assignment_expression** `FSymSetOptions = (PFSymSetOptions)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L255) **call_expression** `GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L255) **cast_expression** `(PFSymSetOptions)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L256) **assignment_expression** `FSymInitialize = (PFSymInitialize)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L256) **call_expression** `GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L256) **cast_expression** `(PFSymInitialize)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L257) **assignment_expression** `FSymCleanup = (PFSymCleanup)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L257) **call_expression** `GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L257) **cast_expression** `(PFSymCleanup)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L258) **assignment_expression** `FSymGetModuleBase64 = (PFSymGetModuleBase64)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L258) **call_expression** `GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L258) **cast_expression** `(PFSymGetModuleBase64)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L259) **assignment_expression** `FSymFromAddr = (PFSymFromAddr)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L259) **call_expression** `GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L259) **cast_expression** `(PFSymFromAddr)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L260) **assignment_expression** `FSymGetLineFromAddr64 = (PFSymGetLineFromAddr64)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L260) **call_expression** `GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L260) **cast_expression** `(PFSymGetLineFromAddr64)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L261) **assignment_expression** `FStackWalk64 = (PFStackWalk64)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L261) **call_expression** `GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L261) **cast_expression** `(PFStackWalk64)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L262) **assignment_expression** `FSymFunctionTableAccess64 = (PFSymFunctionTableAccess64)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L262) **call_expression** `GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L262) **cast_expression** `(PFSymFunctionTableAccess64)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L263) **assignment_expression** `FMiniDumpWriteDump = (PFMiniDumpWriteDump)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L263) **call_expression** `GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L263) **cast_expression** `(PFMiniDumpWriteDump)GetProcAddress(m_hDbgHelpDll, "<string>")`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L265) **binary_expression** `FSymGetOptions && FSymSetOptions`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L265) **binary_expression** `FSymGetOptions && FSymSetOptions && FSymInitialize`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L265) **binary_expression** `FSymGetOptions && FSymSetOptions && FSymInitialize && FSymCleanup`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L265) **if_statement** `if (FSymGetOptions && FSymSetOptions && FSymInitialize && FSymCleanup && FSymGetModuleBase64 && FSymFromAddr && FSymGetLineFromAddr64 && FStackWalk64 && FSymFunctionTableAccess64 && FMiniDumpWriteDump)`
- [L265–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L265-L266) **binary_expression** `FSymGetOptions && FSymSetOptions && FSymInitialize && FSymCleanup && FSymGetModuleBase64`
- [L265–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L265-L266) **binary_expression** `FSymGetOptions && FSymSetOptions && FSymInitialize && FSymCleanup && FSymGetModuleBase64 && FSymFromAddr`
- [L265–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L265-L266) **binary_expression** `FSymGetOptions && FSymSetOptions && FSymInitialize && FSymCleanup && FSymGetModuleBase64 && FSymFromAddr && FSymGetLineFromAddr64`
- [L265–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L265-L267) **binary_expression** `FSymGetOptions && FSymSetOptions && FSymInitialize && FSymCleanup && FSymGetModuleBase64 && FSymFromAddr && FSymGetLineFromAddr64 && FStackWalk64`
- [L265–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L265-L267) **binary_expression** `FSymGetOptions && FSymSetOptions && FSymInitialize && FSymCleanup && FSymGetModuleBase64 && FSymFromAddr && FSymGetLineFromAddr64 && FStackWalk64 && FSymFunctionTableAccess64`
- [L265–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L265-L267) **binary_expression** `FSymGetOptions && FSymSetOptions && FSymInitialize && FSymCleanup && FSymGetModuleBase64 && FSymFromAddr && FSymGetLineFromAddr64 && FStackWalk64 && FSymFunctionTableAccess64 && FMiniDumpWriteDump`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L269) **call_expression** `FSymGetOptions()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L269) **init_declarator** `dwOptions = FSymGetOptions()`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L270) **binary_expression** `dwOptions \| SYMOPT_DEFERRED_LOADS`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L270) **binary_expression** `dwOptions \| SYMOPT_DEFERRED_LOADS \| SYMOPT_LOAD_LINES`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L270) **binary_expression** `dwOptions \| SYMOPT_DEFERRED_LOADS \| SYMOPT_LOAD_LINES \| SYMOPT_UNDNAME`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L270) **call_expression** `FSymSetOptions(dwOptions \| SYMOPT_DEFERRED_LOADS \| SYMOPT_LOAD_LINES \| SYMOPT_UNDNAME)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L272) **assignment_expression** `m_hSymProcess = GetCurrentProcess()`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L272) **call_expression** `GetCurrentProcess()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L273) **call_expression** `FSymInitialize(m_hSymProcess, NULL, TRUE)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L273) **if_statement** `if (FSymInitialize(m_hSymProcess, NULL, TRUE))`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L274) **call_expression** `SetEngineParameters(rParams)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L276) **assignment_expression** `m_hSymProcess = NULL`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L280) **call_expression** `FreeLibrary(m_hDbgHelpDll)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L281) **assignment_expression** `m_hDbgHelpDll = NULL`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L285) **binary_expression** `m_hDbgHelpDll == NULL`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L285) **if_statement** `if (m_hDbgHelpDll == NULL)`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L287) **assignment_expression** `FSymGetOptions = NULL`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L288) **assignment_expression** `FSymSetOptions = NULL`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L289) **assignment_expression** `FSymInitialize = NULL`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L290) **assignment_expression** `FSymCleanup = NULL`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L291) **assignment_expression** `FSymGetModuleBase64 = NULL`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L292) **assignment_expression** `FSymFromAddr = NULL`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L293) **assignment_expression** `FSymGetLineFromAddr64 = NULL`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L294) **assignment_expression** `FStackWalk64 = NULL`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L295) **assignment_expression** `FSymFunctionTableAccess64 = NULL`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L296) **assignment_expression** `FMiniDumpWriteDump = NULL`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L299) **binary_expression** `m_hSymProcess == NULL`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L299) **if_statement** `if (m_hSymProcess == NULL)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L300) **call_expression** `ResetEngineParameters()`


### CSymEngine::~CSymEngine — [L303–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L303-L312)

`CSymEngine::~CSymEngine(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L306) **delete_expression** `delete m_pNetStackTrace`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L308) **binary_expression** `m_hSymProcess != NULL`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L308) **if_statement** `if (m_hSymProcess != NULL)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L309) **call_expression** `FSymCleanup(m_hSymProcess)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L310) **binary_expression** `m_hDbgHelpDll != NULL`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L310) **if_statement** `if (m_hDbgHelpDll != NULL)`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L311) **call_expression** `FreeLibrary(m_hDbgHelpDll)`


### CSymEngine::CScreenShot::CScreenShot — [L314–413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L314-L413)

`CSymEngine::CScreenShot::CScreenShot(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L316) **assignment_expression** `m_dwNumMonitors = 0`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L317) **call_expression** `GetSystemMetrics(SM_CMONITORS)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L317) **init_declarator** `dwNumMonitors = GetSystemMetrics(SM_CMONITORS)`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L318) **assignment_expression** `m_arrBitmaps = new CBitmapInfo[dwNumMonitors]`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L318) **new_expression** `new CBitmapInfo[dwNumMonitors]`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L319) **binary_expression** `m_arrBitmaps == NULL`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L319) **if_statement** `if (m_arrBitmaps == NULL)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L320) **return_statement** `return;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L323) **assignment_expression** `dwDeviceNumber = 0`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L323) **assignment_expression** `dwMonitorNumber = dwDeviceNumber = 0`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L323) **binary_expression** `dwMonitorNumber < dwNumMonitors`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L323) **for_statement** `for (dwMonitorNumber = dwDeviceNumber = 0; dwMonitorNumber < dwNumMonitors; ++dwDeviceNumber)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L323) **update_expression** `++dwDeviceNumber`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L326) **assignment_expression** `DisplayDevice.cb = sizeof(DisplayDevice)`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L326) **sizeof_expression** `sizeof(DisplayDevice)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L327) **call_expression** `EnumDisplayDevices(NULL, dwDeviceNumber, &DisplayDevice, 0)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L327) **if_statement** `if (! EnumDisplayDevices(NULL, dwDeviceNumber, &DisplayDevice, 0))`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L327) **unary_expression** `! EnumDisplayDevices(NULL, dwDeviceNumber, &DisplayDevice, 0)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L328) **break_statement** `break;`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L329) **binary_expression** `(DisplayDevice.StateFlags & DISPLAY_DEVICE_ATTACHED_TO_DESKTOP) == 0`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L329) **binary_expression** `DisplayDevice.StateFlags & DISPLAY_DEVICE_ATTACHED_TO_DESKTOP`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L329) **if_statement** `if ((DisplayDevice.StateFlags & DISPLAY_DEVICE_ATTACHED_TO_DESKTOP) == 0)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L330) **continue_statement** `continue;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L331) **init_declarator** `bResult = FALSE`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L332) **call_expression** `CreateDC(DisplayDevice.DeviceName, NULL, NULL, NULL)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L332) **init_declarator** `hDisplayDC = CreateDC(DisplayDevice.DeviceName, NULL, NULL, NULL)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L333) **if_statement** `if (hDisplayDC)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L335) **call_expression** `GetDeviceCaps(hDisplayDC, HORZRES)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L335) **init_declarator** `nWidth = GetDeviceCaps(hDisplayDC, HORZRES)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L336) **call_expression** `GetDeviceCaps(hDisplayDC, VERTRES)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L336) **init_declarator** `nHeight = GetDeviceCaps(hDisplayDC, VERTRES)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L337) **call_expression** `CreateCompatibleBitmap(hDisplayDC, nWidth, nHeight)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L337) **init_declarator** `hBitmap = CreateCompatibleBitmap(hDisplayDC, nWidth, nHeight)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L338) **if_statement** `if (hBitmap)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L340) **call_expression** `CreateCompatibleDC(hDisplayDC)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L340) **init_declarator** `hMemDC = CreateCompatibleDC(hDisplayDC)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L341) **if_statement** `if (hMemDC)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L343) **binary_expression** `m_arrBitmaps + dwMonitorNumber`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L343) **init_declarator** `* pBitmapInfo = m_arrBitmaps + dwMonitorNumber`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L345) **call_expression** `SelectBitmap(hMemDC, hBitmap)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L345) **init_declarator** `hbmpSafeBitmap = SelectBitmap(hMemDC, hBitmap)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L346) **call_expression** `BitBlt(hMemDC, 0, 0, nWidth, nHeight, hDisplayDC, 0, 0, SRCCOPY)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L349) **call_expression** `GetObject(hBitmap, sizeof(bmpInfo), &bmpInfo)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L349) **sizeof_expression** `sizeof(bmpInfo)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L350) **binary_expression** `bmpInfo.bmPlanes * bmpInfo.bmBitsPixel`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L350) **init_declarator** `wBmpBits = bmpInfo.bmPlanes * bmpInfo.bmBitsPixel`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L351) **binary_expression** `wBmpBits <= 1`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L351) **if_statement** `if (wBmpBits <= 1)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L353) **assignment_expression** `wBmpBits = 1`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L354) **assignment_expression** `wPalSize = 2`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L356) **binary_expression** `wBmpBits <= 4`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L356) **if_statement** `if (wBmpBits <= 4)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L358) **assignment_expression** `wBmpBits = 4`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L359) **assignment_expression** `wPalSize = 16`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L361) **binary_expression** `wBmpBits <= 8`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L361) **if_statement** `if (wBmpBits <= 8)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L363) **assignment_expression** `wBmpBits = 8`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L364) **assignment_expression** `wPalSize = 256`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L368) **assignment_expression** `wBmpBits = 16`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L369) **assignment_expression** `wPalSize = 0`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L372) **assignment_expression** `pBitmapInfo->m_dwBmpHdrSize = sizeof(BITMAPINFOHEADER) + wPalSize * sizeof(RGBQUAD)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L372) **binary_expression** `sizeof(BITMAPINFOHEADER) + wPalSize * sizeof(RGBQUAD)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L372) **binary_expression** `wPalSize * sizeof(RGBQUAD)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L372) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L372) **sizeof_expression** `sizeof(RGBQUAD)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L373) **assignment_expression** `pBitmapInfo->m_pBmpInfo = (PBITMAPINFO)new BYTE[pBitmapInfo->m_dwBmpHdrSize]`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L373) **cast_expression** `(PBITMAPINFO)new BYTE[pBitmapInfo->m_dwBmpHdrSize]`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L373) **new_expression** `new BYTE[pBitmapInfo->m_dwBmpHdrSize]`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L374) **if_statement** `if (pBitmapInfo->m_pBmpInfo)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L376) **call_expression** `ZeroMemory(pBitmapInfo->m_pBmpInfo, pBitmapInfo->m_dwBmpHdrSize)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L377) **init_declarator** `& bmpHdr = pBitmapInfo->m_pBmpInfo->bmiHeader`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L378) **assignment_expression** `bmpHdr.biSize = sizeof(bmpHdr)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L378) **sizeof_expression** `sizeof(bmpHdr)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L379) **assignment_expression** `bmpHdr.biWidth = nWidth`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L380) **assignment_expression** `bmpHdr.biHeight = nHeight`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L381) **assignment_expression** `bmpHdr.biPlanes = 1`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L382) **assignment_expression** `bmpHdr.biBitCount = wBmpBits`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L383) **assignment_expression** `bmpHdr.biCompression = BI_RGB`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L386) **call_expression** `GetDIBits(hMemDC, hBitmap, 0, nHeight, NULL, pBitmapInfo->m_pBmpInfo, DIB_RGB_COLORS)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L387) **binary_expression** `bmpHdr.biSizeImage == 0`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L387) **if_statement** `if (bmpHdr.biSizeImage == 0)`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L388) **assignment_expression** `bmpHdr.biSizeImage = (wBmpBits * nWidth + 31) / 32 * 4 * nHeight`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L388) **binary_expression** `(wBmpBits * nWidth + 31) / 32`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L388) **binary_expression** `(wBmpBits * nWidth + 31) / 32 * 4`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L388) **binary_expression** `(wBmpBits * nWidth + 31) / 32 * 4 * nHeight`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L388) **binary_expression** `wBmpBits * nWidth`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L388) **binary_expression** `wBmpBits * nWidth + 31`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L389) **assignment_expression** `pBitmapInfo->m_dwBitsArraySize = bmpHdr.biSizeImage`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L390) **assignment_expression** `pBitmapInfo->m_pBitsArray = new BYTE[pBitmapInfo->m_dwBitsArraySize]`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L390) **new_expression** `new BYTE[pBitmapInfo->m_dwBitsArraySize]`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L391) **if_statement** `if (pBitmapInfo->m_pBitsArray)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L393) **call_expression** `GetDIBits(hMemDC, hBitmap, 0, nHeight, pBitmapInfo->m_pBitsArray, pBitmapInfo->m_pBmpInfo, DIB_RGB_COLORS)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L393) **if_statement** `if (GetDIBits(hMemDC, hBitmap, 0, nHeight, pBitmapInfo->m_pBitsArray, pBitmapInfo->m_pBmpInfo, DIB_RGB_COLORS))`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L394) **assignment_expression** `bResult = TRUE`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L398) **if_statement** `if (! bResult)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L398) **unary_expression** `! bResult`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L399) **call_expression** `pBitmapInfo->Free()`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L401) **update_expression** `++dwMonitorNumber`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L403) **call_expression** `SelectBitmap(hMemDC, hbmpSafeBitmap)`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L404) **call_expression** `DeleteDC(hMemDC)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L406) **call_expression** `DeleteBitmap(hBitmap)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L408) **call_expression** `DeleteDC(hDisplayDC)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L412) **assignment_expression** `m_dwNumMonitors = dwMonitorNumber`


### CSymEngine::CScreenShot::WriteScreenShot — [L419–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L419-L448)

`BOOL CSymEngine::CScreenShot::WriteScreenShot(PCTSTR pszFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L421) **binary_expression** `dwMonitorNumber < m_dwNumMonitors`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L421) **for_statement** `for (DWORD dwMonitorNumber = 0; dwMonitorNumber < m_dwNumMonitors; ++dwMonitorNumber)`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L421) **init_declarator** `dwMonitorNumber = 0`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L421) **update_expression** `++dwMonitorNumber`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L423) **binary_expression** `m_arrBitmaps + dwMonitorNumber`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L423) **init_declarator** `* pBitmapInfo = m_arrBitmaps + dwMonitorNumber`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L425) **binary_expression** `pBitmapInfo->m_pBmpInfo == NULL`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L425) **if_statement** `if (pBitmapInfo->m_pBmpInfo == NULL)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L426) **return_statement** `return FALSE;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L428) **binary_expression** `m_dwNumMonitors > 1`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L428) **if_statement** `if (m_dwNumMonitors > 1)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L429) **binary_expression** `dwMonitorNumber + 1`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L429) **call_expression** `_T("<string>")`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L429) **call_expression** `_stprintf_s(szFileName, countof(szFileName), _T("<string>"), pszFileName, dwMonitorNumber + 1)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L429) **call_expression** `countof(szFileName)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L431) **call_expression** `_T("<string>")`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L431) **call_expression** `_stprintf_s(szFileName, countof(szFileName), _T("<string>"), pszFileName)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L431) **call_expression** `countof(szFileName)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L432) **call_expression** `CreateFile(szFileName, GENERIC_WRITE, 0, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L432) **init_declarator** `hFile = CreateFile(szFileName, GENERIC_WRITE, 0, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L433) **binary_expression** `hFile == INVALID_HANDLE_VALUE`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L433) **if_statement** `if (hFile == INVALID_HANDLE_VALUE)`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L434) **return_statement** `return FALSE;`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L436) **call_expression** `ZeroMemory(&bmpfh, sizeof(bmpfh))`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L436) **sizeof_expression** `sizeof(bmpfh)`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L437) **assignment_expression** `bmpfh.bfType = "<string>"`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L438) **assignment_expression** `bmpfh.bfOffBits = sizeof(bmpfh) + pBitmapInfo->m_dwBmpHdrSize`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L438) **binary_expression** `sizeof(bmpfh) + pBitmapInfo->m_dwBmpHdrSize`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L438) **sizeof_expression** `sizeof(bmpfh)`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L439) **assignment_expression** `bmpfh.bfSize = bmpfh.bfOffBits + pBitmapInfo->m_dwBitsArraySize`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L439) **binary_expression** `bmpfh.bfOffBits + pBitmapInfo->m_dwBitsArraySize`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L441) **call_expression** `WriteFile(hFile, &bmpfh, sizeof(bmpfh), &dwProcessedNumber, NULL)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L441) **sizeof_expression** `sizeof(bmpfh)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L442) **call_expression** `WriteFile(hFile, pBitmapInfo->m_pBmpInfo, pBitmapInfo->m_dwBmpHdrSize, &dwProcessedNumber, NULL)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L443) **call_expression** `WriteFile(hFile, pBitmapInfo->m_pBitsArray, pBitmapInfo->m_dwBitsArraySize, &dwProcessedNumber, NULL)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L444) **call_expression** `CloseHandle(hFile)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L447) **return_statement** `return TRUE;`


### CSymEngine::AdjustExceptionStackFrame — [L453–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L453-L521)

`BOOL CSymEngine::AdjustExceptionStackFrame(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L455) **binary_expression** `m_hDbgHelpDll == NULL`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L455) **if_statement** `if (m_hDbgHelpDll == NULL)`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L456) **return_statement** `return FALSE;`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L457) **init_declarator** `bFoundThrowingFrame = FALSE`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L458) **binary_expression** `m_eExceptionType != WIN32_EXCEPTION`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L458) **if_statement** `if (m_eExceptionType != WIN32_EXCEPTION)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L461) **call_expression** `InitStackTrace(&stFrame)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L461) **if_statement** `if (! InitStackTrace(&stFrame))`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L461) **unary_expression** `! InitStackTrace(&stFrame)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L462) **return_statement** `return FALSE;`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L464) **call_expression** `GetCurrentThread()`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L464) **init_declarator** `hThread = GetCurrentThread()`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L465) **init_declarator** `ctxSafe = m_StartExceptionContext`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L466) **for_statement** `for (;;)`
- [L468–476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L468-L476) **call_expression** `FStackWalk64(IMAGE_FILE_MACHINE_TYPE, m_hSymProcess, hThread, &stFrame, &m_StartExceptionContext, ReadProcessMemoryProc64, FSymFunctionTableAccess64, FSymGetModuleBase64, NULL)`
- [L468–476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L468-L476) **init_declarator** `bResult = FStackWalk64(IMAGE_FILE_MACHINE_TYPE, m_hSymProcess, hThread, &stFrame, &m_StartExceptionContext, ReadProcessMemoryProc64, FSymFunctionTableAccess64, FSymGetModuleBase64, NULL)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L477) **binary_expression** `! bResult \|\| bFoundThrowingFrame`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L477) **if_statement** `if (! bResult \|\| bFoundThrowingFrame)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L477) **unary_expression** `! bResult`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L479) **if_statement** `if (bFoundThrowingFrame)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L480) **assignment_expression** `m_dwExceptionAddress = stFrame.AddrPC.Offset`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L482) **assignment_expression** `m_StartExceptionContext = ctxSafe`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L483) **break_statement** `break;`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L486) **call_expression** `ZeroMemory(arrSymBuffer, sizeof(arrSymBuffer))`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L486) **sizeof_expression** `sizeof(arrSymBuffer)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L487) **cast_expression** `(PSYMBOL_INFO)arrSymBuffer`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L487) **init_declarator** `pSymbol = (PSYMBOL_INFO)arrSymBuffer`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L488) **assignment_expression** `pSymbol->SizeOfStruct = sizeof(*pSymbol)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L488) **sizeof_expression** `sizeof(*pSymbol)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L489) **assignment_expression** `pSymbol->MaxNameLen = sizeof(arrSymBuffer) - sizeof(*pSymbol) + 1`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L489) **binary_expression** `sizeof(arrSymBuffer) - sizeof(*pSymbol)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L489) **binary_expression** `sizeof(arrSymBuffer) - sizeof(*pSymbol) + 1`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L489) **sizeof_expression** `sizeof(*pSymbol)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L489) **sizeof_expression** `sizeof(arrSymBuffer)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L491) **call_expression** `FSymFromAddr(m_hSymProcess, stFrame.AddrPC.Offset, &dwDisplacement64, pSymbol)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L491) **if_statement** `if (FSymFromAddr(m_hSymProcess, stFrame.AddrPC.Offset, &dwDisplacement64, pSymbol))`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L493) **switch_statement** `switch (m_eExceptionType)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L495) **case_statement** `case CPP_EXCEPTION`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L496) **binary_expression** `strcmp(pSymbol->Name, "<string>") == 0`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L496) **call_expression** `strcmp(pSymbol->Name, "<string>")`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L496) **if_statement** `if (strcmp(pSymbol->Name, "<string>") == 0 \|\| strcmp(pSymbol->Name, "<string>") == 0)`
- [L496–497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L496-L497) **binary_expression** `strcmp(pSymbol->Name, "<string>") == 0 \|\| strcmp(pSymbol->Name, "<string>") == 0`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L497) **binary_expression** `strcmp(pSymbol->Name, "<string>") == 0`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L497) **call_expression** `strcmp(pSymbol->Name, "<string>")`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L499) **assignment_expression** `bFoundThrowingFrame = TRUE`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L501) **break_statement** `break;`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L503) **case_statement** `case NET_EXCEPTION`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L504) **binary_expression** `strcmp(pSymbol->Name, "<string>") == 0`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L504) **call_expression** `strcmp(pSymbol->Name, "<string>")`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L504) **if_statement** `if (strcmp(pSymbol->Name, "<string>") == 0)`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L506) **assignment_expression** `bFoundThrowingFrame = TRUE`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L508) **break_statement** `break;`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L510) **case_statement** `case NO_EXCEPTION`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L511) **binary_expression** `strcmp(pSymbol->Name, "<string>") == 0`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L511) **call_expression** `strcmp(pSymbol->Name, "<string>")`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L511) **if_statement** `if (strcmp(pSymbol->Name, "<string>") == 0)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L513) **assignment_expression** `bFoundThrowingFrame = TRUE`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L515) **break_statement** `break;`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L520) **return_statement** `return bFoundThrowingFrame;`


### CSymEngine::ConvertExceptionCodeToString — [L527–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L527-L560)

`PCTSTR CSymEngine::ConvertExceptionCodeToString(DWORD dwException)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L532) **switch_statement** `switch (dwException)`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L534) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(ACCESS_VIOLATION)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L535) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(DATATYPE_MISALIGNMENT)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L536) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(BREAKPOINT)`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L537) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(SINGLE_STEP)`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L538) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(ARRAY_BOUNDS_EXCEEDED)`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L539) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(FLT_DENORMAL_OPERAND)`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L540) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(FLT_DIVIDE_BY_ZERO)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L541) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(FLT_INEXACT_RESULT)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L542) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(FLT_INVALID_OPERATION)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L543) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(FLT_OVERFLOW)`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L544) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(FLT_STACK_CHECK)`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L545) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(FLT_UNDERFLOW)`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L546) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(INT_DIVIDE_BY_ZERO)`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L547) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(INT_OVERFLOW)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L548) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(PRIV_INSTRUCTION)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L549) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(IN_PAGE_ERROR)`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L550) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(ILLEGAL_INSTRUCTION)`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L551) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(NONCONTINUABLE_EXCEPTION)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L552) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(STACK_OVERFLOW)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L553) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(INVALID_DISPOSITION)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L554) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(GUARD_PAGE)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L555) **call_expression** `CONVERT_EXCEPTION_CODE_TO_STRING(INVALID_HANDLE)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L556) **case_statement** `default`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L556) **return_statement** `return NULL;`


### CSymEngine::GetSysErrorInfo — [L565–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L565-L577)

`void CSymEngine::GetSysErrorInfo(CSysErrorInfo& rErrorInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L567) **if_statement** `if (m_dwLastError)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L569) **call_expression** `_T("<string>")`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L569) **call_expression** `_stprintf_s(rErrorInfo.m_szErrorCode, countof(rErrorInfo.m_szErrorCode), _T("<string>"), m_dwLastError)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L569) **call_expression** `countof(rErrorInfo.m_szErrorCode)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L570) **binary_expression** `rErrorInfo.m_pszMessageBuffer == NULL`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L570) **call_expression** `_ASSERTE(rErrorInfo.m_pszMessageBuffer == NULL)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L571) **binary_expression** `FORMAT_MESSAGE_ALLOCATE_BUFFER \| FORMAT_MESSAGE_IGNORE_INSERTS`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L571) **binary_expression** `FORMAT_MESSAGE_ALLOCATE_BUFFER \| FORMAT_MESSAGE_IGNORE_INSERTS \| FORMAT_MESSAGE_FROM_SYSTEM`
- [L571–573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L571-L573) **call_expression** `FormatMessage(FORMAT_MESSAGE_ALLOCATE_BUFFER \| FORMAT_MESSAGE_IGNORE_INSERTS \| FORMAT_MESSAGE_FROM_SYSTEM, NULL, m_dwLastError, MAKELANGID(LANG_NEUTRAL, SUBLANG_NEUTRAL), (PTSTR)&rErrorInfo.m_pszMessageBuffer, 0, NULL)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L572) **call_expression** `MAKELANGID(LANG_NEUTRAL, SUBLANG_NEUTRAL)`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L573) **binary_expression** `(PTSTR)&rErrorInfo.m_pszMessageBuffer`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L574) **if_statement** `if (rErrorInfo.m_pszMessageBuffer)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L575) **call_expression** `TrimSpaces(rErrorInfo.m_pszMessageBuffer)`


### CSymEngine::GetSysErrorString — [L582–595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L582-L595)

`void CSymEngine::GetSysErrorString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L585) **call_expression** `GetSysErrorInfo(ErrorInfo)`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L586) **if_statement** `if (*ErrorInfo.m_szErrorCode)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L588) **call_expression** `rEncStream.WriteUTF8Bin(ErrorInfo.m_szErrorCode)`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L589) **binary_expression** `ErrorInfo.m_pszMessageBuffer && *ErrorInfo.m_pszMessageBuffer`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L589) **if_statement** `if (ErrorInfo.m_pszMessageBuffer && *ErrorInfo.m_pszMessageBuffer)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L591) **call_expression** `rEncStream.WriteAscii("<string>")`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L592) **call_expression** `rEncStream.WriteUTF8Bin(ErrorInfo.m_pszMessageBuffer)`


### CSymEngine::GetComErrorInfo — [L601–647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L601-L647)

`BOOL CSymEngine::GetComErrorInfo(CComErrorInfo& rErrorInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L603) **if_statement** `if (! m_pErrorInfo)`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L603) **unary_expression** `! m_pErrorInfo`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L604) **return_statement** `return FALSE;`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L606) **init_declarator** `bstrDescription = NULL`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L607) **call_expression** `m_pErrorInfo->GetDescription(&bstrDescription)`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L607) **init_declarator** `hRes = m_pErrorInfo->GetDescription(&bstrDescription)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L608) **binary_expression** `SUCCEEDED(hRes) && bstrDescription`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L608) **call_expression** `SUCCEEDED(hRes)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L608) **if_statement** `if (SUCCEEDED(hRes) && bstrDescription)`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L610) **if_statement** `if (*bstrDescription)`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L611) **assignment_expression** `rErrorInfo.m_strDescription = bstrDescription`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L612) **call_expression** `SysFreeString(bstrDescription)`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L613) **assignment_expression** `bstrDescription = NULL`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L616) **init_declarator** `bstrHelpFile = NULL`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L617) **assignment_expression** `hRes = m_pErrorInfo->GetHelpFile(&bstrHelpFile)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L617) **call_expression** `m_pErrorInfo->GetHelpFile(&bstrHelpFile)`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L618) **binary_expression** `SUCCEEDED(hRes) && bstrHelpFile`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L618) **call_expression** `SUCCEEDED(hRes)`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L618) **if_statement** `if (SUCCEEDED(hRes) && bstrHelpFile)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L620) **if_statement** `if (*bstrHelpFile)`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L621) **assignment_expression** `rErrorInfo.m_strHelpFile = bstrHelpFile`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L622) **call_expression** `SysFreeString(bstrHelpFile)`
