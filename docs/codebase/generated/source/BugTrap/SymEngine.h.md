# RanSource/BugTrap/SymEngine.h

Source: [RanSource/BugTrap/SymEngine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h)

- Encoding: `utf-8-sig`; lines: 828
- Parsed function definitions: 22; syntax errors: 16
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L17) `EnumProcess.h` — relative-exact: [RanSource/BugTrap/EnumProcess.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L19) `StrStream.h` — relative-exact: [RanSource/BugTrap/StrStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrStream.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L20) `Encoding.h` — relative-exact: [RanSource/BugTrap/Encoding.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L21) `XmlWriter.h` — relative-exact: [RanSource/BugTrap/XmlWriter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L22) `SmartPtr.h` — relative-exact: [RanSource/BugTrap/SmartPtr.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L23) `InterfacePtr.h` — relative-exact: [RanSource/BugTrap/InterfacePtr.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L26) `NetThunks.h` — relative-exact: [RanSource/BugTrap/NetThunks.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h)

## Types, fields, declarations, enumerators and macros
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L30) **type_definition** `typedef DWORD (WINAPI *PFSymGetOptions)(VOID);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L32) **type_definition** `typedef DWORD (WINAPI *PFSymSetOptions)(DWORD SymOptions);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L34) **type_definition** `typedef BOOL (WINAPI *PFSymInitialize)(HANDLE hProcess, PSTR UserSearchPath, BOOL fInvadeProcess);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L36) **type_definition** `typedef BOOL (WINAPI *PFSymCleanup)(HANDLE hProcess);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L38) **type_definition** `typedef DWORD64 (WINAPI *PFSymGetModuleBase64)(HANDLE hProcess, DWORD64 dwAddr);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L40) **type_definition** `typedef BOOL (WINAPI *PFSymFromAddr)(HANDLE hProcess, DWORD64 dwAddr, PDWORD64 pdwDisplacement, PSYMBOL_INFO Symbol);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L42) **type_definition** `typedef BOOL (WINAPI *PFSymGetLineFromAddr64)(HANDLE hProcess, DWORD64 dwAddr, PDWORD pdwDisplacement, PIMAGEHLP_LINE64 Line);`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L44) **type_definition** `typedef BOOL (WINAPI *PFStackWalk64)(DWORD dwMachineType, HANDLE hProcess, HANDLE hThread, LPSTACKFRAME64 StackFrame, PVOID ContextRecord, PREAD_PROCESS_MEMORY_ROUTINE64 ReadMemoryRoutine, PFUNCTION_TABLE_ACCESS_ROUTINE64 FunctionTableAccessRoutine, PGET_MODULE_BASE_ROUTINE64 GetModuleBaseRoutine, PTRANSLATE_ADDRESS_ROUTINE64 TranslateAddress);`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L46) **type_definition** `typedef PVOID (WINAPI *PFSymFunctionTableAccess64)(HANDLE hProcess, DWORD64 AddrBase);`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L48) **type_definition** `typedef BOOL (WINAPI *PFMiniDumpWriteDump)(HANDLE hProcess, DWORD ProcessId, HANDLE hFile, MINIDUMP_TYPE DumpType, CONST PMINIDUMP_EXCEPTION_INFORMATION ExceptionParam, CONST PMINIDUMP_USER_STREAM_INFORMATION UserEncoderParam, CONST PMINIDUMP_CALLBACK_INFORMATION CallbackParam);`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L50) **type_definition** `typedef HANDLE (WINAPI *PFOpenThread)(DWORD dwDesiredAccess, BOOL bInheritHandle, DWORD dwThreadId);`
- [L53–640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L53-L640) **class_specifier** `CSymEngine`
- [L57–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L57-L69) **enum_specifier** `EXCEPTION_TYPE`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L60) **enumerator** `NO_EXCEPTION`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L62) **enumerator** `WIN32_EXCEPTION`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L64) **enumerator** `CPP_EXCEPTION`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L67) **enumerator** `NET_EXCEPTION`
- [L72–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L72-L117) **class_specifier** `CScreenShot`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L76) **declaration** `CScreenShot(void);`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L78) **declaration** `~CScreenShot(void);`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L80) **field_declaration** `BOOL WriteScreenShot(PCTSTR pszFileName);`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L84) **declaration** `CScreenShot(const CScreenShot& rScreenShot);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L86) **field_declaration** `CScreenShot& operator=(const CScreenShot& rScreenShot);`
- [L89–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L89-L111) **struct_specifier** `CBitmapInfo`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L93) **declaration** `CBitmapInfo(void);`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L95) **declaration** `~CBitmapInfo(void);`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L97) **field_declaration** `void Free(void);`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L100) **field_declaration** `PBITMAPINFO m_pBmpInfo;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L102) **field_declaration** `PBYTE m_pBitsArray;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L104) **field_declaration** `DWORD m_dwBmpHdrSize;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L106) **field_declaration** `DWORD m_dwBitsArraySize;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L110) **field_declaration** `void Destroy(void);`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L114) **field_declaration** `CBitmapInfo* m_arrBitmaps;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L116) **field_declaration** `DWORD m_dwNumMonitors;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L120) **type_definition** `typedef CSmartPtr<CScreenShot, CPtrLinkEngine<CScreenShot, CPtrTraits> > CScreenShotPtr;`
- [L123–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L123-L147) **class_specifier** `CEngineParams`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L127) **declaration** `CEngineParams(void);`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L129) **declaration** `CEngineParams(PEXCEPTION_POINTERS pExceptionPointers, EXCEPTION_TYPE eExceptionType);`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L132) **field_declaration** `PEXCEPTION_POINTERS m_pExceptionPointers;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L134) **field_declaration** `CInterfacePtr<IErrorInfo> m_pErrorInfo;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L136) **field_declaration** `DWORD m_dwLastError;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L138) **field_declaration** `EXCEPTION_TYPE m_eExceptionType;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L140) **field_declaration** `SYSTEMTIME m_DateTime;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L142) **field_declaration** `CScreenShotPtr m_pScreenShot;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L146) **field_declaration** `void MakeScreenShot(void);`
- [L150–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L150-L172) **struct_specifier** `CStackTraceEntry`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L153) **declaration** `CStackTraceEntry(void);`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L155) **field_declaration** `TCHAR m_szModule[MAX_PATH];`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L157) **field_declaration** `TCHAR m_szAddress[32];`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L159) **field_declaration** `TCHAR m_szFunctionName[512];`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L161) **field_declaration** `TCHAR m_szFunctionOffset[32];`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L163) **field_declaration** `TCHAR m_szFunctionInfo[512];`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L165) **field_declaration** `TCHAR m_szSourceFile[MAX_PATH];`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L167) **field_declaration** `TCHAR m_szLineNumber[16];`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L169) **field_declaration** `TCHAR m_szLineOffset[32];`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L171) **field_declaration** `TCHAR m_szLineInfo[64];`
- [L176–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L176-L186) **struct_specifier** `CStackWalkContext`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L179) **declaration** `CStackWalkContext(void);`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L181) **field_declaration** `STACKFRAME64 m_stFrame;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L183) **field_declaration** `CONTEXT m_context;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L185) **field_declaration** `HANDLE m_hThread;`
- [L189–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L189-L203) **struct_specifier** `COsInfo`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L192) **declaration** `COsInfo(void);`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L194) **field_declaration** `PCTSTR m_pszWinVersion;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L196) **field_declaration** `TCHAR m_szSPVersion[128];`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L198) **field_declaration** `TCHAR m_szBuildNumber[16];`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L201) **field_declaration** `WCHAR m_szNetVersion[64];`
- [L206–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L206-L216) **struct_specifier** `CErrorInfo`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L209) **declaration** `CErrorInfo(void);`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L211) **field_declaration** `PCTSTR m_pszWhat;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L213) **field_declaration** `TCHAR m_szProcessName[MAX_PATH];`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L215) **field_declaration** `TCHAR m_szProcessID[16];`
- [L219–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L219-L227) **struct_specifier** `CCpusInfo`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L222) **declaration** `CCpusInfo(void);`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L224) **field_declaration** `PCTSTR m_pszCpuArch;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L226) **field_declaration** `DWORD m_dwNumCpus;`
- [L230–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L230-L240) **struct_specifier** `CCpuInfo`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L233) **declaration** `CCpuInfo(void);`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L235) **field_declaration** `TCHAR m_szCpuId[128];`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L237) **field_declaration** `TCHAR m_szCpuSpeed[16];`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L239) **field_declaration** `TCHAR m_szCpuDescription[128];`
- [L243–257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L243-L257) **struct_specifier** `CMemInfo`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L246) **declaration** `CMemInfo(void);`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L248) **field_declaration** `TCHAR m_szMemoryLoad[8];`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L250) **field_declaration** `TCHAR m_szTotalPhys[16];`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L252) **field_declaration** `TCHAR m_szAvailPhys[16];`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L254) **field_declaration** `TCHAR m_szTotalPageFile[16];`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L256) **field_declaration** `TCHAR m_szAvailPageFile[16];`
- [L260–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L260-L281) **struct_specifier** `CSysErrorInfo`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L264) **declaration** `CSysErrorInfo(void);`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L266) **declaration** `~CSysErrorInfo(void);`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L268) **declaration** `CSysErrorInfo(const CSysErrorInfo& rErrorInfo);`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L270) **field_declaration** `CSysErrorInfo& operator=(const CSysErrorInfo& rErrorInfo);`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L272) **field_declaration** `TCHAR m_szErrorCode[16];`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L274) **field_declaration** `PTSTR m_pszMessageBuffer;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L278) **field_declaration** `void FreeData(void);`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L280) **field_declaration** `void CopyData(const CSysErrorInfo& rErrorInfo);`
- [L284–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L284-L294) **struct_specifier** `CComErrorInfo`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L287) **field_declaration** `CStrHolder m_strDescription;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L289) **field_declaration** `CStrHolder m_strHelpFile;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L291) **field_declaration** `CStrHolder m_strSource;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L293) **field_declaration** `CStrHolder m_strGuid;`
- [L297–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L297-L370) **struct_specifier** `CRegistersValues`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L300) **declaration** `CRegistersValues(void);`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L303) **field_declaration** `TCHAR m_szEax[16];`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L305) **field_declaration** `TCHAR m_szEbx[16];`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L307) **field_declaration** `TCHAR m_szEcx[16];`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L309) **field_declaration** `TCHAR m_szEdx[16];`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L311) **field_declaration** `TCHAR m_szEsi[16];`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L313) **field_declaration** `TCHAR m_szEdi[16];`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L315) **field_declaration** `TCHAR m_szEsp[16];`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L317) **field_declaration** `TCHAR m_szEbp[16];`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L319) **field_declaration** `TCHAR m_szEip[16];`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L321) **field_declaration** `TCHAR m_szSegCs[16];`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L323) **field_declaration** `TCHAR m_szSegDs[16];`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L325) **field_declaration** `TCHAR m_szSegSs[16];`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L327) **field_declaration** `TCHAR m_szSegEs[16];`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L329) **field_declaration** `TCHAR m_szSegFs[16];`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L331) **field_declaration** `TCHAR m_szSegGs[16];`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L333) **field_declaration** `TCHAR m_szEFlags[16];`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L336) **field_declaration** `TCHAR m_szRax[32];`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L338) **field_declaration** `TCHAR m_szRbx[32];`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L340) **field_declaration** `TCHAR m_szRcx[32];`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L342) **field_declaration** `TCHAR m_szRdx[32];`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L344) **field_declaration** `TCHAR m_szRsi[32];`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L346) **field_declaration** `TCHAR m_szRdi[32];`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L348) **field_declaration** `TCHAR m_szRsp[32];`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L350) **field_declaration** `TCHAR m_szRbp[32];`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L352) **field_declaration** `TCHAR m_szRip[32];`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L354) **field_declaration** `TCHAR m_szSegCs[16];`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L356) **field_declaration** `TCHAR m_szSegDs[16];`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L358) **field_declaration** `TCHAR m_szSegSs[16];`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L360) **field_declaration** `TCHAR m_szSegEs[16];`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L362) **field_declaration** `TCHAR m_szSegFs[16];`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L364) **field_declaration** `TCHAR m_szSegGs[16];`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L366) **field_declaration** `TCHAR m_szEFlags[16];`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L373) **field_declaration** `HANDLE m_hSymProcess;`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L375) **field_declaration** `HINSTANCE m_hDbgHelpDll;`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L377) **field_declaration** `HINSTANCE m_hKernelDll;`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L379) **field_declaration** `PEXCEPTION_POINTERS m_pExceptionPointers;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L381) **field_declaration** `SYSTEMTIME m_DateTime;`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L383) **field_declaration** `EXCEPTION_TYPE m_eExceptionType;`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L385) **field_declaration** `DWORD64 m_dwExceptionAddress;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L387) **field_declaration** `CONTEXT m_StartExceptionContext;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L389) **field_declaration** `CInterfacePtr<IErrorInfo> m_pErrorInfo;`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L391) **field_declaration** `DWORD m_dwLastError;`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L393) **field_declaration** `CScreenShotPtr m_pScreenShot;`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L395) **field_declaration** `CStackWalkContext m_swContext;`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L397) **field_declaration** `DWORD m_dwFrameCount;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L401) **field_declaration** `CNetStackTrace* m_pNetStackTrace;`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L405) **field_declaration** `PFSymGetOptions FSymGetOptions;`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L407) **field_declaration** `PFSymSetOptions FSymSetOptions;`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L409) **field_declaration** `PFSymInitialize FSymInitialize;`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L411) **field_declaration** `PFSymCleanup FSymCleanup;`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L413) **field_declaration** `PFSymGetModuleBase64 FSymGetModuleBase64;`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L415) **field_declaration** `PFSymFromAddr FSymFromAddr;`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L417) **field_declaration** `PFSymGetLineFromAddr64 FSymGetLineFromAddr64;`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L419) **field_declaration** `PFStackWalk64 FStackWalk64;`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L421) **field_declaration** `PFSymFunctionTableAccess64 FSymFunctionTableAccess64;`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L423) **field_declaration** `PFMiniDumpWriteDump FMiniDumpWriteDump;`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L425) **field_declaration** `PFOpenThread FOpenThread;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L428) **field_declaration** `static PCTSTR ConvertExceptionCodeToString(DWORD dwException);`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L430) **field_declaration** `static BOOL CALLBACK ReadProcessMemoryProc64(HANDLE hProcess, DWORD64 pBaseAddress, PVOID pBuffer, DWORD dwSize, PDWORD pdwNumberOfBytesRead);`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L432) **field_declaration** `static void SafeCopy(PVOID pDestination, PVOID pSource, DWORD dwSize);`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L434) **field_declaration** `static BOOL AddFileToArchive(zipFile hZipFile, PCTSTR pszFilePath, PCTSTR pszFileName);`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L436) **field_declaration** `BOOL AdjustExceptionStackFrame(void);`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L438) **field_declaration** `static void InitStackFrame(LPSTACKFRAME64 pStackFrame, const CONTEXT* pContext);`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L440) **field_declaration** `static BOOL GetCurrentThreadContext(PCONTEXT pContext);`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L442) **field_declaration** `BOOL InitStackTrace(HANDLE hThread);`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L444) **field_declaration** `BOOL InitStackTrace(LPSTACKFRAME64 pStackFrame);`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L446) **field_declaration** `void GetWin32StackTrace(CUTF8EncStream& rEncStream, DWORD dwThreadID, HANDLE hThread, PCSTR pszThreadStatus);`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L448) **field_declaration** `void GetWin32StackTrace(CXmlWriter& rXmlWriter, DWORD dwThreadID, HANDLE hThread, PCTSTR pszThreadStatus);`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L450) **field_declaration** `BOOL GetErrorInfo(CXmlWriter& rXmlWriter);`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L453) **field_declaration** `BOOL GetErrorInfo(CXmlWriter& rXmlWriter, CNetStackTrace* pNetStackTrace, gcroot<Exception^> exception, DWORD dwNestedLevel);`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L456) **field_declaration** `void GetRegistersInfo(CXmlWriter& rXmlWriter);`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L458) **field_declaration** `void GetSysErrorInfo(CXmlWriter& rXmlWriter);`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L460) **field_declaration** `void GetComErrorInfo(CXmlWriter& rXmlWriter);`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L462) **field_declaration** `void GetCpusInfo(CXmlWriter& rXmlWriter);`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L464) **field_declaration** `void GetOsInfo(CXmlWriter& rXmlWriter);`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L466) **field_declaration** `void GetMemInfo(CXmlWriter& rXmlWriter);`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L469) **field_declaration** `void GetNetStackTrace(CUTF8EncStream& rEncStream);`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L471) **field_declaration** `void GetNetStackTrace(CXmlWriter& rXmlWriter);`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L474) **field_declaration** `void GetWin32ThreadsList(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess);`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L476) **field_declaration** `void GetWin32ThreadsList(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess);`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L479) **field_declaration** `void GetNetThreadsList(CUTF8EncStream& rEncStream);`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L481) **field_declaration** `void GetNetThreadsList(CXmlWriter& rXmlWriter);`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L484) **field_declaration** `void GetModuleList(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess, CEnumProcess::CProcessEntry& rProcEntry);`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L486) **field_declaration** `void GetModuleList(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess, CEnumProcess::CProcessEntry& rProcEntry);`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L489) **field_declaration** `void GetAssemblyList(CUTF8EncStream& rEncStream);`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L491) **field_declaration** `void GetAssemblyList(CXmlWriter& rXmlWriter);`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L494) **field_declaration** `void GetProcessList(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess);`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L496) **field_declaration** `void GetProcessList(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess);`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L498) **field_declaration** `static void GetOsInfo(COsInfo& rOsInfo);`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L500) **field_declaration** `static void GetCpusInfo(CCpusInfo& rCpusInfo);`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L502) **field_declaration** `static BOOL GetCpuInfo(DWORD dwCpuNum, CCpuInfo& rCpuInfo);`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L504) **field_declaration** `static void GetMemInfo(CMemInfo& rMemInfo);`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L506) **field_declaration** `void GetSysErrorInfo(CSysErrorInfo& rErrorInfo);`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L508) **field_declaration** `BOOL GetComErrorInfo(CComErrorInfo& rErrorInfo);`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L510) **field_declaration** `BOOL GetErrorInfo(CErrorInfo& rErrorInfo);`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L512) **field_declaration** `void GetRegistersValues(CRegistersValues& rRegVals);`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L514) **field_declaration** `BOOL GetFirstWin32StackTraceString(CUTF8EncStream& rEncStream, HANDLE hThread = NULL);`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L516) **field_declaration** `BOOL GetNextWin32StackTraceString(CUTF8EncStream& rEncStream);`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L519) **field_declaration** `BOOL GetFirstNetStackTraceString(CUTF8EncStream& rEncStream);`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L521) **field_declaration** `BOOL GetNextNetStackTraceString(CUTF8EncStream& rEncStream);`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L524) **field_declaration** `void GetRegistersString(CUTF8EncStream& rEncStream);`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L526) **field_declaration** `BOOL GetWin32ErrorString(CUTF8EncStream& rEncStream);`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L529) **field_declaration** `BOOL GetNetErrorString(CUTF8EncStream& rEncStream);`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L531) **field_declaration** `BOOL GetNetErrorStringEx(CUTF8EncStream& rEncStream);`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L534) **field_declaration** `BOOL GetErrorString(CUTF8EncStream& rEncStream);`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L536) **field_declaration** `void GetSysErrorString(CUTF8EncStream& rEncStream);`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L538) **field_declaration** `void GetComErrorString(CUTF8EncStream& rEncStream);`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L540) **field_declaration** `static void GetCpuString(CUTF8EncStream& rEncStream);`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L542) **field_declaration** `static void GetOsString(CUTF8EncStream& rEncStream);`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L544) **field_declaration** `static void GetMemString(CUTF8EncStream& rEncStream);`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L546) **field_declaration** `static void GetEnvironmentStrings(CUTF8EncStream& rEncStream);`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L548) **field_declaration** `static void GetEnvironmentStrings(CXmlWriter& rXmlWriter);`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L550) **field_declaration** `static void GetComputerIPs(CStrStream& rStream);`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L552) **field_declaration** `static void GetComputerIPs(CUTF8EncStream& rEncStream);`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L554) **field_declaration** `static void GetComputerIPs(CXmlWriter& rXmlWriter);`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L556) **field_declaration** `void GetDateTime(PTSTR pszDateTime, DWORD dwDateTimeSize);`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L558) **field_declaration** `void GetTimeStamp(PTSTR pszTimeStamp, DWORD dwTimeStampSize);`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L560) **field_declaration** `void GetErrorLog(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess);`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L562) **field_declaration** `void GetErrorLog(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess);`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L565) **declaration** `CSymEngine(const CSymEngine& rSymEngine);`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L567) **field_declaration** `CSymEngine& operator=(const CSymEngine& rSymEngine);`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L571) **declaration** `explicit CSymEngine(const CEngineParams& rParams);`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L573) **declaration** `~CSymEngine(void);`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L575) **field_declaration** `void SetEngineParameters(const CEngineParams& rParams);`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L577) **field_declaration** `void ResetEngineParameters(void);`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L579) **field_declaration** `BOOL IsMiniDumpSupported(void) const;`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L581) **field_declaration** `BOOL WriteReport(PCTSTR pszFileName, CEnumProcess* pEnumProcess);`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L583) **field_declaration** `BOOL ArchiveReportFiles(PCTSTR pszReportFolder, PCTSTR pszArchiveFileName);`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L585) **field_declaration** `BOOL WriteReportArchive(PCTSTR pszArchiveFileName, CEnumProcess* pEnumProcess);`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L587) **field_declaration** `static BOOL AppendFileToReport(PCTSTR pszArchiveFileName, PCTSTR pszFileName);`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L589) **field_declaration** `BOOL WriteReportFiles(PCTSTR pszFolderName, CEnumProcess* pEnumProcess);`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L591) **field_declaration** `BOOL WriteLog(PCTSTR pszFileName, CEnumProcess* pEnumProcess);`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L593) **field_declaration** `BOOL WriteDump(PCTSTR pszFileName);`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L595) **field_declaration** `BOOL WriteScreenShot(PCTSTR pszFileName);`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L597) **field_declaration** `static PCTSTR GetReportFileExtension(void);`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L599) **field_declaration** `static PCTSTR GetLogFileExtension(void);`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L601) **field_declaration** `void GetReportFileName(PCTSTR pszExtension, PTSTR pszFileName, DWORD dwBufferSize) const;`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L603) **field_declaration** `void GetReportFileName(PTSTR pszFileName, DWORD dwBufferSize) const;`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L605) **field_declaration** `BOOL GetFirstStackTraceEntry(CStackTraceEntry& rEntry, HANDLE hThread = NULL);`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L607) **field_declaration** `BOOL GetNextStackTraceEntry(CStackTraceEntry& rEntry);`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L609) **field_declaration** `BOOL CheckStackTrace(HMODULE hModule);`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L612) **field_declaration** `BOOL GetFirstStackTraceEntry(CNetStackTrace::CNetStackTraceEntry& rEntry);`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L614) **field_declaration** `BOOL GetNextStackTraceEntry(CNetStackTrace::CNetStackTraceEntry& rEntry);`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L617) **field_declaration** `void GetRegistersString(PTSTR pszRegString, DWORD dwRegStringSize);`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L619) **field_declaration** `BOOL GetWin32ErrorString(CStrStream& rStream);`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L622) **field_declaration** `BOOL IsNetException(void) const;`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L624) **field_declaration** `BOOL GetNetErrorString(CStrStream& rStream);`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L626) **field_declaration** `BOOL GetNetErrorStringEx(CStrStream& rStream);`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L629) **field_declaration** `BOOL GetErrorString(CStrStream& rStream);`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L631) **field_declaration** `static void GetCpuString(CStrStream& rStream);`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L633) **field_declaration** `static BOOL GetVersionString(PCTSTR pszModuleName, PTSTR pszVersionString, DWORD dwVersionStringSize);`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L635) **field_declaration** `static void GetOsString(PTSTR pszOSString, DWORD dwOSStringSize);`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L637) **field_declaration** `static void GetMemString(PTSTR pszMemString, DWORD dwMemStringSize);`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L639) **field_declaration** `static void GetEnvironmentStrings(CStrStream& rStream);`

## Conditional compilation and directives
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L25) `#ifdef _MANAGED`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L27) `#endif`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L65) `#ifdef _MANAGED`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L68) `#endif`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L199) `#ifdef _MANAGED`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L202) `#endif`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L301) `#if defined _M_IX86`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L334) `#elif defined _M_X64`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L367) `#else`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L369) `#endif`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L399) `#ifdef _MANAGED`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L402) `#endif`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L451) `#ifdef _MANAGED`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L454) `#endif`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L467) `#ifdef _MANAGED`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L472) `#endif`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L477) `#ifdef _MANAGED`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L482) `#endif`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L487) `#ifdef _MANAGED`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L492) `#endif`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L517) `#ifdef _MANAGED`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L522) `#endif`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L527) `#ifdef _MANAGED`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L532) `#endif`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L610) `#ifdef _MANAGED`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L615) `#endif`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L620) `#ifdef _MANAGED`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L627) `#endif`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L658) `#if defined _M_IX86`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L660) `#elif defined _M_X64`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L665) `#else`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L667) `#endif`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L740) `#ifndef _MANAGED`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L760) `#endif`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L762) `#ifdef _MANAGED`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L828) `#endif`

## Function list
- [L642–645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L642-L645) `inline CSymEngine::CStackWalkContext::CStackWalkContext(void)` → [`CStackWalkContext`](../../symbols/35.md#sym-356be5793d16f96aa7663df110fa325303cbf1e4)
- [L655–668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L655-L668) `inline BOOL CALLBACK CSymEngine::ReadProcessMemoryProc64(HANDLE hProcess, DWORD64 pBaseAddress, PVOID pBuffer, DWORD dwSize, PDWORD pdwNumberOfBytesRead)` → [`ReadProcessMemoryProc64`](../../symbols/bd.md#sym-bd6687013fe33f8679b39397fca15f8f0cca86d1)
- [L673–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L673-L676) `inline BOOL CSymEngine::IsMiniDumpSupported(void) const` → [`IsMiniDumpSupported`](../../symbols/00.md#sym-008bde491662d4d3280496418964f0a9ed927a80)
- [L678–681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L678-L681) `inline CSymEngine::CScreenShot::CBitmapInfo::CBitmapInfo(void)` → [`CBitmapInfo`](../../symbols/c8.md#sym-c83bae413ff9e09b0326012d9adad271d0444f94)
- [L683–686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L683-L686) `inline CSymEngine::CScreenShot::CBitmapInfo::~CBitmapInfo(void)` → [`~CBitmapInfo`](../../symbols/0d.md#sym-0d041167cbe6bf3a796bce8bb121ad88d32abb85)
- [L688–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L688-L692) `inline void CSymEngine::CScreenShot::CBitmapInfo::Free(void)` → [`Free`](../../symbols/75.md#sym-75f527181b574f84568f33f67adc3b267a6fef9c)
- [L694–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L694-L698) `inline void CSymEngine::CScreenShot::CBitmapInfo::Destroy(void)` → [`Destroy`](../../symbols/57.md#sym-577ef7dc1516f4b3c43ddbe63327a8a039a0edec)
- [L700–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L700-L703) `inline CSymEngine::CScreenShot::~CScreenShot(void)` → [`~CScreenShot`](../../symbols/13.md#sym-135d1739ed01a5af42692445356a3b2bc27aeb4b)
- [L705–709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L705-L709) `inline CSymEngine::CSysErrorInfo::CSysErrorInfo(void)` → [`CSysErrorInfo`](../../symbols/a7.md#sym-a767cb699ba3f0f7d765c9404e9fb44bf991f340)
- [L711–714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L711-L714) `inline CSymEngine::CSysErrorInfo::~CSysErrorInfo(void)` → [`~CSysErrorInfo`](../../symbols/e4.md#sym-e4fd0fb558d552979a6c0ad99c898907ab1a5025)
- [L716–720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L716-L720) `inline void CSymEngine::CSysErrorInfo::FreeData(void)` → [`FreeData`](../../symbols/4a.md#sym-4a2df7b4042e3560d58af21e4afecf3a98699009)
- [L725–728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L725-L728) `inline CSymEngine::CSysErrorInfo::CSysErrorInfo(const CSysErrorInfo& rErrorInfo)` → [`CSysErrorInfo`](../../symbols/a7.md#sym-a767cb699ba3f0f7d765c9404e9fb44bf991f340)
- [L734–738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L734-L738) `inline void CSymEngine::GetReportFileName(PTSTR pszFileName, DWORD dwBufferSize) const` → [`GetReportFileName`](../../symbols/e4.md#sym-e4e1de21540b3307ade6baf4a2984cf86218584c)
- [L746–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L746-L749) `inline BOOL CSymEngine::GetErrorString(CStrStream& rStream)` → [`GetErrorString`](../../symbols/0a.md#sym-0af12959a759bbd4d81af7dd2691c5186d8b3383)
- [L755–758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L755-L758) `inline BOOL CSymEngine::GetErrorString(CUTF8EncStream& rEncStream)` → [`GetErrorString`](../../symbols/0a.md#sym-0af12959a759bbd4d81af7dd2691c5186d8b3383)
- [L768–772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L768-L772) `inline BOOL CSymEngine::GetFirstStackTraceEntry(CNetStackTrace::CNetStackTraceEntry& rEntry)` → [`GetFirstStackTraceEntry`](../../symbols/35.md#sym-359611331c837668241d05ba43528aa07e08405b)
- [L778–782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L778-L782) `inline BOOL CSymEngine::GetNextStackTraceEntry(CNetStackTrace::CNetStackTraceEntry& rEntry)` → [`GetNextStackTraceEntry`](../../symbols/3f.md#sym-3f423c8c85f1e43d6a6c70561d2942c9f04ff95f)
- [L788–792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L788-L792) `inline BOOL CSymEngine::GetFirstNetStackTraceString(CUTF8EncStream& rEncStream)` → [`GetFirstNetStackTraceString`](../../symbols/fc.md#sym-fc7d8062368ee881b3d916aab436c435b57913bc)
- [L798–802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L798-L802) `inline BOOL CSymEngine::GetNextNetStackTraceString(CUTF8EncStream& rEncStream)` → [`GetNextNetStackTraceString`](../../symbols/7d.md#sym-7d9c92a28e3d907c0b4aa2c5daecabe8223c22b7)
- [L807–810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L807-L810) `inline void CSymEngine::GetNetThreadsList(CUTF8EncStream& rEncStream)` → [`GetNetThreadsList`](../../symbols/10.md#sym-1084fc4c2d63e6996a0790dbb37fab7062a74d30)
- [L815–818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L815-L818) `inline void CSymEngine::GetNetThreadsList(CXmlWriter& rXmlWriter)` → [`GetNetThreadsList`](../../symbols/10.md#sym-1084fc4c2d63e6996a0790dbb37fab7062a74d30)
- [L823–826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L823-L826) `inline BOOL CSymEngine::IsNetException(void) const` → [`IsNetException`](../../symbols/02.md#sym-0234f77214885f2d8e2120a891efa5a76aa56125)

### CSymEngine::CStackWalkContext::CStackWalkContext — [L642–645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L642-L645)

`inline CSymEngine::CStackWalkContext::CStackWalkContext(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L644) **call_expression** `ZeroMemory(this, sizeof(*this))`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L644) **sizeof_expression** `sizeof(*this)`

### CSymEngine::ReadProcessMemoryProc64 — [L655–668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L655-L668)

`inline BOOL CALLBACK CSymEngine::ReadProcessMemoryProc64(HANDLE hProcess, DWORD64 pBaseAddress, PVOID pBuffer, DWORD dwSize, PDWORD pdwNumberOfBytesRead)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L659) **call_expression** `GetCurrentProcess()`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L659) **call_expression** `ReadProcessMemory(GetCurrentProcess(), (PVOID)pBaseAddress, pBuffer, dwSize, pdwNumberOfBytesRead)`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L659) **cast_expression** `(PVOID)pBaseAddress`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L659) **return_statement** `return ReadProcessMemory(GetCurrentProcess(), (PVOID)pBaseAddress, pBuffer, dwSize, pdwNumberOfBytesRead);`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L662) **call_expression** `GetCurrentProcess()`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L662) **call_expression** `ReadProcessMemory(GetCurrentProcess(), (PVOID)pBaseAddress, pBuffer, dwSize, &nNumberOfBytesRead)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L662) **cast_expression** `(PVOID)pBaseAddress`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L662) **init_declarator** `bResult = ReadProcessMemory(GetCurrentProcess(), (PVOID)pBaseAddress, pBuffer, dwSize, &nNumberOfBytesRead)`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L663) **assignment_expression** `*pdwNumberOfBytesRead = (DWORD)nNumberOfBytesRead`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L663) **cast_expression** `(DWORD)nNumberOfBytesRead`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L664) **return_statement** `return bResult;`

### CSymEngine::IsMiniDumpSupported — [L673–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L673-L676)

`inline BOOL CSymEngine::IsMiniDumpSupported(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L675) **binary_expression** `FMiniDumpWriteDump != NULL`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L675) **return_statement** `return (FMiniDumpWriteDump != NULL);`

### CSymEngine::CScreenShot::CBitmapInfo::CBitmapInfo — [L678–681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L678-L681)

`inline CSymEngine::CScreenShot::CBitmapInfo::CBitmapInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L680) **call_expression** `ZeroMemory(this, sizeof(*this))`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L680) **sizeof_expression** `sizeof(*this)`

### CSymEngine::CScreenShot::CBitmapInfo::~CBitmapInfo — [L683–686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L683-L686)

`inline CSymEngine::CScreenShot::CBitmapInfo::~CBitmapInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L685) **call_expression** `Destroy()`

### CSymEngine::CScreenShot::CBitmapInfo::Free — [L688–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L688-L692)

`inline void CSymEngine::CScreenShot::CBitmapInfo::Free(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L690) **call_expression** `Destroy()`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L691) **call_expression** `ZeroMemory(this, sizeof(*this))`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L691) **sizeof_expression** `sizeof(*this)`

### CSymEngine::CScreenShot::CBitmapInfo::Destroy — [L694–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L694-L698)

`inline void CSymEngine::CScreenShot::CBitmapInfo::Destroy(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L696) **delete_expression** `delete[] (PBYTE)m_pBitsArray`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L697) **delete_expression** `delete[] (PBYTE)m_pBmpInfo`

### CSymEngine::CScreenShot::~CScreenShot — [L700–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L700-L703)

`inline CSymEngine::CScreenShot::~CScreenShot(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L702) **delete_expression** `delete[] m_arrBitmaps`

### CSymEngine::CSysErrorInfo::CSysErrorInfo — [L705–709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L705-L709)

`inline CSymEngine::CSysErrorInfo::CSysErrorInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L707) **assignment_expression** `*m_szErrorCode = _T("<string>")`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L707) **call_expression** `_T("<string>")`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L708) **assignment_expression** `m_pszMessageBuffer = NULL`

### CSymEngine::CSysErrorInfo::~CSysErrorInfo — [L711–714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L711-L714)

`inline CSymEngine::CSysErrorInfo::~CSysErrorInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L713) **call_expression** `FreeData()`

### CSymEngine::CSysErrorInfo::FreeData — [L716–720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L716-L720)

`inline void CSymEngine::CSysErrorInfo::FreeData(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L718) **if_statement** `if (m_pszMessageBuffer)`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L719) **call_expression** `LocalFree(m_pszMessageBuffer)`

### CSymEngine::CSysErrorInfo::CSysErrorInfo — [L725–728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L725-L728)

`inline CSymEngine::CSysErrorInfo::CSysErrorInfo(const CSysErrorInfo& rErrorInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L727) **call_expression** `CopyData(rErrorInfo)`

### CSymEngine::GetReportFileName — [L734–738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L734-L738)

`inline void CSymEngine::GetReportFileName(PTSTR pszFileName, DWORD dwBufferSize) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L736) **call_expression** `GetReportFileExtension()`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L736) **init_declarator** `pszReportExtension = GetReportFileExtension()`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L737) **call_expression** `GetReportFileName(pszReportExtension, pszFileName, dwBufferSize)`

### CSymEngine::GetErrorString — [L746–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L746-L749)

`inline BOOL CSymEngine::GetErrorString(CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L748) **call_expression** `GetWin32ErrorString(rStream)`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L748) **return_statement** `return GetWin32ErrorString(rStream);`

### CSymEngine::GetErrorString — [L755–758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L755-L758)

`inline BOOL CSymEngine::GetErrorString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L757) **call_expression** `GetWin32ErrorString(rEncStream)`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L757) **return_statement** `return GetWin32ErrorString(rEncStream);`

### CSymEngine::GetFirstStackTraceEntry — [L768–772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L768-L772)

`inline BOOL CSymEngine::GetFirstStackTraceEntry(CNetStackTrace::CNetStackTraceEntry& rEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L770) **binary_expression** `m_pNetStackTrace != NULL`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L770) **call_expression** `_ASSERTE(m_pNetStackTrace != NULL)`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L771) **binary_expression** `m_pNetStackTrace != NULL`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L771) **call_expression** `m_pNetStackTrace->GetFirstStackTraceEntry(rEntry)`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L771) **conditional_expression** `m_pNetStackTrace != NULL ? m_pNetStackTrace->GetFirstStackTraceEntry(rEntry) : FALSE`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L771) **return_statement** `return (m_pNetStackTrace != NULL ? m_pNetStackTrace->GetFirstStackTraceEntry(rEntry) : FALSE);`

### CSymEngine::GetNextStackTraceEntry — [L778–782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L778-L782)

`inline BOOL CSymEngine::GetNextStackTraceEntry(CNetStackTrace::CNetStackTraceEntry& rEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L780) **binary_expression** `m_pNetStackTrace != NULL`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L780) **call_expression** `_ASSERTE(m_pNetStackTrace != NULL)`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L781) **binary_expression** `m_pNetStackTrace != NULL`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L781) **call_expression** `m_pNetStackTrace->GetNextStackTraceEntry(rEntry)`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L781) **conditional_expression** `m_pNetStackTrace != NULL ? m_pNetStackTrace->GetNextStackTraceEntry(rEntry) : FALSE`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L781) **return_statement** `return (m_pNetStackTrace != NULL ? m_pNetStackTrace->GetNextStackTraceEntry(rEntry) : FALSE);`

### CSymEngine::GetFirstNetStackTraceString — [L788–792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L788-L792)

`inline BOOL CSymEngine::GetFirstNetStackTraceString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L790) **binary_expression** `m_pNetStackTrace != NULL`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L790) **call_expression** `_ASSERTE(m_pNetStackTrace != NULL)`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L791) **binary_expression** `m_pNetStackTrace != NULL`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L791) **call_expression** `m_pNetStackTrace->GetFirstStackTraceString(rEncStream)`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L791) **conditional_expression** `m_pNetStackTrace != NULL ? m_pNetStackTrace->GetFirstStackTraceString(rEncStream) : FALSE`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L791) **return_statement** `return (m_pNetStackTrace != NULL ? m_pNetStackTrace->GetFirstStackTraceString(rEncStream) : FALSE);`

### CSymEngine::GetNextNetStackTraceString — [L798–802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L798-L802)

`inline BOOL CSymEngine::GetNextNetStackTraceString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L800) **binary_expression** `m_pNetStackTrace != NULL`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L800) **call_expression** `_ASSERTE(m_pNetStackTrace != NULL)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L801) **binary_expression** `m_pNetStackTrace != NULL`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L801) **call_expression** `m_pNetStackTrace->GetNextStackTraceString(rEncStream)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L801) **conditional_expression** `m_pNetStackTrace != NULL ? m_pNetStackTrace->GetNextStackTraceString(rEncStream) : FALSE`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L801) **return_statement** `return (m_pNetStackTrace != NULL ? m_pNetStackTrace->GetNextStackTraceString(rEncStream) : FALSE);`

### CSymEngine::GetNetThreadsList — [L807–810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L807-L810)

`inline void CSymEngine::GetNetThreadsList(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSymEngine::GetNetThreadsList — [L815–818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L815-L818)

`inline void CSymEngine::GetNetThreadsList(CXmlWriter& rXmlWriter)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSymEngine::IsNetException — [L823–826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L823-L826)

`inline BOOL CSymEngine::IsNetException(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L825) **binary_expression** `NetThunks::IsNetException() && m_pNetStackTrace != NULL`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L825) **binary_expression** `m_pNetStackTrace != NULL`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L825) **call_expression** `NetThunks::IsNetException()`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L825) **return_statement** `return (NetThunks::IsNetException() && m_pNetStackTrace != NULL);`

## Global, member initializer and inline expression evidence
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L453) **binary_expression** `Exception^`

## Call-name cross-reference candidates
- [`CopyData`](../../symbols/cb.md#sym-cbd3515637da2a89b9b5808f5dbd9ab00e3bbb4d): [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L727)
- [`Destroy`](../../symbols/57.md#sym-577ef7dc1516f4b3c43ddbe63327a8a039a0edec): [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L685), [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L690)
- [`FreeData`](../../symbols/4a.md#sym-4a2df7b4042e3560d58af21e4afecf3a98699009): [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L713)
- [`GetCurrentProcess`](../../symbols/b4.md#sym-b4de6817d3b22d785568d6480b613c4b2520729a): [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L659), [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L662)
- [`GetFirstStackTraceEntry`](../../symbols/35.md#sym-359611331c837668241d05ba43528aa07e08405b): [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L771)
- [`GetFirstStackTraceString`](../../symbols/fd.md#sym-fdc8c8790fbf45d95d4e0f74b4f3c4942e5e5fe1): [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L791)
- [`GetNextStackTraceEntry`](../../symbols/3f.md#sym-3f423c8c85f1e43d6a6c70561d2942c9f04ff95f): [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L781)
- [`GetNextStackTraceString`](../../symbols/67.md#sym-67fc72eee86953f887a3c41b22c704bbb110ace5): [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L801)
- [`GetReportFileExtension`](../../symbols/54.md#sym-546fc39f21ed0c2b6eeddfb2f623093211ad3271): [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L736)
- [`GetReportFileName`](../../symbols/e4.md#sym-e4e1de21540b3307ade6baf4a2984cf86218584c): [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L737)
- [`GetWin32ErrorString`](../../symbols/16.md#sym-16b68f3eedb6c2aed9e81b312adb118fd84e3256): [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L748), [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L757)
- [`IsNetException`](../../symbols/02.md#sym-0234f77214885f2d8e2120a891efa5a76aa56125): [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L825)
- [`LocalFree`](../../symbols/02.md#sym-0257357997415ab49cdad03aeece93c10f8129d7): [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L719)
- [`ReadProcessMemory`](../../symbols/41.md#sym-41cc320dac91553ce7ff8661771470955fddae23): [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L659), [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L662)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L644), [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L680), [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L691)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L770), [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L780), [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L790), [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L800)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L707)

## Lexical fallback (review macro or parser coverage)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L30) `typedef DWORD (WINAPI *PFSymGetOptions)(VOID);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L32) `typedef DWORD (WINAPI *PFSymSetOptions)(DWORD SymOptions);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L34) `typedef BOOL (WINAPI *PFSymInitialize)(HANDLE hProcess, PSTR UserSearchPath, BOOL fInvadeProcess);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L36) `typedef BOOL (WINAPI *PFSymCleanup)(HANDLE hProcess);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L38) `typedef DWORD64 (WINAPI *PFSymGetModuleBase64)(HANDLE hProcess, DWORD64 dwAddr);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L40) `typedef BOOL (WINAPI *PFSymFromAddr)(HANDLE hProcess, DWORD64 dwAddr, PDWORD64 pdwDisplacement, PSYMBOL_INFO Symbol);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L42) `typedef BOOL (WINAPI *PFSymGetLineFromAddr64)(HANDLE hProcess, DWORD64 dwAddr, PDWORD pdwDisplacement, PIMAGEHLP_LINE64 Line);`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L44) `typedef BOOL (WINAPI *PFStackWalk64)(DWORD dwMachineType, HANDLE hProcess, HANDLE hThread, LPSTACKFRAME64 StackFrame, PVOID ContextRecord, PREAD_PROCESS_MEMORY_ROUTINE64 ReadMemoryRoutine, PFUNCTION_TABLE_ACCESS_ROUTINE64 FunctionTableAccessRoutine, PGET_MODULE_BASE_ROUTINE64 GetModuleBaseRoutine, PTRANSLATE_ADDRESS_ROUTINE64 TranslateAddress);`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L46) `typedef PVOID (WINAPI *PFSymFunctionTableAccess64)(HANDLE hProcess, DWORD64 AddrBase);`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L48) `typedef BOOL (WINAPI *PFMiniDumpWriteDump)(HANDLE hProcess, DWORD ProcessId, HANDLE hFile, MINIDUMP_TYPE DumpType, CONST PMINIDUMP_EXCEPTION_INFORMATION ExceptionParam, CONST PMINIDUMP_USER_STREAM_INFORMATION UserEncoderParam, CONST PMINIDUMP_CALLBACK_INFORMATION CallbackParam);`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L50) `typedef HANDLE (WINAPI *PFOpenThread)(DWORD dwDesiredAccess, BOOL bInheritHandle, DWORD dwThreadId);`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L114) `CBitmapInfo* m_arrBitmaps;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L401) `CNetStackTrace* m_pNetStackTrace;`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L438) `static void InitStackFrame(LPSTACKFRAME64 pStackFrame, const CONTEXT* pContext);`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L474) `void GetWin32ThreadsList(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess);`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L476) `void GetWin32ThreadsList(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess);`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L484) `void GetModuleList(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess, CEnumProcess::CProcessEntry& rProcEntry);`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L486) `void GetModuleList(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess, CEnumProcess::CProcessEntry& rProcEntry);`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L494) `void GetProcessList(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess);`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L496) `void GetProcessList(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess);`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L514) `BOOL GetFirstWin32StackTraceString(CUTF8EncStream& rEncStream, HANDLE hThread = NULL);`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L560) `void GetErrorLog(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess);`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L562) `void GetErrorLog(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess);`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L581) `BOOL WriteReport(PCTSTR pszFileName, CEnumProcess* pEnumProcess);`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L585) `BOOL WriteReportArchive(PCTSTR pszArchiveFileName, CEnumProcess* pEnumProcess);`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L589) `BOOL WriteReportFiles(PCTSTR pszFolderName, CEnumProcess* pEnumProcess);`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L591) `BOOL WriteLog(PCTSTR pszFileName, CEnumProcess* pEnumProcess);`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L605) `BOOL GetFirstStackTraceEntry(CStackTraceEntry& rEntry, HANDLE hThread = NULL);`

## Parser issue locations
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L30) ERROR
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L32) ERROR
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L34) ERROR
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L36) ERROR
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L38) ERROR
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L40) ERROR
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L42) ERROR
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L44) ERROR
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L46) ERROR
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L48) ERROR
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L50) ERROR
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L430) ERROR
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L453) identifier
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L655) ERROR
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L696) ERROR
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h#L697) ERROR
