# RanSource/BugTrap/BugTrap.cpp — part 1

[Back to file index](BugTrap.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L16) `resource.h` — relative-exact: [RanSource/BugTrap/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/resource.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L17) `BugTrap.h` — relative-exact: [RanSource/BugTrap/BugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L18) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L19) `BugTrapUI.h` — relative-exact: [RanSource/BugTrap/BugTrapUI.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L20) `Array.h` — relative-exact: [RanSource/BugTrap/Array.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L21) `XmlReader.h` — relative-exact: [RanSource/BugTrap/XmlReader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L22) `TextLogFile.h` — relative-exact: [RanSource/BugTrap/TextLogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L23) `XmlLogFile.h` — relative-exact: [RanSource/BugTrap/XmlLogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L24) `LogStream.h` — relative-exact: [RanSource/BugTrap/LogStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogStream.h)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L25) `ModuleImportTable.h` — relative-exact: [RanSource/BugTrap/ModuleImportTable.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L26) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)


## Types, fields, declarations, enumerators and macros
- [L29–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L29-L30) **preproc_def** `#define new DEBUG_NEW`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L33) **declaration** `static CRITICAL_SECTION g_csMutualLogAccess;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L35) **declaration** `static CRITICAL_SECTION g_csConsoleAccess;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L37) **declaration** `static CRITICAL_SECTION g_csHandlerSync;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L39) **declaration** `static BOOL g_bInDllMain = FALSE;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L41) **declaration** `static HANDLE g_hLogRequestComplete = NULL;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L43) **declaration** `static BOOL g_bLoggingEnabled = FALSE;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L45) **declaration** `static DWORD g_dwNumLogRequests = 0;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L47) **declaration** `static CArray<CLogFile*, CDynamicTraits<CLogFile*> > g_arrLogFiles;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L49) **declaration** `static PTOP_LEVEL_EXCEPTION_FILTER g_pfnOldExceptionFilter = NULL;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L51) **declaration** `static CModuleImportTable g_ModuleImportTable;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L55) **declaration** `static _CrtMemState g_MemState;`
- [L1491–1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1491-L1495) **struct_specifier** `LANGANDCODEPAGE`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1493) **field_declaration** `LANGID wLanguage;`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1494) **field_declaration** `WORD wCodePage;`
- [L1689–1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1689-L1697) **struct_specifier** `REGKEY_SYNONYM`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1692) **field_declaration** `HKEY hKey;`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1694) **field_declaration** `PCTSTR pszName;`
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1696) **field_declaration** `PCTSTR pszFullName;`
- [L1733–1767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1733-L1767) **struct_specifier** `REGEXPORT_DATA`
- [L1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1736) **field_declaration** `TCHAR szRegPathBuffer[MAX_PATH];`
- [L1738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1738) **field_declaration** `PCTSTR pszRootName;`
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1740) **field_declaration** `HANDLE hFile;`
- [L1742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1742) **field_declaration** `TCHAR arrFileBuffer[1024];`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1744) **field_declaration** `DWORD dwFileBufferPos;`
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1746) **field_declaration** `PBYTE pbValueBuffer;`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1748) **field_declaration** `DWORD dwValueSize;`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1750) **field_declaration** `DWORD dwValueBufferSize;`
- [L1753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1753) **field_declaration** `PBYTE pbAuxiliaryBuffer;`
- [L1755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1755) **field_declaration** `DWORD dwAuxiliarySize;`
- [L1757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1757) **field_declaration** `DWORD dwAuxiliaryBufferSize;`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1760) **field_declaration** `TCHAR szName[MAX_PATH];`
- [L1762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1762) **field_declaration** `DWORD dwNameSize;`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1764) **field_declaration** `TCHAR szAuxiliaryBuffer[128];`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1766) **field_declaration** `FILETIME ftime;`
- [L1987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1987) **declaration** `static void ExportRegKey(REGEXPORT_DATA& rRegData, HKEY hKey, DWORD dwRegPathLength);`


## Conditional compilation and directives
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L28) `#ifdef _DEBUG`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L29) `#define new DEBUG_NEW`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L30) `#endif`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L53) `#if defined _CRTDBG_MAP_ALLOC && defined _DEBUG`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L56) `#endif`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L247) `#ifdef _MANAGED`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L250) `#endif`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L288) `#ifdef _MANAGED`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L290) `#else`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L292) `#endif`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L321) `#ifdef _MANAGED`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L323) `#endif`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L329) `#ifdef _MANAGED`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L331) `#endif`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L393) `#if defined _CRTDBG_MAP_ALLOC && defined _DEBUG`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L398) `#endif`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L510) `#ifndef _MANAGED`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L513) `#endif`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L534) `#if defined _CRTDBG_MAP_ALLOC && defined _DEBUG`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L535) `#ifndef _MANAGED`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L539) `#endif`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L543) `#endif`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L550) `#if defined _CRTDBG_MAP_ALLOC && defined _DEBUG`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L555) `#endif`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L602) `#ifdef _MANAGED`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L604) `#else`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L607) `#endif`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1144) `#ifdef _MANAGED`
- [L1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1149) `#endif`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1548) `#ifdef _MANAGED`
- [L1553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1553) `#else`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1555) `#endif`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1564) `#ifdef _MANAGED`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1567) `#else`
- [L1570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1570) `#endif`
- [L1579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1579) `#ifdef _MANAGED`
- [L1582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1582) `#else`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1584) `#endif`
- [L1751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1751) `#ifndef _UNICODE`
- [L1758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1758) `#endif`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1783) `#ifdef _UNICODE`
- [L1805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1805) `#endif`
- [L1884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1884) `#ifndef _UNICODE`
- [L1913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1913) `#endif`
- [L1971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1971) `#ifdef _UNICODE`
- [L1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1973) `#else`
- [L1976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1976) `#endif`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2091) `#ifndef _UNICODE`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2095) `#endif`
- [L2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2099) `#ifdef _UNICODE`
- [L2101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2101) `#endif`
- [L2121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2121) `#ifndef _UNICODE`
- [L2124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2124) `#endif`


## Function list
- [L62–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L62-L89) `static BOOL RequestMorePrivileges(void)` → [`RequestMorePrivileges`](../../symbols/8f.md#sym-8f78738293f0a707b98ca77ee51d5a6e7f6a1b9d)
- [L94–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L94-L105) `static void StopLogging(void)` → [`StopLogging`](../../symbols/6f.md#sym-6fa7a56819c55066c8811c3362d66ea1c9902812)
- [L111–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L111-L120) `static void SaveLogLinkEntries(bool bCrash)` → [`SaveLogLinkEntries`](../../symbols/50.md#sym-501a1294247106fd2cac8178962417543fddd640)
- [L126–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L126-L137) `static void SaveLogFiles(bool bCrash)` → [`SaveLogFiles`](../../symbols/bd.md#sym-bdd873ba4f24b4aed9d6fc889a5c1d85de88e59d)
- [L143–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L143-L148) `static void FlushLogFiles(bool bCrash)` → [`FlushLogFiles`](../../symbols/db.md#sym-db86844e0d4a1b682f3e4330543b9232484928d8)
- [L154–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L154-L162) `static BOOL EnterLogFunction(void)` → [`EnterLogFunction`](../../symbols/ca.md#sym-cae84cb485691954e6e2fecf248c37d7bb6b3ae7)
- [L167–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L167-L174) `static void LeaveLogFunction(void)` → [`LeaveLogFunction`](../../symbols/6b.md#sym-6b46fb38c9decdc9efc4e82e7ab5e39d18d97093)
- [L181–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L181-L187) `static inline CLogFile* EnterLogFunction(CLogFile* pLogFile)` → [`EnterLogFunction`](../../symbols/ca.md#sym-cae84cb485691954e6e2fecf248c37d7bb6b3ae7)
- [L193–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L193-L199) `static inline CLogFile* GetLogFileObject(INT_PTR iHandle)` → [`GetLogFileObject`](../../symbols/04.md#sym-04fa74fbf9c7b298d6045f2ae0ffe93ed99600c9)
- [L206–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L206-L210) `static inline CLogFile* EnterLogFunction(INT_PTR iHandle)` → [`EnterLogFunction`](../../symbols/ca.md#sym-cae84cb485691954e6e2fecf248c37d7bb6b3ae7)
- [L216–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L216-L221) `static inline void LeaveLogFunction(CLogFile* pLogFile)` → [`LeaveLogFunction`](../../symbols/6b.md#sym-6b46fb38c9decdc9efc4e82e7ab5e39d18d97093)
- [L226–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L226-L237) `static void FreeGlobalData(void)` → [`FreeGlobalData`](../../symbols/d4.md#sym-d4678aa87c1e65b22713cc59707cb7f251c2e560)
- [L243–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L243-L262) `static void InitSymEngine(CSymEngine::CEngineParams& rParams)` → [`InitSymEngine`](../../symbols/1c.md#sym-1cf4c8ad9e2fdf0a2778d180e694d7a481ec1589)
- [L267–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L267-L279) `static void FreeSymEngine(void)` → [`FreeSymEngine`](../../symbols/b1.md#sym-b1e603d26f6fe82cdabb7ab9354ad4d97b969fea)
- [L284–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L284-L294) `static inline void ReadVersionInfo(void)` → [`ReadVersionInfo`](../../symbols/b4.md#sym-b4c28c582b99059d00931b336ccc5be61408aba3)
- [L300–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L300-L347) `static BOOL HandleException(CSymEngine::CEngineParams& rParams)` → [`HandleException`](../../symbols/58.md#sym-58f394fccd55b5fad1ea45ca4177615005a1634f)
- [L354–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L354-L372) `static inline BOOL RestartApplication(void)` → [`RestartApplication`](../../symbols/81.md#sym-81d3acc6f84e0f3e2ab8889813811d58064a7e5c)
- [L380–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L380-L414) `static LONG GenericFilter(PEXCEPTION_POINTERS pExceptionPointers, CSymEngine::EXCEPTION_TYPE eExceptionType)` → [`GenericFilter`](../../symbols/e4.md#sym-e4fba1a0c392410393509b2853bab93edd2d55f2)
- [L424–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L424-L434) `static BOOL WriteLogEntry(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, CLogFile::ENTRY_MODE eEntryMode, PCTSTR pszEntry)` → [`WriteLogEntry`](../../symbols/8a.md#sym-8ae9f2816439736e0562886bdb6b4500f858b8cf)
- [L445–455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L445-L455) `static BOOL WriteLogEntry(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, CLogFile::ENTRY_MODE eEntryMode, PCTSTR pszFormat, va_list argList)` → [`WriteLogEntry`](../../symbols/8a.md#sym-8ae9f2816439736e0562886bdb6b4500f858b8cf)
- [L460–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L460-L472) `static void SetDefaultReportPath(void)` → [`SetDefaultReportPath`](../../symbols/3e.md#sym-3e9706b812cbc30c10231df1ee1c68a36d8586aa)
- [L477–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L477-L494) `static void AttachProcess(void)` → [`AttachProcess`](../../symbols/ca.md#sym-ca5e458d7b20bcf03d8dd64e3409e4840cb62f5b)
- [L499–518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L499-L518) `static void DetachProcess(void)` → [`DetachProcess`](../../symbols/3c.md#sym-3c51223a9182658e8ac1b88c5308626a131302cb)
- [L526–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L526-L560) `BOOL WINAPI DllMain(HINSTANCE hModule, DWORD fdwReason, PVOID pvReserved)` → [`DllMain`](../../symbols/31.md#sym-3128fffe0e29893382908239c7d2ba66b6253d0c)
- [L565–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L565-L568) `BUGTRAP_API DWORD APIENTRY BT_GetFlags(void)` → [`BT_GetFlags`](../../symbols/4a.md#sym-4a1d8f6852e5ade10e5834a2b81b76a04eb2d147)
- [L573–576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L573-L576) `BUGTRAP_API void APIENTRY BT_SetFlags(DWORD dwFlags)` → [`BT_SetFlags`](../../symbols/5f.md#sym-5fbc0f2dde2e3cff5e1853bf16a0bf210b69a210)
- [L582–585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L582-L585) `BUGTRAP_API LONG CALLBACK BT_SehFilter(PEXCEPTION_POINTERS pExceptionPointers)` → [`BT_SehFilter`](../../symbols/e8.md#sym-e857d5fa81d851d499b948026d11cc11d38e0620)
- [L591–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L591-L594) `BUGTRAP_API LONG CALLBACK BT_CppFilter(PEXCEPTION_POINTERS pExceptionPointers)` → [`BT_CppFilter`](../../symbols/06.md#sym-06e1efc8e47b0d28f6a0a3b37231369485bf6232)
- [L600–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L600-L608) `BUGTRAP_API LONG CALLBACK BT_NetFilter(PEXCEPTION_POINTERS pExceptionPointers)` → [`BT_NetFilter`](../../symbols/3a.md#sym-3a0782c1b44e69135c980a56966db4d9ec843654)
- [L613–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L613-L616) `BUGTRAP_API PCTSTR APIENTRY BT_GetAppName(void)` → [`BT_GetAppName`](../../symbols/d8.md#sym-d8ba7f60ce8914e6233b3d2a1fc21c138ea6f1a6)
- [L621–627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L621-L627) `BUGTRAP_API void APIENTRY BT_SetAppName(PCTSTR pszAppName)` → [`BT_SetAppName`](../../symbols/69.md#sym-69afbf4414c9e56e3367945334af6e0abf4fb9c4)
- [L632–635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L632-L635) `BUGTRAP_API PCTSTR APIENTRY BT_GetAppVersion(void)` → [`BT_GetAppVersion`](../../symbols/07.md#sym-07e8f2721b7ac02943a1d1220d0c0b99264c1e98)
- [L640–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L640-L646) `BUGTRAP_API void APIENTRY BT_SetAppVersion(PCTSTR pszAppVersion)` → [`BT_SetAppVersion`](../../symbols/84.md#sym-84cd542b7873906b6e647a231f001864a1a47ec5)
- [L651–654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L651-L654) `BUGTRAP_API PCTSTR APIENTRY BT_GetSupportURL(void)` → [`BT_GetSupportURL`](../../symbols/04.md#sym-0439a6d5ece357999cf212e542dea1a7d2cf42d1)
- [L659–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L659-L665) `BUGTRAP_API void APIENTRY BT_SetSupportURL(PCTSTR pszSupportURL)` → [`BT_SetSupportURL`](../../symbols/f9.md#sym-f9b0d95c9584b062df518c3bbffac614f5b32068)
- [L670–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L670-L673) `BUGTRAP_API PCTSTR APIENTRY BT_GetSupportEMail(void)` → [`BT_GetSupportEMail`](../../symbols/3f.md#sym-3f88e54147f979051b6941da11f95218d028dbb4)
- [L678–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L678-L684) `BUGTRAP_API void APIENTRY BT_SetSupportEMail(PCTSTR pszSupportEMail)` → [`BT_SetSupportEMail`](../../symbols/a8.md#sym-a8597456c4ff34c556159628b37d454ad9b01db6)
- [L689–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L689-L692) `BUGTRAP_API PCTSTR APIENTRY BT_GetNotificationEMail(void)` → [`BT_GetNotificationEMail`](../../symbols/f4.md#sym-f4a2a105013a4ba3aeef32e73999d47f8e2b2273)
- [L697–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L697-L703) `BUGTRAP_API void APIENTRY BT_SetNotificationEMail(PCTSTR pszNotificationEMail)` → [`BT_SetNotificationEMail`](../../symbols/a5.md#sym-a58724cffe4a284358b65f9aac041b4fc0cb4d28)
- [L708–711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L708-L711) `BUGTRAP_API PCTSTR APIENTRY BT_GetSupportHost(void)` → [`BT_GetSupportHost`](../../symbols/54.md#sym-54e9fd50a7453fa779330b9e62fd685b7f1bbd4e)
- [L716–719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L716-L719) `BUGTRAP_API SHORT APIENTRY BT_GetSupportPort(void)` → [`BT_GetSupportPort`](../../symbols/f3.md#sym-f3dfbfa09b22e5ea935bebd723243248c5684666)
- [L724–730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L724-L730) `BUGTRAP_API void APIENTRY BT_SetSupportHost(LPCTSTR pszSupportHost)` → [`BT_SetSupportHost`](../../symbols/e2.md#sym-e224f139ad882c0c431568930910fc4442dc94e0)
- [L735–738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L735-L738) `BUGTRAP_API void APIENTRY BT_SetSupportPort(SHORT nSupportPort)` → [`BT_SetSupportPort`](../../symbols/17.md#sym-171a531712fee95157d3c5dbb71d71e4d3953dfb)
- [L744–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L744-L748) `BUGTRAP_API void APIENTRY BT_SetSupportServer(PCTSTR pszSupportHost, SHORT nSupportPort)` → [`BT_SetSupportServer`](../../symbols/da.md#sym-daedbf6fe8891e17cc505d503a57c076a3562893)
- [L750–753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L750-L753) `BUGTRAP_API void APIENTRY BT_ClearLogFiles(void)` → [`BT_ClearLogFiles`](../../symbols/8f.md#sym-8fb7c74e78d0c94bae21d1295218eeeb61bdc127)
- [L758–761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L758-L761) `BUGTRAP_API DWORD APIENTRY BT_GetLogFilesCount(void)` → [`BT_GetLogFilesCount`](../../symbols/11.md#sym-116a378a7580458c7ec3c446a757d780413bcc12)
- [L767–782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L767-L782) `static size_t FindLogLink(PCTSTR pszLogFile)` → [`FindLogLink`](../../symbols/85.md#sym-85f31baa1ad2d6ca95dd9d682a0dc129beffbdf0)
- [L792–865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L792-L865) `BUGTRAP_API DWORD APIENTRY BT_GetLogFileEntry(INT_PTR nLogFileIndexOrName, BOOL bGetByIndex, BUGTRAP_LOGTYPE* peLogType, PDWORD pdwLogEntrySize, PVOID pLogEntry)` → [`BT_GetLogFileEntry`](../../symbols/2e.md#sym-2e825a282aebcd8d2ed40b51500f480728f0124c)
- [L870–881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L870-L881) `BUGTRAP_API void APIENTRY BT_AddLogFile(PCTSTR pszLogFile)` → [`BT_AddLogFile`](../../symbols/fc.md#sym-fc4e58054529a09ec83655aa39b3733af29e8057)
- [L887–898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L887-L898) `BUGTRAP_API void APIENTRY BT_AddRegFile(LPCTSTR pszRegFile, PCTSTR pszRegKey)` → [`BT_AddRegFile`](../../symbols/58.md#sym-580245bd18f1f61beda59790007b49da893ca677)
- [L903–911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L903-L911) `BUGTRAP_API void APIENTRY BT_DeleteLogFile(PCTSTR pszLogFile)` → [`BT_DeleteLogFile`](../../symbols/05.md#sym-056aeb1aa73592cf23141e6ff71de1ef23cb3ec5)
- [L916–919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L916-L919) `BUGTRAP_API BT_ErrHandler APIENTRY BT_GetPreErrHandler(void)` → [`BT_GetPreErrHandler`](../../symbols/a6.md#sym-a6937d19963e4ed21e3367704908d92f7b756263)
- [L925–929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L925-L929) `BUGTRAP_API void APIENTRY BT_SetPreErrHandler(BT_ErrHandler pfnPreErrHandler, INT_PTR nPreErrHandlerParam)` → [`BT_SetPreErrHandler`](../../symbols/00.md#sym-0051612f94f7d0e6676e3c4982f2f870d630b3ac)
- [L934–937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L934-L937) `BUGTRAP_API BT_ErrHandler APIENTRY BT_GetPostErrHandler(void)` → [`BT_GetPostErrHandler`](../../symbols/c7.md#sym-c732285cc80cdd5969448c664dbd66149fb26f0f)
- [L942–945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L942-L945) `BUGTRAP_API BT_CustomActivityHandler APIENTRY BT_GetCustomActivityHandler(void)` → [`BT_GetCustomActivityHandler`](../../symbols/51.md#sym-51a6c779c5a316a67f3fbd246b9fa6e264dc09f2)
- [L951–955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L951-L955) `BUGTRAP_API void APIENTRY BT_SetCustomActivityHandler(BT_CustomActivityHandler pfnCustomActivityHandler, INT_PTR nCustomActivityHandlerParam)` → [`BT_SetCustomActivityHandler`](../../symbols/49.md#sym-49d0af2803ed1fcc62f2a4829c62a4c67e4dffa9)
- [L961–965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L961-L965) `BUGTRAP_API void APIENTRY BT_SetPostErrHandler(BT_ErrHandler pfnPostErrHandler, INT_PTR nPostErrHandlerParam)` → [`BT_SetPostErrHandler`](../../symbols/c6.md#sym-c6128bca997115b05c87d0cc083f76090a0b6c12)
- [L971–979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L971-L979) `BUGTRAP_API PCTSTR APIENTRY BT_GetLogFileName(INT_PTR iHandle)` → [`BT_GetLogFileName`](../../symbols/c4.md#sym-c45a7e8d774e1764d86eb983921c0026e6f326c8)
- [L985–993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L985-L993) `BUGTRAP_API DWORD APIENTRY BT_GetLogSizeInEntries(INT_PTR iHandle)` → [`BT_GetLogSizeInEntries`](../../symbols/c4.md#sym-c42cd61b8bc2a08fcd04c72e1c0e5882b6a1acc8)
- [L1000–1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1000-L1008) `BUGTRAP_API BOOL APIENTRY BT_SetLogSizeInEntries(INT_PTR iHandle, DWORD dwLogSizeInEntries)` → [`BT_SetLogSizeInEntries`](../../symbols/7d.md#sym-7dec3489c179270efc666f546b4f6236e6a1388c)
- [L1014–1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1014-L1022) `BUGTRAP_API DWORD APIENTRY BT_GetLogSizeInBytes(INT_PTR iHandle)` → [`BT_GetLogSizeInBytes`](../../symbols/ca.md#sym-ca6b58c028e9c0e419e9f1fddb0e6ae1dfba5612)
- [L1029–1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1029-L1037) `BUGTRAP_API BOOL APIENTRY BT_SetLogSizeInBytes(INT_PTR iHandle, DWORD dwLogSizeInBytes)` → [`BT_SetLogSizeInBytes`](../../symbols/f7.md#sym-f738cb756bddb981a0bee0787291a4caf03a8f13)
- [L1043–1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1043-L1051) `BUGTRAP_API DWORD APIENTRY BT_GetLogFlags(INT_PTR iHandle)` → [`BT_GetLogFlags`](../../symbols/60.md#sym-603dc05dd9c1544bf053e1da26feb485f713eff7)
- [L1058–1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1058-L1066) `BUGTRAP_API BOOL APIENTRY BT_SetLogFlags(INT_PTR iHandle, DWORD dwLogFlags)` → [`BT_SetLogFlags`](../../symbols/01.md#sym-01fec6f1ff44c4f819e6677e22482061adf3859d)
- [L1072–1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1072-L1080) `BUGTRAP_API BUGTRAP_LOGLEVEL APIENTRY BT_GetLogLevel(INT_PTR iHandle)` → [`BT_GetLogLevel`](../../symbols/18.md#sym-182dc1a1262b85a8a59511cfee8733b3773d634d)
- [L1087–1095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1087-L1095) `BUGTRAP_API BOOL APIENTRY BT_SetLogLevel(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel)` → [`BT_SetLogLevel`](../../symbols/3e.md#sym-3ec93bf0950ca4e8a9db955d0aab90b0aa66fc21)
- [L1101–1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1101-L1109) `BUGTRAP_API DWORD APIENTRY BT_GetLogEchoMode(INT_PTR iHandle)` → [`BT_GetLogEchoMode`](../../symbols/60.md#sym-604b2c6b3d7c875bc3f493e15efac3c2b50d06be)
- [L1116–1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1116-L1124) `BUGTRAP_API BOOL APIENTRY BT_SetLogEchoMode(INT_PTR iHandle, DWORD dwLogEchoMode)` → [`BT_SetLogEchoMode`](../../symbols/47.md#sym-47f87cd3c920e5f2aa3385a041f71444c1e3d1eb)
- [L1126–1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1126-L1132) `BUGTRAP_API void CDECL BT_CallSehFilter(void)` → [`BT_CallSehFilter`](../../symbols/c6.md#sym-c6d3a21633d09c7ee2d87c802636992f8207cf15)
- [L1134–1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1134-L1140) `BUGTRAP_API void CDECL BT_CallCppFilter(void)` → [`BT_CallCppFilter`](../../symbols/85.md#sym-8581083c6b4570d9ee86171bae400aa9768ed70d)
- [L1142–1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1142-L1150) `BUGTRAP_API void CDECL BT_CallNetFilter(void)` → [`BT_CallNetFilter`](../../symbols/d7.md#sym-d75876cd46c85562adeb399ab070098672950563)
- [L1158–1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1158-L1161) `BUGTRAP_API BOOL APIENTRY BT_InsLogEntry(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, PCTSTR pszEntry)` → [`BT_InsLogEntry`](../../symbols/a0.md#sym-a01c691d98a7b0969e39915e468882dc07c155dc)
- [L1169–1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1169-L1172) `BUGTRAP_API BOOL APIENTRY BT_AppLogEntry(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, PCTSTR pszEntry)` → [`BT_AppLogEntry`](../../symbols/83.md#sym-835caf7acf12d1449467b9335d54d39c4fe6651a)
- [L1180–1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1180-L1187) `BUGTRAP_API BOOL CDECL BT_AppLogEntryF(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, PCTSTR pszFormat, ...)` → [`BT_AppLogEntryF`](../../symbols/b4.md#sym-b4b71518ed36c4e6d408f6b6799e1256d2206e65)
- [L1196–1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1196-L1199) `BUGTRAP_API BOOL APIENTRY BT_AppLogEntryV(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, PCTSTR pszFormat, va_list argList)` → [`BT_AppLogEntryV`](../../symbols/4d.md#sym-4d34e69a3e47c0e17f85d8bc097ca95ff4d8a453)
- [L1207–1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1207-L1214) `BUGTRAP_API BOOL CDECL BT_InsLogEntryF(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, PCTSTR pszFormat, ...)` → [`BT_InsLogEntryF`](../../symbols/12.md#sym-12aa8c5862e12b92ee59a7554f2a2ce84d64bc6e)
- [L1223–1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1223-L1226) `BUGTRAP_API BOOL APIENTRY BT_InsLogEntryV(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, PCTSTR pszFormat, va_list argList)` → [`BT_InsLogEntryV`](../../symbols/6a.md#sym-6a5fccd0424cbc22a1b53a1e2fa21d2872f67854)
- [L1232–1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1232-L1241) `BUGTRAP_API BOOL APIENTRY BT_ClearLog(INT_PTR iHandle)` → [`BT_ClearLog`](../../symbols/71.md#sym-71779b9c1bc79be9c46b41a405eea7449f596cec)
- [L1246–1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1246-L1249) `BUGTRAP_API DWORD APIENTRY BT_GetDumpType(void)` → [`BT_GetDumpType`](../../symbols/c4.md#sym-c4890596bde6ab9410cfeae543a1d25a7eced397)
- [L1254–1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1254-L1257) `BUGTRAP_API void APIENTRY BT_SetDumpType(DWORD dwDumpType)` → [`BT_SetDumpType`](../../symbols/d2.md#sym-d28a517852071f8d8d8fff5a4f3024b4c93eef10)
- [L1262–1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1262-L1265) `BUGTRAP_API BUGTRAP_ACTIVITY APIENTRY BT_GetActivityType(void)` → [`BT_GetActivityType`](../../symbols/b6.md#sym-b6ce807c59a9415061a536bb4251bfc6f2430bb8)
- [L1271–1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1271-L1274) `BUGTRAP_API BUGTRAP_EXITMODE APIENTRY BT_GetExitMode(void)` → [`BT_GetExitMode`](../../symbols/55.md#sym-552fd4af7416d1d3c64fa067f90a289e0f71de4a)
- [L1279–1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1279-L1282) `BUGTRAP_API BUGTRAP_REPORTFORMAT APIENTRY BT_GetReportFormat(void)` → [`BT_GetReportFormat`](../../symbols/09.md#sym-0900ee18b38950d8a7a155e1758f35cb79992af9)
- [L1287–1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1287-L1290) `BUGTRAP_API void APIENTRY BT_SetReportFormat(BUGTRAP_REPORTFORMAT eReportFormat)` → [`BT_SetReportFormat`](../../symbols/7b.md#sym-7b9a98aa7232758abe545f044ec462fc46352501)
- [L1295–1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1295-L1298) `BUGTRAP_API void APIENTRY BT_SetActivityType(BUGTRAP_ACTIVITY eActivityType)` → [`BT_SetActivityType`](../../symbols/57.md#sym-5728f44c350684574a24521060f5fcb3d5b71032)
- [L1304–1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1304-L1307) `BUGTRAP_API void APIENTRY BT_SetExitMode(BUGTRAP_EXITMODE eExitMode)` → [`BT_SetExitMode`](../../symbols/f0.md#sym-f0e9056dcd784aad4db29eaf36c5511df26870a5)
- [L1312–1317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1312-L1317) `BUGTRAP_API PCTSTR APIENTRY BT_GetReportFilePath(void)` → [`BT_GetReportFilePath`](../../symbols/06.md#sym-06542a45d302ca026a0521f9fdb720f2c6e342c5)
- [L1322–1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1322-L1328) `BUGTRAP_API void APIENTRY BT_SetReportFilePath(PCTSTR pszReportFilePath)` → [`BT_SetReportFilePath`](../../symbols/a1.md#sym-a15182a06682812bf2ce652bce5fb4cb3b08b0c3)
- [L1333–1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1333-L1336) `BUGTRAP_API PCTSTR APIENTRY BT_GetMailProfile(void)` → [`BT_GetMailProfile`](../../symbols/39.md#sym-3983f1cfe4914045666263eb16b12cdf83e9ed1d)
- [L1342–1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1342-L1352) `BUGTRAP_API void APIENTRY BT_SetMailProfile(PCTSTR pszMailProfile, PCTSTR pszMailPassword)` → [`BT_SetMailProfile`](../../symbols/d7.md#sym-d73a4337a7d1543c7e8ffd20c0480d0111e346f5)
- [L1359–1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1359-L1399) `BUGTRAP_API INT_PTR APIENTRY BT_OpenLogFile(PCTSTR pszLogFileName, BUGTRAP_LOGFORMAT eLogFormat)` → [`BT_OpenLogFile`](../../symbols/1e.md#sym-1e008c6599219cc2483d731820332c570feece40)
- [L1405–1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1405-L1414) `BUGTRAP_API BOOL APIENTRY BT_CloseLogFile(INT_PTR iHandle)` → [`BT_CloseLogFile`](../../symbols/36.md#sym-3673feb91878a3ad03b86b2798ce1fd03e73f35e)
- [L1420–1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1420-L1428) `BUGTRAP_API BOOL APIENTRY BT_FlushLogFile(INT_PTR iHandle)` → [`BT_FlushLogFile`](../../symbols/bc.md#sym-bc0b4c34372355c5604859ee34dc92bbcb971bba)
- [L1433–1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1433-L1436) `BUGTRAP_API PCTSTR APIENTRY BT_GetUserMessage(void)` → [`BT_GetUserMessage`](../../symbols/d7.md#sym-d7157d8a23fd37f06d1cd44bcaff48d1c59298d1)
- [L1441–1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1441-L1444) `BUGTRAP_API void APIENTRY BT_SetUserMessage(PCTSTR pszUserMessage)` → [`BT_SetUserMessage`](../../symbols/d2.md#sym-d2c92c168299dc1d2bf462732757389d9389bedc)
- [L1449–1472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1449-L1472) `BUGTRAP_API void APIENTRY BT_SetUserMessageFromCode(DWORD dwErrorCode)` → [`BT_SetUserMessageFromCode`](../../symbols/fd.md#sym-fd05c990aa98e1b415408db044bba9517f5cea29)
- [L1478–1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1478-L1540) `BUGTRAP_API BOOL APIENTRY BT_ReadVersionInfo(HMODULE hModule)` → [`BT_ReadVersionInfo`](../../symbols/3e.md#sym-3ec89452284b33902afaa84f963e65a120108d84)
- [L1546–1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1546-L1556) `static inline PFSetUnhandledExceptionFilter GetOriginalSUEF(void)` → [`GetOriginalSUEF`](../../symbols/ed.md#sym-eda214e7fa79276992ca411c25f58fa5244ea3d3)
- [L1562–1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1562-L1571) `static inline void OverrideSUEF(HMODULE hModule)` → [`OverrideSUEF`](../../symbols/27.md#sym-27eed74976ba26e5e09ee21e4d97363f1e49f794)
- [L1577–1585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1577-L1585) `static inline void RestoreSUEF(HMODULE hModule)` → [`RestoreSUEF`](../../symbols/97.md#sym-9738bae7681eda3f1a26adcdd70530dead5d6af5)
- [L1592–1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1592-L1595) `static void inline InterceptSUEF(HMODULE hModule, BOOL bOverride)` → [`InterceptSUEF`](../../symbols/6a.md#sym-6a6fda682b9312554f7a50508105d7056ad9e7b2)
- [L1600–1611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1600-L1611) `BUGTRAP_API LPTOP_LEVEL_EXCEPTION_FILTER APIENTRY BT_InstallSehFilter(void)` → [`BT_InstallSehFilter`](../../symbols/3e.md#sym-3e8686ec6cffaf782df0470870dac45bdf24dabb)
- [L1613–1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1613-L1622) `BUGTRAP_API void APIENTRY BT_UninstallSehFilter(void)` → [`BT_UninstallSehFilter`](../../symbols/78.md#sym-78d00f5fb9fbcd38cd3cc9f5df51ce1812a9ec62)
- [L1628–1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1628-L1631) `BUGTRAP_API void BT_InterceptSUEF(HMODULE hModule, BOOL bOverride)` → [`BT_InterceptSUEF`](../../symbols/0b.md#sym-0b00c9da332bc19e4b52e9c4d33e1212ddba65fe)
- [L1637–1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1637-L1648) `static CStrHolder* GetDialogMessage(BUGTRAP_DIALOGMESSAGE eDialogMessage)` → [`GetDialogMessage`](../../symbols/8b.md#sym-8b197e27d84ed3888851db4dc217697512bc33be)
- [L1654–1661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1654-L1661) `BUGTRAP_API LPCTSTR APIENTRY BT_GetDialogMessage(BUGTRAP_DIALOGMESSAGE eDialogMessage)` → [`BT_GetDialogMessage`](../../symbols/80.md#sym-8070373060fd273de674efe7604e9086a6db166b)
- [L1667–1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1667-L1677) `BUGTRAP_API void APIENTRY BT_SetDialogMessage(BUGTRAP_DIALOGMESSAGE eDialogMessage, LPCTSTR pszMessage)` → [`BT_SetDialogMessage`](../../symbols/43.md#sym-43ca3b88f642c3eecdf9204ade2d483e176f55ce)
- [L1686–1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1686-L1730) `static BOOL GetRootKey(PCTSTR pszRegKey, HKEY& hRootKey, PCTSTR& pszRootName, PCTSTR& pszRegPath)` → [`GetRootKey`](../../symbols/30.md#sym-3042a2dd26cfd7f68378f73d024fbf0d63f1d5ca)
- [L1773–1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1773-L1781) `static void FlushRegData(REGEXPORT_DATA& rRegData)` → [`FlushRegData`](../../symbols/86.md#sym-86823aa6faa639f585d22bbb8a7f64a6b67a4d98)
- [L1792–1803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1792-L1803) `static DWORD WriteRegData(REGEXPORT_DATA& rRegData, const BYTE* pbData, DWORD dwDataSize)` → [`WriteRegData`](../../symbols/23.md#sym-2328d7f2e6f3bc92cc332169060e1efd0bba5a71)
- [L1813–1824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1813-L1824) `static DWORD WriteRegData(REGEXPORT_DATA& rRegData, PCTSTR pszText)` → [`WriteRegData`](../../symbols/23.md#sym-2328d7f2e6f3bc92cc332169060e1efd0bba5a71)
- [L1835–1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1835-L1870) `static DWORD WriteRegData(REGEXPORT_DATA& rRegData, DWORD dwValueType, PBYTE pbValueData, DWORD dwValueSize, DWORD dwPosition)` → [`WriteRegData`](../../symbols/23.md#sym-2328d7f2e6f3bc92cc332169060e1efd0bba5a71)
- [L1879–1882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1879-L1882) `static inline DWORD WriteRegData(REGEXPORT_DATA& rRegData, DWORD dwValueType, DWORD dwPosition)` → [`WriteRegData`](../../symbols/23.md#sym-2328d7f2e6f3bc92cc332169060e1efd0bba5a71)
- [L1891–1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1891-L1911) `static BOOL ConvertRegBuffer(REGEXPORT_DATA& rRegData)` → [`ConvertRegBuffer`](../../symbols/c8.md#sym-c8973e7a743584f04eb62c82b16e4e3a9f025cdf)
- [L1920–1984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1920-L1984) `static void ExportRegValues(REGEXPORT_DATA& rRegData, HKEY hKey)` → [`ExportRegValues`](../../symbols/35.md#sym-3521edf754b9e31fcd605ff9c88d5dbf67d5135f)
- [L1995–2021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1995-L2021) `static void ExportRegKeys(REGEXPORT_DATA& rRegData, HKEY hKey, DWORD dwRegPathLength)` → [`ExportRegKeys`](../../symbols/12.md#sym-123bf6e12df7f5252853c59b2c79f8610788e16c)
- [L2029–2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2029-L2039) `static void ExportRegKey(REGEXPORT_DATA& rRegData, HKEY hKey, DWORD dwRegPathLength)` → [`ExportRegKey`](../../symbols/c1.md#sym-c1f37d54247a707cac3ff73898df736a0687eb7d)
- [L2047–2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2047-L2066) `static void WriteRegError(REGEXPORT_DATA& rRegData, PCTSTR pszRegKey, LONG lResult)` → [`WriteRegError`](../../symbols/1a.md#sym-1a2b57b543f8d3a58fb4dff9f6b4c2eb5e229ce6)
- [L2073–2129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2073-L2129) `BUGTRAP_API int APIENTRY BT_ExportRegistryKey(LPCTSTR pszRegFile, LPCTSTR pszRegKey)` → [`BT_ExportRegistryKey`](../../symbols/13.md#sym-1391a0e7b1b3c2a96d45b36b7bbb137dd1adceb2)
- [L2135–2148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2135-L2148) `static BOOL InitSnapshot(void)` → [`InitSnapshot`](../../symbols/7a.md#sym-7ab87c0aa4291edab7688b7889bc251df2e34901)
- [L2155–2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2155-L2167) `static BOOL InitSnapshot(PEXCEPTION_POINTERS pExceptionPointers)` → [`InitSnapshot`](../../symbols/7a.md#sym-7ab87c0aa4291edab7688b7889bc251df2e34901)
- [L2173–2183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2173-L2183) `BUGTRAP_API BOOL APIENTRY BT_SaveSnapshot(PCTSTR pszFileName)` → [`BT_SaveSnapshot`](../../symbols/e3.md#sym-e30c1c884fd4a18cedad85ebb13271b681151b62)
- [L2190–2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2190-L2201) `BUGTRAP_API BOOL APIENTRY BT_SaveSnapshotEx(PEXCEPTION_POINTERS pExceptionPointers, PCTSTR pszFileName)` → [`BT_SaveSnapshotEx`](../../symbols/74.md#sym-74e9c6583d389d4934c12ea805233c1121e12114)
- [L2206–2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2206-L2216) `BUGTRAP_API BOOL APIENTRY BT_MailSnapshot(void)` → [`BT_MailSnapshot`](../../symbols/83.md#sym-83ace152cbb3ae5b97ed16c3991de31d3361a498)
- [L2222–2233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2222-L2233) `BUGTRAP_API BOOL APIENTRY BT_MailSnapshotEx(PEXCEPTION_POINTERS pExceptionPointers)` → [`BT_MailSnapshotEx`](../../symbols/1f.md#sym-1f8a5d3e200386c01479608a1420a7aa17d97818)
- [L2238–2248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2238-L2248) `BUGTRAP_API BOOL APIENTRY BT_SendSnapshot(void)` → [`BT_SendSnapshot`](../../symbols/12.md#sym-12abd3e4f854d005929e06c4b514355ccd96da13)
- [L2254–2265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2254-L2265) `BUGTRAP_API BOOL APIENTRY BT_SendSnapshotEx(PEXCEPTION_POINTERS pExceptionPointers)` → [`BT_SendSnapshotEx`](../../symbols/a6.md#sym-a657c6dc204e4512383fc02862ab33a76d6b9ab5)
- [L2270–2273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2270-L2273) `BUGTRAP_API HMODULE APIENTRY BT_GetModule()` → [`BT_GetModule`](../../symbols/d5.md#sym-d5c8d3e1fe638b81b38e1edaa946c25a4aa68de3)
- [L2278–2281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2278-L2281) `BUGTRAP_API void APIENTRY BT_SetModule(HMODULE hModule)` → [`BT_SetModule`](../../symbols/f6.md#sym-f6f932a5397550647bcfd5aff540e6b7a9d2d20d)


### RequestMorePrivileges — [L62–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L62-L89)

`static BOOL RequestMorePrivileges(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L64) **init_declarator** `bResult = FALSE`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L65) **call_expression** `GetCurrentProcess()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L65) **init_declarator** `hCurrentProcess = GetCurrentProcess()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L67) **binary_expression** `TOKEN_ADJUST_PRIVILEGES \| TOKEN_QUERY`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L67) **call_expression** `OpenProcessToken(hCurrentProcess, TOKEN_ADJUST_PRIVILEGES \| TOKEN_QUERY, &hToken)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L67) **if_statement** `if (OpenProcessToken(hCurrentProcess, TOKEN_ADJUST_PRIVILEGES \| TOKEN_QUERY, &hToken))`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L69) **init_declarator** `dwLength = 0`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L70) **call_expression** `GetTokenInformation(hToken, TokenPrivileges, NULL, 0, &dwLength)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L70) **if_statement** `if (! GetTokenInformation(hToken, TokenPrivileges, NULL, 0, &dwLength) && GetLastError() == ERROR_INSUFFICIENT_BUFFER)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L70) **unary_expression** `! GetTokenInformation(hToken, TokenPrivileges, NULL, 0, &dwLength)`
- [L70–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L70-L71) **binary_expression** `! GetTokenInformation(hToken, TokenPrivileges, NULL, 0, &dwLength) && GetLastError() == ERROR_INSUFFICIENT_BUFFER`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L71) **binary_expression** `GetLastError() == ERROR_INSUFFICIENT_BUFFER`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L71) **call_expression** `GetLastError()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L73) **init_declarator** `* pBuffer = new BYTE[dwLength]`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L73) **new_expression** `new BYTE[dwLength]`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L74) **if_statement** `if (pBuffer)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L76) **call_expression** `GetTokenInformation(hToken, TokenPrivileges, pBuffer, dwLength, &dwLength)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L76) **if_statement** `if (GetTokenInformation(hToken, TokenPrivileges, pBuffer, dwLength, &dwLength))`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L78) **cast_expression** `(TOKEN_PRIVILEGES*)pBuffer`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L78) **init_declarator** `* pPrivs = (TOKEN_PRIVILEGES*)pBuffer`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L79) **binary_expression** `dwPos < pPrivs->PrivilegeCount`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L79) **for_statement** `for (DWORD dwPos = 0; dwPos < pPrivs->PrivilegeCount; ++dwPos)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L79) **init_declarator** `dwPos = 0`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L79) **update_expression** `++dwPos`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L80) **assignment_expression** `pPrivs->Privileges[dwPos].Attributes \|= SE_PRIVILEGE_ENABLED`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L81) **assignment_expression** `bResult = AdjustTokenPrivileges(hToken, FALSE, pPrivs, 0, NULL, NULL)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L81) **call_expression** `AdjustTokenPrivileges(hToken, FALSE, pPrivs, 0, NULL, NULL)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L83) **delete_expression** `delete[] pBuffer`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L86) **call_expression** `CloseHandle(hToken)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L88) **return_statement** `return bResult;`


### StopLogging — [L94–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L94-L105)

`static void StopLogging(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L96) **call_expression** `EnterCriticalSection(&g_csMutualLogAccess)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L97) **assignment_expression** `g_bLoggingEnabled = FALSE`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L98) **binary_expression** `g_dwNumLogRequests > 0`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L98) **while_statement** `while (g_dwNumLogRequests > 0)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L100) **call_expression** `LeaveCriticalSection(&g_csMutualLogAccess)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L101) **call_expression** `WaitForSingleObject(g_hLogRequestComplete, INFINITE)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L102) **call_expression** `EnterCriticalSection(&g_csMutualLogAccess)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L104) **call_expression** `LeaveCriticalSection(&g_csMutualLogAccess)`


### SaveLogLinkEntries — [L111–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L111-L120)

`static void SaveLogLinkEntries(bool bCrash)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L113) **call_expression** `g_arrLogLinks.GetCount()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L113) **init_declarator** `iNumLogLinks = g_arrLogLinks.GetCount()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L114) **binary_expression** `iLogLinkPos < iNumLogLinks`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L114) **for_statement** `for (size_t iLogLinkPos = 0; iLogLinkPos < iNumLogLinks; ++iLogLinkPos)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L114) **init_declarator** `iLogLinkPos = 0`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L114) **update_expression** `++iLogLinkPos`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L116) **init_declarator** `* pLogLink = g_arrLogLinks[iLogLinkPos]`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L117) **binary_expression** `pLogLink != NULL`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L117) **call_expression** `_ASSERTE(pLogLink != NULL)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L118) **call_expression** `pLogLink->SaveEntries(bCrash)`


### SaveLogFiles — [L126–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L126-L137)

`static void SaveLogFiles(bool bCrash)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L128) **binary_expression** `! g_bLoggingEnabled && ! g_dwNumLogRequests`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L128) **call_expression** `_ASSERTE(! g_bLoggingEnabled && ! g_dwNumLogRequests)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L128) **unary_expression** `! g_bLoggingEnabled`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L128) **unary_expression** `! g_dwNumLogRequests`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L129) **call_expression** `g_arrLogFiles.GetCount()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L129) **init_declarator** `iNumLogFiles = g_arrLogFiles.GetCount()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L130) **binary_expression** `iLogFilePos < iNumLogFiles`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L130) **for_statement** `for (size_t iLogFilePos = 0; iLogFilePos < iNumLogFiles; ++iLogFilePos)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L130) **init_declarator** `iLogFilePos = 0`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L130) **update_expression** `++iLogFilePos`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L132) **init_declarator** `* pLogFile = g_arrLogFiles[iLogFilePos]`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L133) **binary_expression** `pLogFile != NULL`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L133) **call_expression** `_ASSERTE(pLogFile != NULL)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L134) **call_expression** `pLogFile->SaveEntries(bCrash)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L135) **call_expression** `pLogFile->Close()`


### FlushLogFiles — [L143–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L143-L148)

`static void FlushLogFiles(bool bCrash)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L145) **call_expression** `StopLogging()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L146) **call_expression** `SaveLogLinkEntries(bCrash)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L147) **call_expression** `SaveLogFiles(bCrash)`


### EnterLogFunction — [L154–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L154-L162)

`static BOOL EnterLogFunction(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L156) **call_expression** `EnterCriticalSection(&g_csMutualLogAccess)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L157) **init_declarator** `bLoggingEnabled = g_bLoggingEnabled`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L158) **if_statement** `if (bLoggingEnabled)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L159) **update_expression** `++g_dwNumLogRequests`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L160) **call_expression** `LeaveCriticalSection(&g_csMutualLogAccess)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L161) **return_statement** `return bLoggingEnabled;`


### LeaveLogFunction — [L167–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L167-L174)

`static void LeaveLogFunction(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L169) **call_expression** `EnterCriticalSection(&g_csMutualLogAccess)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L170) **binary_expression** `g_dwNumLogRequests > 0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L170) **call_expression** `_ASSERTE(g_dwNumLogRequests > 0)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L171) **update_expression** `--g_dwNumLogRequests`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L172) **call_expression** `SetEvent(g_hLogRequestComplete)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L173) **call_expression** `LeaveCriticalSection(&g_csMutualLogAccess)`


### EnterLogFunction — [L181–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L181-L187)

`static inline CLogFile* EnterLogFunction(CLogFile* pLogFile)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L183) **binary_expression** `! pLogFile \|\| ! EnterLogFunction()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L183) **call_expression** `EnterLogFunction()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L183) **if_statement** `if (! pLogFile \|\| ! EnterLogFunction())`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L183) **unary_expression** `! EnterLogFunction()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L183) **unary_expression** `! pLogFile`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L184) **return_statement** `return NULL;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L185) **call_expression** `pLogFile->CaptureObject()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L186) **return_statement** `return pLogFile;`


### GetLogFileObject — [L193–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L193-L199)

`static inline CLogFile* GetLogFileObject(INT_PTR iHandle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L195) **binary_expression** `iHandle <= (INT_PTR)g_arrLogFiles.GetCount()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L195) **binary_expression** `iHandle >= 1`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L195) **binary_expression** `iHandle >= 1 && iHandle <= (INT_PTR)g_arrLogFiles.GetCount()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L195) **call_expression** `g_arrLogFiles.GetCount()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L195) **cast_expression** `(INT_PTR)g_arrLogFiles.GetCount()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L195) **if_statement** `if (iHandle >= 1 && iHandle <= (INT_PTR)g_arrLogFiles.GetCount())`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L196) **binary_expression** `iHandle - 1`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L196) **cast_expression** `(size_t)(iHandle - 1)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L196) **return_statement** `return g_arrLogFiles[(size_t)(iHandle - 1)];`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L198) **return_statement** `return NULL;`


### EnterLogFunction — [L206–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L206-L210)

`static inline CLogFile* EnterLogFunction(INT_PTR iHandle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L208) **call_expression** `GetLogFileObject(iHandle)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L208) **init_declarator** `* pLogFile = GetLogFileObject(iHandle)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L209) **call_expression** `EnterLogFunction(pLogFile)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L209) **return_statement** `return EnterLogFunction(pLogFile);`


### LeaveLogFunction — [L216–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L216-L221)

`static inline void LeaveLogFunction(CLogFile* pLogFile)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L218) **binary_expression** `pLogFile != NULL`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L218) **call_expression** `_ASSERTE(pLogFile != NULL)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L219) **call_expression** `pLogFile->ReleaseObject()`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L220) **call_expression** `LeaveLogFunction()`


### FreeGlobalData — [L226–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L226-L237)

`static void FreeGlobalData(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L229) **call_expression** `g_arrLogLinks.DeleteAll(true)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L230) **call_expression** `g_arrLogFiles.DeleteAll(true)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L232) **call_expression** `g_strUserMessage.Free()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L233) **call_expression** `g_strFirstIntroMesage.Free()`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L234) **call_expression** `g_strSecondIntroMesage.Free()`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L236) **call_expression** `g_ModuleImportTable.Clear()`


### InitSymEngine — [L243–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L243-L262)

`static void InitSymEngine(CSymEngine::CEngineParams& rParams)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L246) **call_expression** `RequestMorePrivileges()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L249) **call_expression** `NetThunks::FlushTraceListeners()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L252) **call_expression** `FlushLogFiles(true)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L253) **binary_expression** `! g_bLoggingEnabled && ! g_dwNumLogRequests`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L253) **call_expression** `_ASSERTE(! g_bLoggingEnabled && ! g_dwNumLogRequests)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L253) **unary_expression** `! g_bLoggingEnabled`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L253) **unary_expression** `! g_dwNumLogRequests`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L256) **binary_expression** `g_pEnumProc == NULL`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L256) **if_statement** `if (g_pEnumProc == NULL)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L257) **assignment_expression** `g_pEnumProc = new CEnumProcess()`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L257) **new_expression** `new CEnumProcess()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L258) **binary_expression** `g_pSymEngine == NULL`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L258) **if_statement** `if (g_pSymEngine == NULL)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L259) **assignment_expression** `g_pSymEngine = new CSymEngine(rParams)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L259) **new_expression** `new CSymEngine(rParams)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L261) **call_expression** `g_pSymEngine->SetEngineParameters(rParams)`


### FreeSymEngine — [L267–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L267-L279)

`static void FreeSymEngine(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L270) **delete_expression** `delete g_pEnumProc`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L271) **assignment_expression** `g_pEnumProc = NULL`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L272) **delete_expression** `delete g_pSymEngine`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L273) **assignment_expression** `g_pSymEngine = NULL`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L274) **delete_expression** `delete g_pResManager`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L275) **assignment_expression** `g_pResManager = NULL`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L277) **delete_expression** `delete g_pMapiSession`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L278) **assignment_expression** `g_pMapiSession = NULL`


### ReadVersionInfo — [L284–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L284-L294)

`static inline void ReadVersionInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L286) **binary_expression** `*g_szAppName == _T("<string>")`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L286) **call_expression** `_T("<string>")`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L286) **if_statement** `if (*g_szAppName == _T("<string>"))`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L289) **call_expression** `NetThunks::ReadVersionInfo()`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L291) **call_expression** `BT_ReadVersionInfo(NULL)`


### HandleException — [L300–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L300-L347)

`static BOOL HandleException(CSymEngine::CEngineParams& rParams)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L303) **call_expression** `EnterCriticalSection(&g_csHandlerSync)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L305) **assignment_expression** `g_pExceptionPointers = rParams.m_pExceptionPointers`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L309) **call_expression** `InitSymEngine(rParams)`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L311) **call_expression** `g_pSymEngine->CheckStackTrace(g_hModule)`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L311) **if_statement** `if (!g_pSymEngine->CheckStackTrace(g_hModule))`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L311) **unary_expression** `!g_pSymEngine->CheckStackTrace(g_hModule)`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L313) **assignment_expression** `g_pExceptionPointers = NULL`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L315) **call_expression** `LeaveCriticalSection(&g_csHandlerSync)`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L316) **return_statement** `return FALSE;`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L319) **binary_expression** `g_pfnPreErrHandler != NULL`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L319) **if_statement** `if (g_pfnPreErrHandler != NULL)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L320) **call_expression** `(*g_pfnPreErrHandler)(g_nPreErrHandlerParam)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L322) **call_expression** `NetThunks::FireBeforeUnhandledExceptionEvent()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L325) **call_expression** `ReadVersionInfo()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L327) **call_expression** `StartHandlerThread()`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L330) **call_expression** `NetThunks::FireAfterUnhandledExceptionEvent()`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L332) **binary_expression** `g_pfnPostErrHandler != NULL`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L332) **if_statement** `if (g_pfnPostErrHandler != NULL)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L333) **call_expression** `(*g_pfnPostErrHandler)(g_nPostErrHandlerParam)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L335) **call_expression** `FreeSymEngine()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L337) **call_expression** `FreeGlobalData()`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L340) **call_expression** `GetExceptionInformation()`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L340) **call_expression** `InternalFilter(GetExceptionInformation())`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L343) **assignment_expression** `g_pExceptionPointers = NULL`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L345) **call_expression** `LeaveCriticalSection(&g_csHandlerSync)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L346) **return_statement** `return TRUE;`


### RestartApplication — [L354–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L354-L372)

`static inline BOOL RestartApplication(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L356) **call_expression** `GetCommandLine()`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L356) **init_declarator** `pszCommandLine = GetCommandLine()`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L357) **binary_expression** `pszCommandLine != NULL`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L357) **call_expression** `_ASSERTE(pszCommandLine != NULL)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L359) **call_expression** `ZeroMemory(&StartupInfo, sizeof(StartupInfo))`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L359) **sizeof_expression** `sizeof(StartupInfo)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L360) **assignment_expression** `StartupInfo.cb = sizeof(StartupInfo)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L360) **sizeof_expression** `sizeof(StartupInfo)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L362) **call_expression** `ZeroMemory(&ProcessInfo, sizeof(ProcessInfo))`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L362) **sizeof_expression** `sizeof(ProcessInfo)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L363) **if_statement** `if (! CreateProcess(NULL, pszCommandLine, NULL, NULL, FALSE, 0, NULL, NULL, &StartupInfo, &ProcessInfo))`
- [L363–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L363-L365) **call_expression** `CreateProcess(NULL, pszCommandLine, NULL, NULL, FALSE, 0, NULL, NULL, &StartupInfo, &ProcessInfo)`
- [L363–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L363-L365) **unary_expression** `! CreateProcess(NULL, pszCommandLine, NULL, NULL, FALSE, 0, NULL, NULL, &StartupInfo, &ProcessInfo)`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L367) **return_statement** `return FALSE;`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L369) **call_expression** `CloseHandle(ProcessInfo.hThread)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L370) **call_expression** `CloseHandle(ProcessInfo.hProcess)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L371) **return_statement** `return TRUE;`


### GenericFilter — [L380–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L380-L414)

`static LONG GenericFilter(PEXCEPTION_POINTERS pExceptionPointers, CSymEngine::EXCEPTION_TYPE eExceptionType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L383) **binary_expression** `pExceptionPointers->ExceptionRecord->ExceptionCode == EXCEPTION_STACK_OVERFLOW`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L383) **if_statement** `if (pExceptionPointers->ExceptionRecord->ExceptionCode == EXCEPTION_STACK_OVERFLOW)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L384) **return_statement** `return EXCEPTION_CONTINUE_SEARCH;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L389) **call_expression** `HandleException(params)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L389) **if_statement** `if (!HandleException(params))`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L389) **unary_expression** `!HandleException(params)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L390) **return_statement** `return EXCEPTION_CONTINUE_SEARCH;`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L393) **binary_expression** `defined _CRTDBG_MAP_ALLOC && defined _DEBUG`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L397) **call_expression** `_CrtMemDumpAllObjectsSince(&g_MemState)`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L399) **binary_expression** `g_dwFlags & BTF_RESTARTAPP`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L399) **if_statement** `if (g_dwFlags & BTF_RESTARTAPP)`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L400) **call_expression** `RestartApplication()`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L402) **switch_statement** `switch (g_eExitMode)`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L404) **case_statement** `case BTEM_EXECUTEHANDLER`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L405) **return_statement** `return EXCEPTION_EXECUTE_HANDLER;`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L406) **case_statement** `default`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L408) **assignment_expression** `hCurrentProcess = GetCurrentProcess()`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L408) **call_expression** `GetCurrentProcess()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L409) **call_expression** `TerminateProcess(hCurrentProcess, ~0u)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L409) **unary_expression** `~0u`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L411) **case_statement** `case BTEM_CONTINUESEARCH`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L412) **return_statement** `return EXCEPTION_CONTINUE_SEARCH;`


### WriteLogEntry — [L424–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L424-L434)

`static BOOL WriteLogEntry(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, CLogFile::ENTRY_MODE eEntryMode, PCTSTR pszEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L426) **binary_expression** `pszEntry == NULL`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L426) **if_statement** `if (pszEntry == NULL)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L427) **return_statement** `return FALSE;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L428) **call_expression** `EnterLogFunction(iHandle)`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L428) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L429) **if_statement** `if (! pLogFile)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L429) **unary_expression** `! pLogFile`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L430) **return_statement** `return FALSE;`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L431) **call_expression** `pLogFile->WriteLogEntry(eLogLevel, eEntryMode, g_csConsoleAccess, pszEntry)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L431) **init_declarator** `bResult = pLogFile->WriteLogEntry(eLogLevel, eEntryMode, g_csConsoleAccess, pszEntry)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L432) **call_expression** `LeaveLogFunction(pLogFile)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L433) **return_statement** `return bResult;`


### WriteLogEntry — [L445–455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L445-L455)

`static BOOL WriteLogEntry(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, CLogFile::ENTRY_MODE eEntryMode, PCTSTR pszFormat, va_list argList)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L447) **binary_expression** `pszFormat == NULL`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L447) **if_statement** `if (pszFormat == NULL)`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L448) **return_statement** `return FALSE;`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L449) **call_expression** `EnterLogFunction(iHandle)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L449) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L450) **if_statement** `if (! pLogFile)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L450) **unary_expression** `! pLogFile`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L451) **return_statement** `return FALSE;`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L452) **call_expression** `pLogFile->WriteLogEntryV(eLogLevel, eEntryMode, g_csConsoleAccess, pszFormat, argList)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L452) **init_declarator** `bResult = pLogFile->WriteLogEntryV(eLogLevel, eEntryMode, g_csConsoleAccess, pszFormat, argList)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L453) **call_expression** `LeaveLogFunction(pLogFile)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L454) **return_statement** `return bResult;`


### SetDefaultReportPath — [L460–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L460-L472)

`static void SetDefaultReportPath(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L463) **call_expression** `SHGetSpecialFolderPath(NULL, szAppDataPath, CSIDL_APPDATA, TRUE)`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L463) **if_statement** `if (SHGetSpecialFolderPath(NULL, szAppDataPath, CSIDL_APPDATA, TRUE))`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L466) **call_expression** `GetCanonicalAppName(szAppName, countof(szAppName), TRUE)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L466) **call_expression** `countof(szAppName)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L466) **if_statement** `if (GetCanonicalAppName(szAppName, countof(szAppName), TRUE))`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L468) **call_expression** `PathCombine(g_szReportFilePath, szAppDataPath, szAppName)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L469) **call_expression** `PathAppend(g_szReportFilePath, _T("<string>"))`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L469) **call_expression** `_T("<string>")`


### AttachProcess — [L477–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L477-L494)

`static void AttachProcess(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L481) **call_expression** `InitializeCriticalSection(&g_csHandlerSync)`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L482) **call_expression** `InitializeCriticalSection(&g_csMutualLogAccess)`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L483) **call_expression** `InitializeCriticalSection(&g_csConsoleAccess)`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L485) **assignment_expression** `g_hLogRequestComplete = CreateEvent(NULL, FALSE, FALSE, NULL)`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L485) **call_expression** `CreateEvent(NULL, FALSE, FALSE, NULL)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L487) **assignment_expression** `InitCtrls.dwSize = sizeof(InitCtrls)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L487) **sizeof_expression** `sizeof(InitCtrls)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L488) **assignment_expression** `InitCtrls.dwICC = ICC_LISTVIEW_CLASSES \| ICC_BAR_CLASSES`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L488) **binary_expression** `ICC_LISTVIEW_CLASSES \| ICC_BAR_CLASSES`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L489) **call_expression** `InitCommonControlsEx(&InitCtrls)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L491) **call_expression** `BT_InstallSehFilter()`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L493) **assignment_expression** `g_bLoggingEnabled = TRUE`


### DetachProcess — [L499–518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L499-L518)

`static void DetachProcess(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L502) **call_expression** `FlushLogFiles(false)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L503) **binary_expression** `! g_bLoggingEnabled && ! g_dwNumLogRequests`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L503) **call_expression** `_ASSERTE(! g_bLoggingEnabled && ! g_dwNumLogRequests)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L503) **unary_expression** `! g_bLoggingEnabled`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L503) **unary_expression** `! g_dwNumLogRequests`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L505) **call_expression** `BT_UninstallSehFilter()`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L507) **call_expression** `CloseHandle(g_hLogRequestComplete)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L508) **assignment_expression** `g_hLogRequestComplete = NULL`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L512) **call_expression** `FreeGlobalData()`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L515) **call_expression** `DeleteCriticalSection(&g_csConsoleAccess)`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L516) **call_expression** `DeleteCriticalSection(&g_csMutualLogAccess)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L517) **call_expression** `DeleteCriticalSection(&g_csHandlerSync)`


### DllMain — [L526–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L526-L560)

`BOOL WINAPI DllMain(HINSTANCE hModule, DWORD fdwReason, PVOID pvReserved)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L529) **assignment_expression** `g_bInDllMain = TRUE`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L530) **switch_statement** `switch (fdwReason)`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L532) **case_statement** `case DLL_PROCESS_ATTACH`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L533) **call_expression** `DisableThreadLibraryCalls(hModule)`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L534) **binary_expression** `defined _CRTDBG_MAP_ALLOC && defined _DEBUG`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L538) **call_expression** `CXmlReader::InitStdEntities()`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L541) **binary_expression** `_CRTDBG_ALLOC_MEM_DF \| _CRTDBG_CHECK_ALWAYS_DF`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L541) **binary_expression** `_CRTDBG_ALLOC_MEM_DF \| _CRTDBG_CHECK_ALWAYS_DF \| _CRTDBG_LEAK_CHECK_DF`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L541) **call_expression** `_CrtSetDbgFlag(_CRTDBG_ALLOC_MEM_DF \| _CRTDBG_CHECK_ALWAYS_DF \| _CRTDBG_LEAK_CHECK_DF)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L542) **call_expression** `_CrtMemCheckpoint(&g_MemState)`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L544) **assignment_expression** `g_hInstance = hModule`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L545) **call_expression** `AttachProcess()`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L546) **break_statement** `break;`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L547) **case_statement** `case DLL_PROCESS_DETACH`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L548) **call_expression** `DetachProcess()`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L549) **assignment_expression** `g_hInstance = NULL`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L550) **binary_expression** `defined _CRTDBG_MAP_ALLOC && defined _DEBUG`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L554) **call_expression** `_CrtMemDumpAllObjectsSince(&g_MemState)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L556) **break_statement** `break;`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L558) **assignment_expression** `g_bInDllMain = FALSE`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L559) **return_statement** `return TRUE;`


### BT_GetFlags — [L565–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L565-L568)

`BUGTRAP_API DWORD APIENTRY BT_GetFlags(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L567) **return_statement** `return g_dwFlags;`


### BT_SetFlags — [L573–576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L573-L576)

`BUGTRAP_API void APIENTRY BT_SetFlags(DWORD dwFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L575) **assignment_expression** `g_dwFlags = dwFlags`


### BT_SehFilter — [L582–585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L582-L585)

`BUGTRAP_API LONG CALLBACK BT_SehFilter(PEXCEPTION_POINTERS pExceptionPointers)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L584) **call_expression** `GenericFilter(pExceptionPointers, CSymEngine::WIN32_EXCEPTION)`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L584) **return_statement** `return GenericFilter(pExceptionPointers, CSymEngine::WIN32_EXCEPTION);`


### BT_CppFilter — [L591–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L591-L594)

`BUGTRAP_API LONG CALLBACK BT_CppFilter(PEXCEPTION_POINTERS pExceptionPointers)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L593) **call_expression** `GenericFilter(pExceptionPointers, CSymEngine::CPP_EXCEPTION)`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L593) **return_statement** `return GenericFilter(pExceptionPointers, CSymEngine::CPP_EXCEPTION);`


### BT_NetFilter — [L600–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L600-L608)

`BUGTRAP_API LONG CALLBACK BT_NetFilter(PEXCEPTION_POINTERS pExceptionPointers)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L603) **call_expression** `GenericFilter(pExceptionPointers, CSymEngine::NET_EXCEPTION)`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L603) **return_statement** `return GenericFilter(pExceptionPointers, CSymEngine::NET_EXCEPTION);`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L606) **return_statement** `return 0;`


### BT_GetAppName — [L613–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L613-L616)

`BUGTRAP_API PCTSTR APIENTRY BT_GetAppName(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L615) **return_statement** `return g_szAppName;`


### BT_SetAppName — [L621–627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L621-L627)

`BUGTRAP_API void APIENTRY BT_SetAppName(PCTSTR pszAppName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L623) **if_statement** `if (pszAppName)`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L624) **call_expression** `_tcscpy_s(g_szAppName, countof(g_szAppName), pszAppName)`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L624) **call_expression** `countof(g_szAppName)`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L626) **assignment_expression** `*g_szAppName = _T("<string>")`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L626) **call_expression** `_T("<string>")`


### BT_GetAppVersion — [L632–635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L632-L635)

`BUGTRAP_API PCTSTR APIENTRY BT_GetAppVersion(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L634) **return_statement** `return g_szAppVersion;`


### BT_SetAppVersion — [L640–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L640-L646)

`BUGTRAP_API void APIENTRY BT_SetAppVersion(PCTSTR pszAppVersion)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L642) **if_statement** `if (pszAppVersion)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L643) **call_expression** `_tcscpy_s(g_szAppVersion, countof(g_szAppVersion), pszAppVersion)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L643) **call_expression** `countof(g_szAppVersion)`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L645) **assignment_expression** `*g_szAppVersion = _T("<string>")`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L645) **call_expression** `_T("<string>")`


### BT_GetSupportURL — [L651–654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L651-L654)

`BUGTRAP_API PCTSTR APIENTRY BT_GetSupportURL(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L653) **return_statement** `return g_szSupportURL;`


### BT_SetSupportURL — [L659–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L659-L665)

`BUGTRAP_API void APIENTRY BT_SetSupportURL(PCTSTR pszSupportURL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L661) **if_statement** `if (pszSupportURL)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L662) **call_expression** `_tcscpy_s(g_szSupportURL, countof(g_szSupportURL), pszSupportURL)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L662) **call_expression** `countof(g_szSupportURL)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L664) **assignment_expression** `*g_szSupportURL = _T("<string>")`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L664) **call_expression** `_T("<string>")`


### BT_GetSupportEMail — [L670–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L670-L673)

`BUGTRAP_API PCTSTR APIENTRY BT_GetSupportEMail(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L672) **return_statement** `return g_szSupportEMail;`


### BT_SetSupportEMail — [L678–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L678-L684)

`BUGTRAP_API void APIENTRY BT_SetSupportEMail(PCTSTR pszSupportEMail)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L680) **if_statement** `if (pszSupportEMail)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L681) **call_expression** `_tcscpy_s(g_szSupportEMail, countof(g_szSupportEMail), pszSupportEMail)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L681) **call_expression** `countof(g_szSupportEMail)`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L683) **assignment_expression** `*g_szSupportEMail = _T("<string>")`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L683) **call_expression** `_T("<string>")`


### BT_GetNotificationEMail — [L689–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L689-L692)

`BUGTRAP_API PCTSTR APIENTRY BT_GetNotificationEMail(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L691) **return_statement** `return g_szNotificationEMail;`


### BT_SetNotificationEMail — [L697–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L697-L703)

`BUGTRAP_API void APIENTRY BT_SetNotificationEMail(PCTSTR pszNotificationEMail)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L699) **if_statement** `if (pszNotificationEMail)`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L700) **call_expression** `_tcscpy_s(g_szNotificationEMail, countof(g_szNotificationEMail), pszNotificationEMail)`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L700) **call_expression** `countof(g_szNotificationEMail)`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L702) **assignment_expression** `*g_szNotificationEMail = _T("<string>")`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L702) **call_expression** `_T("<string>")`


### BT_GetSupportHost — [L708–711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L708-L711)

`BUGTRAP_API PCTSTR APIENTRY BT_GetSupportHost(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L710) **return_statement** `return g_szSupportHost;`


### BT_GetSupportPort — [L716–719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L716-L719)

`BUGTRAP_API SHORT APIENTRY BT_GetSupportPort(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L718) **return_statement** `return g_nSupportPort;`


### BT_SetSupportHost — [L724–730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L724-L730)

`BUGTRAP_API void APIENTRY BT_SetSupportHost(LPCTSTR pszSupportHost)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L726) **if_statement** `if (pszSupportHost)`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L727) **call_expression** `_tcscpy_s(g_szSupportHost, countof(g_szSupportHost), pszSupportHost)`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L727) **call_expression** `countof(g_szSupportHost)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L729) **assignment_expression** `*g_szSupportHost = _T("<string>")`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L729) **call_expression** `_T("<string>")`


### BT_SetSupportPort — [L735–738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L735-L738)

`BUGTRAP_API void APIENTRY BT_SetSupportPort(SHORT nSupportPort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L737) **assignment_expression** `g_nSupportPort = nSupportPort`


### BT_SetSupportServer — [L744–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L744-L748)

`BUGTRAP_API void APIENTRY BT_SetSupportServer(PCTSTR pszSupportHost, SHORT nSupportPort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L746) **call_expression** `BT_SetSupportHost(pszSupportHost)`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L747) **call_expression** `BT_SetSupportPort(nSupportPort)`


### BT_ClearLogFiles — [L750–753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L750-L753)

`BUGTRAP_API void APIENTRY BT_ClearLogFiles(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L752) **call_expression** `g_arrLogLinks.DeleteAll(true)`


### BT_GetLogFilesCount — [L758–761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L758-L761)

`BUGTRAP_API DWORD APIENTRY BT_GetLogFilesCount(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L760) **call_expression** `g_arrLogLinks.GetCount()`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L760) **cast_expression** `(DWORD)g_arrLogLinks.GetCount()`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L760) **return_statement** `return (DWORD)g_arrLogLinks.GetCount();`


### FindLogLink — [L767–782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L767-L782)

`static size_t FindLogLink(PCTSTR pszLogFile)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L770) **call_expression** `GetCompleteLogFileName(szLogFileName, pszLogFile, NULL)`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L770) **if_statement** `if (GetCompleteLogFileName(szLogFileName, pszLogFile, NULL))`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L772) **call_expression** `g_arrLogLinks.GetCount()`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L772) **init_declarator** `nItemCount = g_arrLogLinks.GetCount()`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L773) **binary_expression** `nItemPos < nItemCount`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L773) **for_statement** `for (size_t nItemPos = 0; nItemPos < nItemCount; ++nItemPos)`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L773) **init_declarator** `nItemPos = 0`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L773) **update_expression** `++nItemPos`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L775) **init_declarator** `* pLogLink = g_arrLogLinks[nItemPos]`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L776) **binary_expression** `pLogLink != NULL`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L776) **call_expression** `_ASSERTE(pLogLink != NULL)`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L777) **binary_expression** `_tcsicmp(pLogLink->GetLogFileName(), szLogFileName) == 0`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L777) **call_expression** `_tcsicmp(pLogLink->GetLogFileName(), szLogFileName)`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L777) **call_expression** `pLogLink->GetLogFileName()`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L777) **if_statement** `if (_tcsicmp(pLogLink->GetLogFileName(), szLogFileName) == 0)`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L778) **return_statement** `return nItemPos;`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L781) **return_statement** `return MAXSIZE_T;`


### BT_GetLogFileEntry — [L792–865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L792-L865)

`BUGTRAP_API DWORD APIENTRY BT_GetLogFileEntry(INT_PTR nLogFileIndexOrName, BOOL bGetByIndex, BUGTRAP_LOGTYPE* peLogType, PDWORD pdwLogEntrySize, PVOID pLogEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L794) **if_statement** `if (bGetByIndex)`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L796) **binary_expression** `nLogFileIndexOrName < 0`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L796) **binary_expression** `nLogFileIndexOrName < 0 \|\| nLogFileIndexOrName >= (INT_PTR)g_arrLogLinks.GetCount()`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L796) **binary_expression** `nLogFileIndexOrName >= (INT_PTR)g_arrLogLinks.GetCount()`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L796) **call_expression** `g_arrLogLinks.GetCount()`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L796) **cast_expression** `(INT_PTR)g_arrLogLinks.GetCount()`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L796) **if_statement** `if (nLogFileIndexOrName < 0 \|\| nLogFileIndexOrName >= (INT_PTR)g_arrLogLinks.GetCount())`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L797) **return_statement** `return ERROR_NO_MORE_ITEMS;`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L801) **binary_expression** `nLogFileIndexOrName == 0`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L801) **if_statement** `if (nLogFileIndexOrName == 0)`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L802) **return_statement** `return ERROR_BAD_ARGUMENTS;`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L804) **assignment_expression** `nLogFileIndexOrName = FindLogLink((PCTSTR)nLogFileIndexOrName)`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L804) **call_expression** `FindLogLink((PCTSTR)nLogFileIndexOrName)`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L804) **cast_expression** `(PCTSTR)nLogFileIndexOrName`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L805) **binary_expression** `nLogFileIndexOrName < 0`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L805) **if_statement** `if (nLogFileIndexOrName < 0)`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L806) **return_statement** `return ERROR_NOT_FOUND;`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L808) **cast_expression** `(size_t)nLogFileIndexOrName`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L808) **init_declarator** `* pLogLink = g_arrLogLinks[(size_t)nLogFileIndexOrName]`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L809) **binary_expression** `pLogLink != NULL`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L809) **call_expression** `_ASSERTE(pLogLink != NULL)`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L810) **call_expression** `pLogLink->GetLogType()`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L810) **init_declarator** `eLogType = pLogLink->GetLogType()`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L811) **binary_expression** `pLogEntry != NULL`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L811) **if_statement** `if (pLogEntry != NULL)`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L813) **binary_expression** `peLogType == NULL`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L813) **if_statement** `if (peLogType == NULL \|\| *peLogType != eLogType \|\| pdwLogEntrySize == NULL)`
- [L813–814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L813-L814) **binary_expression** `peLogType == NULL \|\| *peLogType != eLogType`
- [L813–815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L813-L815) **binary_expression** `peLogType == NULL \|\| *peLogType != eLogType \|\| pdwLogEntrySize == NULL`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L814) **binary_expression** `*peLogType != eLogType`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L815) **binary_expression** `pdwLogEntrySize == NULL`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L817) **return_statement** `return ERROR_BAD_ARGUMENTS;`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L819) **switch_statement** `switch (eLogType)`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L821) **case_statement** `case BTLT_LOGFILE`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L822) **binary_expression** `*pdwLogEntrySize != sizeof(BUGTRAP_LOGFILEENTRY)`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L822) **if_statement** `if (*pdwLogEntrySize != sizeof(BUGTRAP_LOGFILEENTRY))`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L822) **sizeof_expression** `sizeof(BUGTRAP_LOGFILEENTRY)`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L823) **return_statement** `return ERROR_INCORRECT_SIZE;`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L825) **cast_expression** `(BUGTRAP_LOGFILEENTRY*)pLogEntry`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L825) **init_declarator** `* pLogFileEntry = (BUGTRAP_LOGFILEENTRY*)pLogEntry`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L826) **call_expression** `_tcscpy_s(pLogFileEntry->szLogFileName, countof(pLogFileEntry->szLogFileName), pLogLink->GetLogFileName())`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L826) **call_expression** `countof(pLogFileEntry->szLogFileName)`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L826) **call_expression** `pLogLink->GetLogFileName()`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L828) **break_statement** `break;`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L829) **case_statement** `case BTLT_REGEXPORT`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L830) **binary_expression** `*pdwLogEntrySize != sizeof(BUGTRAP_REGEXPORTENTRY)`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L830) **if_statement** `if (*pdwLogEntrySize != sizeof(BUGTRAP_REGEXPORTENTRY))`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L830) **sizeof_expression** `sizeof(BUGTRAP_REGEXPORTENTRY)`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L831) **return_statement** `return ERROR_INCORRECT_SIZE;`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L833) **cast_expression** `(BUGTRAP_REGEXPORTENTRY*)pLogEntry`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L833) **init_declarator** `* pRegExportEntry = (BUGTRAP_REGEXPORTENTRY*)pLogEntry`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L834) **cast_expression** `(CRegLink*)pLogLink`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L834) **init_declarator** `* pRegLink = (CRegLink*)pLogLink`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L835) **call_expression** `_tcscpy_s(pRegExportEntry->szLogFileName, countof(pRegExportEntry->szLogFileName), pRegLink->GetLogFileName())`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L835) **call_expression** `countof(pRegExportEntry->szLogFileName)`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L835) **call_expression** `pRegLink->GetLogFileName()`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L836) **call_expression** `_tcscpy_s(pRegExportEntry->szRegKey, countof(pRegExportEntry->szRegKey), pRegLink->GetRegKey())`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L836) **call_expression** `countof(pRegExportEntry->szRegKey)`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L836) **call_expression** `pRegLink->GetRegKey()`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L838) **break_statement** `break;`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L839) **case_statement** `default`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L840) **call_expression** `_ASSERT(FALSE)`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L841) **return_statement** `return ERROR_INTERNAL_ERROR;`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L846) **binary_expression** `peLogType != NULL`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L846) **if_statement** `if (peLogType != NULL)`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L847) **assignment_expression** `*peLogType = eLogType`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L848) **binary_expression** `pdwLogEntrySize != NULL`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L848) **if_statement** `if (pdwLogEntrySize != NULL)`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L850) **switch_statement** `switch (eLogType)`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L852) **case_statement** `case BTLT_LOGFILE`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L853) **assignment_expression** `*pdwLogEntrySize = sizeof(BUGTRAP_LOGFILEENTRY)`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L853) **sizeof_expression** `sizeof(BUGTRAP_LOGFILEENTRY)`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L854) **break_statement** `break;`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L855) **case_statement** `case BTLT_REGEXPORT`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L856) **assignment_expression** `*pdwLogEntrySize = sizeof(BUGTRAP_REGEXPORTENTRY)`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L856) **sizeof_expression** `sizeof(BUGTRAP_REGEXPORTENTRY)`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L857) **break_statement** `break;`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L858) **case_statement** `default`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L859) **call_expression** `_ASSERT(FALSE)`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L860) **return_statement** `return ERROR_INTERNAL_ERROR;`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L864) **return_statement** `return ERROR_SUCCESS;`


### BT_AddLogFile — [L870–881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L870-L881)

`BUGTRAP_API void APIENTRY BT_AddLogFile(PCTSTR pszLogFile)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L872) **binary_expression** `pszLogFile && *pszLogFile`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L872) **if_statement** `if (pszLogFile && *pszLogFile)`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L874) **binary_expression** `FindLogLink(pszLogFile) == MAXSIZE_T`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L874) **call_expression** `FindLogLink(pszLogFile)`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L874) **if_statement** `if (FindLogLink(pszLogFile) == MAXSIZE_T)`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L876) **init_declarator** `* pLogLink = new CLogLink(pszLogFile)`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L876) **new_expression** `new CLogLink(pszLogFile)`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L877) **binary_expression** `pLogLink != NULL`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L877) **if_statement** `if (pLogLink != NULL)`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L878) **call_expression** `g_arrLogLinks.AddItem(pLogLink)`


### BT_AddRegFile — [L887–898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L887-L898)

`BUGTRAP_API void APIENTRY BT_AddRegFile(LPCTSTR pszRegFile, PCTSTR pszRegKey)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L889) **binary_expression** `pszRegFile && *pszRegFile`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L889) **if_statement** `if (pszRegFile && *pszRegFile)`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L891) **binary_expression** `FindLogLink(pszRegFile) == MAXSIZE_T`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L891) **call_expression** `FindLogLink(pszRegFile)`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L891) **if_statement** `if (FindLogLink(pszRegFile) == MAXSIZE_T)`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L893) **init_declarator** `* pRegLink = new CRegLink(pszRegFile, pszRegKey)`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L893) **new_expression** `new CRegLink(pszRegFile, pszRegKey)`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L894) **binary_expression** `pRegLink != NULL`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L894) **if_statement** `if (pRegLink != NULL)`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L895) **call_expression** `g_arrLogLinks.AddItem(pRegLink)`


### BT_DeleteLogFile — [L903–911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L903-L911)

`BUGTRAP_API void APIENTRY BT_DeleteLogFile(PCTSTR pszLogFile)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L905) **binary_expression** `pszLogFile && *pszLogFile`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L905) **if_statement** `if (pszLogFile && *pszLogFile)`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L907) **call_expression** `FindLogLink(pszLogFile)`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L907) **init_declarator** `nItemPos = FindLogLink(pszLogFile)`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L908) **binary_expression** `nItemPos != MAXSIZE_T`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L908) **if_statement** `if (nItemPos != MAXSIZE_T)`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L909) **call_expression** `g_arrLogLinks.DeleteItem(nItemPos)`


### BT_GetPreErrHandler — [L916–919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L916-L919)

`BUGTRAP_API BT_ErrHandler APIENTRY BT_GetPreErrHandler(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L918) **return_statement** `return g_pfnPreErrHandler;`


### BT_SetPreErrHandler — [L925–929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L925-L929)

`BUGTRAP_API void APIENTRY BT_SetPreErrHandler(BT_ErrHandler pfnPreErrHandler, INT_PTR nPreErrHandlerParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L927) **assignment_expression** `g_pfnPreErrHandler = pfnPreErrHandler`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L928) **assignment_expression** `g_nPreErrHandlerParam = nPreErrHandlerParam`


### BT_GetPostErrHandler — [L934–937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L934-L937)

`BUGTRAP_API BT_ErrHandler APIENTRY BT_GetPostErrHandler(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L936) **return_statement** `return g_pfnPostErrHandler;`


### BT_GetCustomActivityHandler — [L942–945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L942-L945)

`BUGTRAP_API BT_CustomActivityHandler APIENTRY BT_GetCustomActivityHandler(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L944) **return_statement** `return g_pfnCustomActivityHandler;`


### BT_SetCustomActivityHandler — [L951–955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L951-L955)

`BUGTRAP_API void APIENTRY BT_SetCustomActivityHandler(BT_CustomActivityHandler pfnCustomActivityHandler, INT_PTR nCustomActivityHandlerParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L953) **assignment_expression** `g_pfnCustomActivityHandler = pfnCustomActivityHandler`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L954) **assignment_expression** `g_nCustomActivityHandlerParam = nCustomActivityHandlerParam`


### BT_SetPostErrHandler — [L961–965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L961-L965)

`BUGTRAP_API void APIENTRY BT_SetPostErrHandler(BT_ErrHandler pfnPostErrHandler, INT_PTR nPostErrHandlerParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L963) **assignment_expression** `g_pfnPostErrHandler = pfnPostErrHandler`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L964) **assignment_expression** `g_nPostErrHandlerParam = nPostErrHandlerParam`


### BT_GetLogFileName — [L971–979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L971-L979)

`BUGTRAP_API PCTSTR APIENTRY BT_GetLogFileName(INT_PTR iHandle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L973) **call_expression** `EnterLogFunction(iHandle)`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L973) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L974) **if_statement** `if (! pLogFile)`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L974) **unary_expression** `! pLogFile`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L975) **return_statement** `return NULL;`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L976) **call_expression** `pLogFile->GetLogFileName()`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L976) **init_declarator** `pszLogFileName = pLogFile->GetLogFileName()`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L977) **call_expression** `LeaveLogFunction(pLogFile)`
- [L978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L978) **return_statement** `return pszLogFileName;`


### BT_GetLogSizeInEntries — [L985–993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L985-L993)

`BUGTRAP_API DWORD APIENTRY BT_GetLogSizeInEntries(INT_PTR iHandle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L987) **call_expression** `EnterLogFunction(iHandle)`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L987) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L988) **if_statement** `if (! pLogFile)`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L988) **unary_expression** `! pLogFile`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L989) **return_statement** `return 0;`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L990) **call_expression** `pLogFile->GetLogSizeInEntries()`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L990) **init_declarator** `dwLogSizeInEntries = pLogFile->GetLogSizeInEntries()`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L991) **call_expression** `LeaveLogFunction(pLogFile)`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L992) **return_statement** `return dwLogSizeInEntries;`


### BT_SetLogSizeInEntries — [L1000–1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1000-L1008)

`BUGTRAP_API BOOL APIENTRY BT_SetLogSizeInEntries(INT_PTR iHandle, DWORD dwLogSizeInEntries)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1002) **call_expression** `EnterLogFunction(iHandle)`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1002) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1003) **if_statement** `if (! pLogFile)`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1003) **unary_expression** `! pLogFile`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1004) **return_statement** `return FALSE;`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1005) **call_expression** `pLogFile->SetLogSizeInEntries(dwLogSizeInEntries)`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1005) **init_declarator** `bResult = pLogFile->SetLogSizeInEntries(dwLogSizeInEntries)`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1006) **call_expression** `LeaveLogFunction(pLogFile)`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1007) **return_statement** `return bResult;`


### BT_GetLogSizeInBytes — [L1014–1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1014-L1022)

`BUGTRAP_API DWORD APIENTRY BT_GetLogSizeInBytes(INT_PTR iHandle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1016) **call_expression** `EnterLogFunction(iHandle)`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1016) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1017) **if_statement** `if (! pLogFile)`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1017) **unary_expression** `! pLogFile`
- [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1018) **return_statement** `return 0;`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1019) **call_expression** `pLogFile->GetLogSizeInBytes()`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1019) **init_declarator** `dwLogSizeInBytes = pLogFile->GetLogSizeInBytes()`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1020) **call_expression** `LeaveLogFunction(pLogFile)`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1021) **return_statement** `return dwLogSizeInBytes;`


### BT_SetLogSizeInBytes — [L1029–1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1029-L1037)

`BUGTRAP_API BOOL APIENTRY BT_SetLogSizeInBytes(INT_PTR iHandle, DWORD dwLogSizeInBytes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1031) **call_expression** `EnterLogFunction(iHandle)`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1031) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1032) **if_statement** `if (! pLogFile)`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1032) **unary_expression** `! pLogFile`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1033) **return_statement** `return FALSE;`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1034) **call_expression** `pLogFile->SetLogSizeInBytes(dwLogSizeInBytes)`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1034) **init_declarator** `bResult = pLogFile->SetLogSizeInBytes(dwLogSizeInBytes)`
