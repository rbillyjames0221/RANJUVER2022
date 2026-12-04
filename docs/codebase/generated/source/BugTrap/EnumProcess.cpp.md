# RanSource/BugTrap/EnumProcess.cpp

Source: [RanSource/BugTrap/EnumProcess.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp)

- Encoding: `utf-8-sig`; lines: 647
- Parsed function definitions: 16; syntax errors: 4
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L18) `EnumProcess.h` — relative-exact: [RanSource/BugTrap/EnumProcess.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.h)

## Types, fields, declarations, enumerators and macros
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L21-L22) **preproc_def** `#define new DEBUG_NEW`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L25) **declaration** `static const TCHAR szNAError[] = _T("<string>");`
- [L28–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L28-L34) **struct_specifier** `CEnum16Param`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L31) **field_declaration** `CEnumProcess* _this;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L33) **field_declaration** `DWORD dwProcessID;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L80) **declaration** `OSVERSIONINFO osvi;`

## Conditional compilation and directives
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L20) `#ifdef _DEBUG`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L21) `#define new DEBUG_NEW`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L22) `#endif`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L42) `#ifdef READ_IMAGEHEADER`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L45) `#endif`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L57) `#ifdef USE_VDMDBG`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L59) `#endif`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L74) `#ifdef _UNICODE`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L76) `#else`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L78) `#endif`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L104) `#ifdef _UNICODE`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L109) `#else`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L114) `#endif`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L117) `#ifdef USE_VDMDBG`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L126) `#endif`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L148) `#ifdef USE_VDMDBG`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L156) `#endif`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L164) `#ifdef USE_VDMDBG`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L167) `#endif`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L177) `#ifdef USE_VDMDBG`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L180) `#endif`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L205) `#ifdef USE_VDMDBG`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L207) `#endif`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L217) `#ifdef USE_VDMDBG`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L219) `#endif`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L304) `#ifdef USE_VDMDBG`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L312) `#endif`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L332) `#ifdef USE_VDMDBG`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L350) `#endif`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L378) `#ifdef READ_IMAGEHEADER`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L380) `#endif`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L439) `#ifdef READ_IMAGEHEADER`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L441) `#endif`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L568) `#ifdef READ_IMAGEHEADER`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L570) `#endif`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L577) `#ifdef READ_IMAGEHEADER`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L617) `#endif`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L619) `#ifdef USE_VDMDBG`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L637) `#ifdef _UNICODE`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L639) `#else`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L641) `#endif`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L647) `#endif`

## Function list
- [L37–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L37-L46) `CEnumProcess::CModuleEntry::CModuleEntry(void)` → [`CModuleEntry`](../../symbols/7f.md#sym-7f207106a5a085b6ebcbfbfd700a96ba45564a02)
- [L48–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L48-L53) `CEnumProcess::CProcessEntry::CProcessEntry(void)` → [`CProcessEntry`](../../symbols/4b.md#sym-4b0e137b8aba9f4533b04d2bf174bff7683b6e59)
- [L170–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L170-L181) `CEnumProcess::~CEnumProcess(void)` → [`~CEnumProcess`](../../symbols/81.md#sym-81c9f4a07beda63b68cbbda003e66f91ce0449fd)
- [L183–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L183-L209) `void CEnumProcess::Close(void)` → [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a)
- [L214–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L214-L221) `void CEnumProcess::SetMethod(DWORD dwMethod)` → [`SetMethod`](../../symbols/6f.md#sym-6fb2b6aacae9065b5205c4be66c2fe8a129ee55e)
- [L227–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L227-L238) `BOOL CEnumProcess::GetCurrentProcess(CProcessEntry& rEntry)` → [`GetCurrentProcess`](../../symbols/b4.md#sym-b4de6817d3b22d785568d6480b613c4b2520729a)
- [L244–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L244-L293) `BOOL CEnumProcess::GetProcessFirst(CEnumProcess::CProcessEntry& rEntry)` → [`GetProcessFirst`](../../symbols/f2.md#sym-f288ab7fd57c174cac3a7418843ba5f973f6a5f9)
- [L299–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L299-L353) `BOOL CEnumProcess::GetProcessNext(CEnumProcess::CProcessEntry& rEntry)` → [`GetProcessNext`](../../symbols/24.md#sym-244b6dd061b2c5995c14fb5de8053bc135400fdd)
- [L360–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L360-L419) `BOOL CEnumProcess::GetModuleFirst(DWORD dwProcessID, CEnumProcess::CModuleEntry& rEntry)` → [`GetModuleFirst`](../../symbols/92.md#sym-92ed597b8541592a4cdd3a6f49adb0dd5848559e)
- [L426–451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L426-L451) `BOOL CEnumProcess::GetModuleNext(DWORD dwProcessID, CEnumProcess::CModuleEntry& rEntry)` → [`GetModuleNext`](../../symbols/2d.md#sym-2dbba1661d087b6effd71b3a71938ff150161e44)
- [L458–487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L458-L487) `BOOL CEnumProcess::GetThreadFirst(DWORD dwProcessID, CEnumProcess::CThreadEntry& rEntry)` → [`GetThreadFirst`](../../symbols/60.md#sym-606110311353d257b56e8a7e47ac363061b9db6e)
- [L494–516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L494-L516) `BOOL CEnumProcess::GetThreadNext(DWORD dwProcessID, CEnumProcess::CThreadEntry& rEntry)` → [`GetThreadNext`](../../symbols/c4.md#sym-c41a4715458bd26f00aee2d659f779ffacfb4bdb)
- [L523–551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L523-L551) `BOOL CEnumProcess::FillPStructPSAPI(DWORD dwProcessID, CEnumProcess::CProcessEntry& rEntry)` → [`FillPStructPSAPI`](../../symbols/32.md#sym-32e2761515f7e9df80b88e526ac7940058e9cc5e)
- [L559–575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L559-L575) `BOOL CEnumProcess::FillMStructPSAPI(DWORD dwProcessID, HMODULE hModule, CEnumProcess::CModuleEntry& rEntry)` → [`FillMStructPSAPI`](../../symbols/b8.md#sym-b8989eaaec3ae10e946ac4eeb1d05f773305caa8)
- [L586–615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L586-L615) `BOOL CEnumProcess::GetPreferredModuleLocation(DWORD dwProcessID, PVOID pModBase, PVOID& pPreferredBase, DWORD& dwPreferredSize)` → [`GetPreferredModuleLocation`](../../symbols/30.md#sym-30913d56078b9bdb5cae1063fb041efa8f8230f3)
- [L630–645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L630-L645) `BOOL CALLBACK CEnumProcess::Enum16Proc(DWORD dwThreadId, WORD hModule16, WORD hTask16, PSZ pszModuleName, PSZ pszProcessName, LPARAM lpUserDefined)` → [`Enum16Proc`](../../symbols/01.md#sym-012443f1aafcdfc82c01c939c9ebdfe6808191ec)

### CEnumProcess::CModuleEntry::CModuleEntry — [L37–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L37-L46)

`CEnumProcess::CModuleEntry::CModuleEntry(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L39) **assignment_expression** `*m_szModuleName = _T("<string>")`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L39) **call_expression** `_T("<string>")`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L40) **assignment_expression** `m_pLoadBase = NULL`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L41) **assignment_expression** `m_dwModuleSize = 0`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L43) **assignment_expression** `m_pPreferredBase = NULL`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L44) **assignment_expression** `m_dwPreferredSize = 0`

### CEnumProcess::CProcessEntry::CProcessEntry — [L48–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L48-L53)

`CEnumProcess::CProcessEntry::CProcessEntry(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L50) **assignment_expression** `m_dwProcessID = 0`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L51) **assignment_expression** `m_hTask16 = 0`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L52) **assignment_expression** `*m_szProcessName = _T("<string>")`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L52) **call_expression** `_T("<string>")`

### CEnumProcess::~CEnumProcess — [L170–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L170-L181)

`CEnumProcess::~CEnumProcess(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L172) **call_expression** `Close()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L174) **if_statement** `if (m_hPsApiDll)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L175) **call_expression** `FreeLibrary(m_hPsApiDll)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L178) **if_statement** `if (m_hVmDbgDll)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L179) **call_expression** `FreeLibrary(m_hVmDbgDll)`

### CEnumProcess::Close — [L183–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L183-L209)

`void CEnumProcess::Close(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L185) **if_statement** `if (m_hKernelDll)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L187) **binary_expression** `m_hThreadSnap != INVALID_HANDLE_VALUE`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L187) **if_statement** `if (m_hThreadSnap != INVALID_HANDLE_VALUE)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L189) **call_expression** `CloseHandle(m_hThreadSnap)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L190) **assignment_expression** `m_hThreadSnap = INVALID_HANDLE_VALUE`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L192) **binary_expression** `m_hModuleSnap != INVALID_HANDLE_VALUE`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L192) **if_statement** `if (m_hModuleSnap != INVALID_HANDLE_VALUE)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L194) **call_expression** `CloseHandle(m_hModuleSnap)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L195) **assignment_expression** `m_hModuleSnap = INVALID_HANDLE_VALUE`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L197) **binary_expression** `m_hProcessSnap != INVALID_HANDLE_VALUE`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L197) **if_statement** `if (m_hProcessSnap != INVALID_HANDLE_VALUE)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L199) **call_expression** `CloseHandle(m_hProcessSnap)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L200) **assignment_expression** `m_hProcessSnap = INVALID_HANDLE_VALUE`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L204) **call_expression** `m_arrModules.DeleteAll(true)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L206) **call_expression** `m_arrProcesses16.DeleteAll(true)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L208) **call_expression** `m_arrProcesses.DeleteAll(true)`

### CEnumProcess::SetMethod — [L214–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L214-L221)

`void CEnumProcess::SetMethod(DWORD dwMethod)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L216) **binary_expression** `(m_dwAvailMethods & dwMethod) == dwMethod`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L216) **binary_expression** `m_dwAvailMethods & dwMethod`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L216) **if_statement** `if ((m_dwAvailMethods & dwMethod) == dwMethod)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L218) **binary_expression** `dwMethod != EM_PROC16`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L218) **if_statement** `if (dwMethod != EM_PROC16)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L220) **assignment_expression** `m_dwMethod = dwMethod`

### CEnumProcess::GetCurrentProcess — [L227–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L227-L238)

`BOOL CEnumProcess::GetCurrentProcess(CProcessEntry& rEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L229) **call_expression** `m_arrProcesses.DeleteAll()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L230) **assignment_expression** `m_dwCurrentProcess = 0`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L231) **assignment_expression** `rEntry.m_hTask16 = NULL`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L232) **assignment_expression** `rEntry.m_dwProcessID = GetCurrentProcessId()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L232) **call_expression** `GetCurrentProcessId()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L233) **call_expression** `GetModuleFileName(NULL, rEntry.m_szProcessName, countof(rEntry.m_szProcessName))`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L233) **call_expression** `countof(rEntry.m_szProcessName)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L234) **call_expression** `PathFindFileName(rEntry.m_szProcessName)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L234) **init_declarator** `pszProcessName = PathFindFileName(rEntry.m_szProcessName)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L235) **call_expression** `_tcslen(pszProcessName)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L235) **init_declarator** `nProcessName = _tcslen(pszProcessName)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L236) **binary_expression** `(nProcessName + 1) * sizeof(TCHAR)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L236) **binary_expression** `nProcessName + 1`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L236) **call_expression** `MoveMemory(rEntry.m_szProcessName, pszProcessName, (nProcessName + 1) * sizeof(TCHAR))`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L236) **sizeof_expression** `sizeof(TCHAR)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L237) **return_statement** `return TRUE;`

### CEnumProcess::GetProcessFirst — [L244–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L244-L293)

`BOOL CEnumProcess::GetProcessFirst(CEnumProcess::CProcessEntry& rEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L246) **binary_expression** `m_dwMethod == EM_NONE`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L246) **if_statement** `if (m_dwMethod == EM_NONE)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L247) **return_statement** `return FALSE;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L248) **binary_expression** `m_dwMethod & EM_TOOLHELP`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L248) **if_statement** `if (m_dwMethod & EM_TOOLHELP)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L251) **binary_expression** `m_hProcessSnap != INVALID_HANDLE_VALUE`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L251) **if_statement** `if (m_hProcessSnap != INVALID_HANDLE_VALUE)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L252) **call_expression** `CloseHandle(m_hProcessSnap)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L253) **assignment_expression** `m_hProcessSnap = FCreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L253) **call_expression** `FCreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L254) **binary_expression** `m_hProcessSnap == INVALID_HANDLE_VALUE`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L254) **if_statement** `if (m_hProcessSnap == INVALID_HANDLE_VALUE)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L255) **return_statement** `return FALSE;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L256) **assignment_expression** `m_pe.dwSize = sizeof(m_pe)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L256) **sizeof_expression** `sizeof(m_pe)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L257) **call_expression** `FProcess32First(m_hProcessSnap, &m_pe)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L257) **if_statement** `if (! FProcess32First(m_hProcessSnap, &m_pe))`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L257) **unary_expression** `! FProcess32First(m_hProcessSnap, &m_pe)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L258) **return_statement** `return FALSE;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L259) **assignment_expression** `rEntry.m_dwProcessID = m_pe.th32ProcessID`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L260) **call_expression** `_tcscpy_s(rEntry.m_szProcessName, countof(rEntry.m_szProcessName), m_pe.szExeFile)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L260) **call_expression** `countof(rEntry.m_szProcessName)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L261) **return_statement** `return TRUE;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L268) **call_expression** `m_arrProcesses.GetSize()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L268) **cast_expression** `(DWORD)m_arrProcesses.GetSize()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L268) **init_declarator** `dwArraySize = (DWORD)m_arrProcesses.GetSize()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L269) **call_expression** `m_arrProcesses.SetCount(dwArraySize)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L271) **for_statement** `for (;;)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L273) **assignment_expression** `cbNeeded = 0`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L274) **assignment_expression** `dwArraySize = (DWORD)m_arrProcesses.GetCount()`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L274) **call_expression** `m_arrProcesses.GetCount()`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L274) **cast_expression** `(DWORD)m_arrProcesses.GetCount()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L275) **binary_expression** `dwArraySize * sizeof(DWORD)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L275) **init_declarator** `dwBufferSize = dwArraySize * sizeof(DWORD)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L275) **sizeof_expression** `sizeof(DWORD)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L276) **assignment_expression** `bResult = FEnumProcesses(m_arrProcesses, dwBufferSize, &cbNeeded)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L276) **call_expression** `FEnumProcesses(m_arrProcesses, dwBufferSize, &cbNeeded)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L279) **binary_expression** `cbNeeded <= dwBufferSize`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L279) **if_statement** `if (cbNeeded <= dwBufferSize)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L280) **break_statement** `break;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L282) **binary_expression** `dwArraySize + dwArraySize`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L282) **call_expression** `m_arrProcesses.SetCount(dwArraySize + dwArraySize)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L283) **binary_expression** `dwArraySize == (DWORD)m_arrProcesses.GetCount()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L283) **call_expression** `m_arrProcesses.GetCount()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L283) **cast_expression** `(DWORD)m_arrProcesses.GetCount()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L283) **if_statement** `if (dwArraySize == (DWORD)m_arrProcesses.GetCount())`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L284) **break_statement** `break;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L287) **assignment_expression** `m_dwCurrentProcess = 0`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L288) **if_statement** `if (! bResult)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L288) **unary_expression** `! bResult`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L289) **return_statement** `return FALSE;`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L290) **binary_expression** `cbNeeded / sizeof(DWORD)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L290) **call_expression** `m_arrProcesses.SetCount(cbNeeded / sizeof(DWORD))`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L290) **sizeof_expression** `sizeof(DWORD)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L291) **call_expression** `FillPStructPSAPI(m_arrProcesses[(size_t)(m_dwCurrentProcess++)], rEntry)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L291) **cast_expression** `(size_t)(m_dwCurrentProcess++)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L291) **return_statement** `return FillPStructPSAPI(m_arrProcesses[(size_t)(m_dwCurrentProcess++)], rEntry);`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L291) **update_expression** `m_dwCurrentProcess++`

### CEnumProcess::GetProcessNext — [L299–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L299-L353)

`BOOL CEnumProcess::GetProcessNext(CEnumProcess::CProcessEntry& rEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L301) **binary_expression** `m_dwMethod == EM_NONE`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L301) **if_statement** `if (m_dwMethod == EM_NONE)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L302) **return_statement** `return FALSE;`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L306) **binary_expression** `m_dwCurrentProcess16 < m_arrProcesses16.GetCount()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L306) **call_expression** `m_arrProcesses16.GetCount()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L306) **if_statement** `if (m_dwCurrentProcess16 < m_arrProcesses16.GetCount())`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L308) **assignment_expression** `rEntry = m_arrProcesses16[m_dwCurrentProcess16++]`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L308) **update_expression** `m_dwCurrentProcess16++`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L309) **return_statement** `return TRUE;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L311) **assignment_expression** `rEntry.m_hTask16 = 0`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L314) **binary_expression** `m_dwMethod & EM_TOOLHELP`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L314) **if_statement** `if (m_dwMethod & EM_TOOLHELP)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L317) **assignment_expression** `m_pe.dwSize = sizeof(m_pe)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L317) **sizeof_expression** `sizeof(m_pe)`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L318) **call_expression** `FProcess32Next(m_hProcessSnap, &m_pe)`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L318) **if_statement** `if (! FProcess32Next(m_hProcessSnap, &m_pe))`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L318) **unary_expression** `! FProcess32Next(m_hProcessSnap, &m_pe)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L319) **return_statement** `return FALSE;`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L320) **assignment_expression** `rEntry.m_dwProcessID = m_pe.th32ProcessID`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L321) **call_expression** `_tcscpy_s(rEntry.m_szProcessName, countof(rEntry.m_szProcessName), m_pe.szExeFile)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L321) **call_expression** `countof(rEntry.m_szProcessName)`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L326) **binary_expression** `m_dwCurrentProcess >= (DWORD)m_arrProcesses.GetCount()`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L326) **call_expression** `m_arrProcesses.GetCount()`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L326) **cast_expression** `(DWORD)m_arrProcesses.GetCount()`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L326) **if_statement** `if (m_dwCurrentProcess >= (DWORD)m_arrProcesses.GetCount())`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L327) **return_statement** `return FALSE;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L328) **call_expression** `FillPStructPSAPI(m_arrProcesses[(size_t)(m_dwCurrentProcess++)], rEntry)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L328) **cast_expression** `(size_t)(m_dwCurrentProcess++)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L328) **if_statement** `if (! FillPStructPSAPI(m_arrProcesses[(size_t)(m_dwCurrentProcess++)], rEntry))`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L328) **unary_expression** `! FillPStructPSAPI(m_arrProcesses[(size_t)(m_dwCurrentProcess++)], rEntry)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L328) **update_expression** `m_dwCurrentProcess++`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L329) **return_statement** `return FALSE;`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L334) **binary_expression** `EM_PROC16 & m_dwMethod`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L334) **if_statement** `if (EM_PROC16 & m_dwMethod)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L337) **call_expression** `_T("<string>")`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L337) **init_declarator** `szNTVDM[] = _T("<string>")`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L338) **binary_expression** `countof(szNTVDM) - 1`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L338) **call_expression** `countof(szNTVDM)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L338) **init_declarator** `dwNTVDMLen = countof(szNTVDM) - 1`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L339) **call_expression** `_tcslen(rEntry.m_szProcessName)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L339) **init_declarator** `dwProcessName = _tcslen(rEntry.m_szProcessName)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L340) **binary_expression** `dwProcessName >= dwNTVDMLen`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L340) **if_statement** `if (dwProcessName >= dwNTVDMLen && ! _tcsicmp(rEntry.m_szProcessName + (dwProcessName - dwNTVDMLen), szNTVDM))`
- [L340–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L340-L341) **binary_expression** `dwProcessName >= dwNTVDMLen && ! _tcsicmp(rEntry.m_szProcessName + (dwProcessName - dwNTVDMLen), szNTVDM)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L341) **binary_expression** `dwProcessName - dwNTVDMLen`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L341) **binary_expression** `rEntry.m_szProcessName + (dwProcessName - dwNTVDMLen)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L341) **call_expression** `_tcsicmp(rEntry.m_szProcessName + (dwProcessName - dwNTVDMLen), szNTVDM)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L341) **unary_expression** `! _tcsicmp(rEntry.m_szProcessName + (dwProcessName - dwNTVDMLen), szNTVDM)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L343) **call_expression** `m_arrProcesses16.DeleteAll()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L345) **assignment_expression** `param._this = this`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L346) **assignment_expression** `param.dwProcessID = rEntry.m_dwProcessID`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L347) **binary_expression** `(LPARAM)&param`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L347) **call_expression** `FVDMEnumTaskWOWEx(rEntry.m_dwProcessID, (TASKENUMPROCEX)Enum16Proc, (LPARAM)&param)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L347) **cast_expression** `(TASKENUMPROCEX)Enum16Proc`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L352) **return_statement** `return TRUE;`

### CEnumProcess::GetModuleFirst — [L360–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L360-L419)

`BOOL CEnumProcess::GetModuleFirst(DWORD dwProcessID, CEnumProcess::CModuleEntry& rEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L362) **binary_expression** `m_dwMethod == EM_NONE`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L362) **if_statement** `if (m_dwMethod == EM_NONE)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L363) **return_statement** `return FALSE;`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L364) **binary_expression** `m_dwMethod & EM_TOOLHELP`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L364) **if_statement** `if (m_dwMethod & EM_TOOLHELP)`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L367) **binary_expression** `m_hModuleSnap != INVALID_HANDLE_VALUE`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L367) **if_statement** `if (m_hModuleSnap != INVALID_HANDLE_VALUE)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L368) **call_expression** `CloseHandle(m_hModuleSnap)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L369) **assignment_expression** `m_hModuleSnap = FCreateToolhelp32Snapshot(TH32CS_SNAPMODULE, dwProcessID)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L369) **call_expression** `FCreateToolhelp32Snapshot(TH32CS_SNAPMODULE, dwProcessID)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L370) **binary_expression** `m_hModuleSnap == INVALID_HANDLE_VALUE`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L370) **if_statement** `if (m_hModuleSnap == INVALID_HANDLE_VALUE)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L371) **return_statement** `return FALSE;`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L372) **assignment_expression** `m_me.dwSize = sizeof(m_me)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L372) **sizeof_expression** `sizeof(m_me)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L373) **call_expression** `FModule32First(m_hModuleSnap, &m_me)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L373) **if_statement** `if(! FModule32First(m_hModuleSnap, &m_me))`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L373) **unary_expression** `! FModule32First(m_hModuleSnap, &m_me)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L374) **return_statement** `return FALSE;`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L375) **call_expression** `_tcscpy_s(rEntry.m_szModuleName, countof(rEntry.m_szModuleName), m_me.szExePath)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L375) **call_expression** `countof(rEntry.m_szModuleName)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L376) **assignment_expression** `rEntry.m_pLoadBase = m_me.modBaseAddr`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L377) **assignment_expression** `rEntry.m_dwModuleSize = m_me.modBaseSize`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L379) **call_expression** `GetPreferredModuleLocation(dwProcessID, m_me.modBaseAddr, rEntry.m_pPreferredBase, rEntry.m_dwPreferredSize)`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L381) **return_statement** `return TRUE;`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L386) **binary_expression** `PROCESS_QUERY_INFORMATION \| PROCESS_VM_READ`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L386) **call_expression** `OpenProcess(PROCESS_QUERY_INFORMATION \| PROCESS_VM_READ, FALSE, dwProcessID)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L386) **init_declarator** `hProcess = OpenProcess(PROCESS_QUERY_INFORMATION \| PROCESS_VM_READ, FALSE, dwProcessID)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L387) **binary_expression** `hProcess != NULL`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L387) **if_statement** `if (hProcess != NULL)`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L391) **call_expression** `m_arrModules.GetSize()`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L391) **cast_expression** `(DWORD)m_arrModules.GetSize()`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L391) **init_declarator** `dwArraySize = (DWORD)m_arrModules.GetSize()`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L392) **call_expression** `m_arrModules.SetCount(dwArraySize)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L394) **for_statement** `for (;;)`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L396) **assignment_expression** `cbNeeded = 0`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L397) **assignment_expression** `dwArraySize = (DWORD)m_arrModules.GetCount()`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L397) **call_expression** `m_arrModules.GetCount()`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L397) **cast_expression** `(DWORD)m_arrModules.GetCount()`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L398) **binary_expression** `dwArraySize * sizeof(HMODULE)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L398) **init_declarator** `dwBufferSize = dwArraySize * sizeof(HMODULE)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L398) **sizeof_expression** `sizeof(HMODULE)`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L399) **assignment_expression** `bResult = FEnumProcessModules(hProcess, m_arrModules, dwBufferSize, &cbNeeded)`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L399) **call_expression** `FEnumProcessModules(hProcess, m_arrModules, dwBufferSize, &cbNeeded)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L402) **binary_expression** `cbNeeded <= dwBufferSize`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L402) **if_statement** `if (cbNeeded <= dwBufferSize)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L403) **break_statement** `break;`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L405) **binary_expression** `dwArraySize + dwArraySize`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L405) **call_expression** `m_arrModules.SetCount(dwArraySize + dwArraySize)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L406) **binary_expression** `dwArraySize == (DWORD)m_arrModules.GetCount()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L406) **call_expression** `m_arrModules.GetCount()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L406) **cast_expression** `(DWORD)m_arrModules.GetCount()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L406) **if_statement** `if (dwArraySize == (DWORD)m_arrModules.GetCount())`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L407) **break_statement** `break;`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L410) **call_expression** `CloseHandle(hProcess)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L411) **assignment_expression** `m_dwCurrentModule = 0`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L412) **if_statement** `if (! bResult)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L412) **unary_expression** `! bResult`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L413) **return_statement** `return FALSE;`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L414) **binary_expression** `cbNeeded / sizeof(HMODULE)`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L414) **call_expression** `m_arrModules.SetCount(cbNeeded / sizeof(HMODULE))`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L414) **sizeof_expression** `sizeof(HMODULE)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L415) **call_expression** `FillMStructPSAPI(dwProcessID, m_arrModules[(size_t)(m_dwCurrentModule++)], rEntry)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L415) **cast_expression** `(size_t)(m_dwCurrentModule++)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L415) **return_statement** `return FillMStructPSAPI(dwProcessID, m_arrModules[(size_t)(m_dwCurrentModule++)], rEntry);`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L415) **update_expression** `m_dwCurrentModule++`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L417) **return_statement** `return FALSE;`

### CEnumProcess::GetModuleNext — [L426–451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L426-L451)

`BOOL CEnumProcess::GetModuleNext(DWORD dwProcessID, CEnumProcess::CModuleEntry& rEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L428) **binary_expression** `m_dwMethod == EM_NONE`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L428) **if_statement** `if (m_dwMethod == EM_NONE)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L429) **return_statement** `return FALSE;`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L430) **binary_expression** `m_dwMethod & EM_TOOLHELP`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L430) **if_statement** `if (m_dwMethod & EM_TOOLHELP)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L433) **assignment_expression** `m_me.dwSize = sizeof(m_me)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L433) **sizeof_expression** `sizeof(m_me)`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L434) **call_expression** `FModule32Next(m_hModuleSnap, &m_me)`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L434) **if_statement** `if(! FModule32Next(m_hModuleSnap, &m_me))`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L434) **unary_expression** `! FModule32Next(m_hModuleSnap, &m_me)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L435) **return_statement** `return FALSE;`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L436) **call_expression** `_tcscpy_s(rEntry.m_szModuleName, countof(rEntry.m_szModuleName), m_me.szExePath)`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L436) **call_expression** `countof(rEntry.m_szModuleName)`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L437) **assignment_expression** `rEntry.m_pLoadBase = m_me.modBaseAddr`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L438) **assignment_expression** `rEntry.m_dwModuleSize = m_me.modBaseSize`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L440) **call_expression** `GetPreferredModuleLocation(dwProcessID, m_me.modBaseAddr, rEntry.m_pPreferredBase, rEntry.m_dwPreferredSize)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L442) **return_statement** `return TRUE;`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L447) **binary_expression** `m_dwCurrentModule >= m_arrModules.GetCount()`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L447) **call_expression** `m_arrModules.GetCount()`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L447) **if_statement** `if (m_dwCurrentModule >= m_arrModules.GetCount())`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L448) **return_statement** `return FALSE;`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L449) **call_expression** `FillMStructPSAPI(dwProcessID, m_arrModules[(size_t)(m_dwCurrentModule++)], rEntry)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L449) **cast_expression** `(size_t)(m_dwCurrentModule++)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L449) **return_statement** `return FillMStructPSAPI(dwProcessID, m_arrModules[(size_t)(m_dwCurrentModule++)], rEntry);`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L449) **update_expression** `m_dwCurrentModule++`

### CEnumProcess::GetThreadFirst — [L458–487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L458-L487)

`BOOL CEnumProcess::GetThreadFirst(DWORD dwProcessID, CEnumProcess::CThreadEntry& rEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L460) **binary_expression** `m_dwMethod == EM_NONE`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L460) **if_statement** `if (m_dwMethod == EM_NONE)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L461) **return_statement** `return FALSE;`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L462) **binary_expression** `m_dwMethod & EM_TOOLHELP`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L462) **if_statement** `if (m_dwMethod & EM_TOOLHELP)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L465) **binary_expression** `m_hThreadSnap != INVALID_HANDLE_VALUE`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L465) **if_statement** `if (m_hThreadSnap != INVALID_HANDLE_VALUE)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L466) **call_expression** `CloseHandle(m_hThreadSnap)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L467) **assignment_expression** `m_hThreadSnap = FCreateToolhelp32Snapshot(TH32CS_SNAPTHREAD, 0)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L467) **call_expression** `FCreateToolhelp32Snapshot(TH32CS_SNAPTHREAD, 0)`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L468) **binary_expression** `m_hThreadSnap == INVALID_HANDLE_VALUE`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L468) **if_statement** `if (m_hThreadSnap == INVALID_HANDLE_VALUE)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L469) **return_statement** `return FALSE;`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L470) **assignment_expression** `m_te.dwSize = sizeof(m_te)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L470) **sizeof_expression** `sizeof(m_te)`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L471) **call_expression** `FThread32First(m_hThreadSnap, &m_te)`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L471) **if_statement** `if(! FThread32First(m_hThreadSnap, &m_te))`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L471) **unary_expression** `! FThread32First(m_hThreadSnap, &m_te)`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L472) **return_statement** `return FALSE;`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L473) **binary_expression** `m_te.th32OwnerProcessID != dwProcessID`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L473) **while_statement** `while (m_te.th32OwnerProcessID != dwProcessID)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L475) **assignment_expression** `m_te.dwSize = sizeof(m_te)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L475) **sizeof_expression** `sizeof(m_te)`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L476) **call_expression** `FThread32Next(m_hThreadSnap, &m_te)`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L476) **if_statement** `if(! FThread32Next(m_hThreadSnap, &m_te))`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L476) **unary_expression** `! FThread32Next(m_hThreadSnap, &m_te)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L477) **return_statement** `return FALSE;`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L479) **assignment_expression** `rEntry.m_dwThreadID = m_te.th32ThreadID`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L480) **return_statement** `return TRUE;`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L485) **return_statement** `return FALSE;`

### CEnumProcess::GetThreadNext — [L494–516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L494-L516)

`BOOL CEnumProcess::GetThreadNext(DWORD dwProcessID, CEnumProcess::CThreadEntry& rEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L496) **binary_expression** `m_dwMethod == EM_NONE`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L496) **if_statement** `if (m_dwMethod == EM_NONE)`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L497) **return_statement** `return FALSE;`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L498) **binary_expression** `m_dwMethod & EM_TOOLHELP`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L498) **if_statement** `if (m_dwMethod & EM_TOOLHELP)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L501) **do_statement** `do`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L503) **assignment_expression** `m_te.dwSize = sizeof(m_te)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L503) **sizeof_expression** `sizeof(m_te)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L504) **call_expression** `FThread32Next(m_hThreadSnap, &m_te)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L504) **if_statement** `if(! FThread32Next(m_hThreadSnap, &m_te))`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L504) **unary_expression** `! FThread32Next(m_hThreadSnap, &m_te)`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L505) **return_statement** `return FALSE;`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L507) **binary_expression** `m_te.th32OwnerProcessID != dwProcessID`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L508) **assignment_expression** `rEntry.m_dwThreadID = m_te.th32ThreadID`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L509) **return_statement** `return TRUE;`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L514) **return_statement** `return FALSE;`

### CEnumProcess::FillPStructPSAPI — [L523–551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L523-L551)

`BOOL CEnumProcess::FillPStructPSAPI(DWORD dwProcessID, CEnumProcess::CProcessEntry& rEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L525) **assignment_expression** `rEntry.m_dwProcessID = dwProcessID`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L527) **binary_expression** `PROCESS_QUERY_INFORMATION \| PROCESS_VM_READ`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L527) **call_expression** `OpenProcess(PROCESS_QUERY_INFORMATION \| PROCESS_VM_READ, FALSE, dwProcessID)`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L527) **init_declarator** `hProcess = OpenProcess(PROCESS_QUERY_INFORMATION \| PROCESS_VM_READ, FALSE, dwProcessID)`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L528) **binary_expression** `hProcess != NULL`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L528) **if_statement** `if (hProcess != NULL)`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L531) **init_declarator** `dwSize = 0`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L533) **binary_expression** `FEnumProcessModules(hProcess, &hModule, sizeof(hModule), &dwSize) \|\| dwSize > 0`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L533) **binary_expression** `dwSize > 0`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L533) **call_expression** `FEnumProcessModules(hProcess, &hModule, sizeof(hModule), &dwSize)`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L533) **if_statement** `if ((FEnumProcessModules(hProcess, &hModule, sizeof(hModule), &dwSize) \|\| dwSize > 0) && FGetModuleFileNameEx(hProcess, hModule, rEntry.m_szProcessName, countof(rEntry.m_szProcessName)))`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L533) **sizeof_expression** `sizeof(hModule)`
- [L533–534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L533-L534) **binary_expression** `(FEnumProcessModules(hProcess, &hModule, sizeof(hModule), &dwSize) \|\| dwSize > 0) && FGetModuleFileNameEx(hProcess, hModule, rEntry.m_szProcessName, countof(rEntry.m_szProcessName))`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L534) **call_expression** `FGetModuleFileNameEx(hProcess, hModule, rEntry.m_szProcessName, countof(rEntry.m_szProcessName))`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L534) **call_expression** `countof(rEntry.m_szProcessName)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L536) **call_expression** `PathFindFileName(rEntry.m_szProcessName)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L536) **init_declarator** `pszProcessName = PathFindFileName(rEntry.m_szProcessName)`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L537) **call_expression** `_tcslen(pszProcessName)`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L537) **init_declarator** `nProcessName = _tcslen(pszProcessName)`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L538) **binary_expression** `(nProcessName + 1) * sizeof(TCHAR)`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L538) **binary_expression** `nProcessName + 1`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L538) **call_expression** `MoveMemory(rEntry.m_szProcessName, pszProcessName, (nProcessName + 1) * sizeof(TCHAR))`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L538) **sizeof_expression** `sizeof(TCHAR)`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L539) **call_expression** `CloseHandle(hProcess)`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L540) **return_statement** `return TRUE;`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L542) **call_expression** `CloseHandle(hProcess)`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L544) **binary_expression** `dwProcessID == 0`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L544) **if_statement** `if (dwProcessID == 0)`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L545) **call_expression** `_T("<string>")`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L545) **call_expression** `_tcscpy_s(rEntry.m_szProcessName, countof(rEntry.m_szProcessName), _T("<string>"))`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L545) **call_expression** `countof(rEntry.m_szProcessName)`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L546) **binary_expression** `dwProcessID == m_dwSystemID`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L546) **if_statement** `if (dwProcessID == m_dwSystemID)`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L547) **call_expression** `_T("<string>")`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L547) **call_expression** `_tcscpy_s(rEntry.m_szProcessName, countof(rEntry.m_szProcessName), _T("<string>"))`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L547) **call_expression** `countof(rEntry.m_szProcessName)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L549) **call_expression** `GetLastError()`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L549) **call_expression** `_stprintf_s(rEntry.m_szProcessName, countof(rEntry.m_szProcessName), szNAError, GetLastError())`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L549) **call_expression** `countof(rEntry.m_szProcessName)`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L550) **return_statement** `return TRUE;`

### CEnumProcess::FillMStructPSAPI — [L559–575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L559-L575)

`BOOL CEnumProcess::FillMStructPSAPI(DWORD dwProcessID, HMODULE hModule, CEnumProcess::CModuleEntry& rEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L561) **binary_expression** `PROCESS_QUERY_INFORMATION \| PROCESS_VM_READ`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L561) **call_expression** `OpenProcess(PROCESS_QUERY_INFORMATION \| PROCESS_VM_READ, FALSE, dwProcessID)`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L561) **init_declarator** `hProcess = OpenProcess(PROCESS_QUERY_INFORMATION \| PROCESS_VM_READ, FALSE, dwProcessID)`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L562) **binary_expression** `hProcess != NULL`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L562) **if_statement** `if (hProcess != NULL)`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L564) **call_expression** `FGetModuleFileNameEx(hProcess, hModule, rEntry.m_szModuleName, countof(rEntry.m_szModuleName))`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L564) **call_expression** `countof(rEntry.m_szModuleName)`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L564) **if_statement** `if (! FGetModuleFileNameEx(hProcess, hModule, rEntry.m_szModuleName, countof(rEntry.m_szModuleName)))`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L564) **unary_expression** `! FGetModuleFileNameEx(hProcess, hModule, rEntry.m_szModuleName, countof(rEntry.m_szModuleName))`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L565) **call_expression** `GetLastError()`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L565) **call_expression** `_stprintf_s(rEntry.m_szModuleName, countof(rEntry.m_szModuleName), szNAError, GetLastError())`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L565) **call_expression** `countof(rEntry.m_szModuleName)`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L566) **assignment_expression** `rEntry.m_pLoadBase = (PVOID)hModule`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L566) **cast_expression** `(PVOID)hModule`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L567) **assignment_expression** `rEntry.m_dwModuleSize = 0`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L569) **call_expression** `GetPreferredModuleLocation(dwProcessID, (PVOID)hModule, rEntry.m_pPreferredBase, rEntry.m_dwPreferredSize)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L569) **cast_expression** `(PVOID)hModule`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L571) **call_expression** `CloseHandle(hProcess)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L572) **return_statement** `return TRUE;`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L574) **return_statement** `return FALSE;`

### CEnumProcess::GetPreferredModuleLocation — [L586–615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L586-L615)

`BOOL CEnumProcess::GetPreferredModuleLocation(DWORD dwProcessID, PVOID pModBase, PVOID& pPreferredBase, DWORD& dwPreferredSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L588) **assignment_expression** `pPreferredBase = NULL`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L589) **assignment_expression** `dwPreferredSize = 0`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L590) **binary_expression** `m_dwMethod == EM_NONE`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L590) **if_statement** `if (m_dwMethod == EM_NONE)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L591) **return_statement** `return FALSE;`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L592) **call_expression** `OpenProcess(PROCESS_VM_READ, FALSE, dwProcessID)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L592) **init_declarator** `hProcess = OpenProcess(PROCESS_VM_READ, FALSE, dwProcessID)`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L593) **binary_expression** `hProcess == NULL`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L593) **if_statement** `if (hProcess == NULL)`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L594) **return_statement** `return FALSE;`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L596) **init_declarator** `bResult = FALSE`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L598) **call_expression** `ReadProcessMemory(hProcess, pModBase, &idh, sizeof(idh), NULL)`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L598) **sizeof_expression** `sizeof(idh)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L599) **binary_expression** `idh.e_magic == IMAGE_DOS_SIGNATURE`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L599) **if_statement** `if (idh.e_magic == IMAGE_DOS_SIGNATURE) // DOS header OK?`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L603) **binary_expression** `(PBYTE)pModBase + idh.e_lfanew`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L603) **call_expression** `ReadProcessMemory(hProcess, (PBYTE)pModBase + idh.e_lfanew, &inh, sizeof(inh), NULL)`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L603) **cast_expression** `(PBYTE)pModBase`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L603) **sizeof_expression** `sizeof(inh)`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L605) **binary_expression** `inh.Signature == IMAGE_NT_SIGNATURE`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L605) **if_statement** `if (inh.Signature == IMAGE_NT_SIGNATURE)`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L607) **assignment_expression** `bResult = TRUE`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L609) **assignment_expression** `pPreferredBase = (PVOID)inh.OptionalHeader.ImageBase`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L609) **cast_expression** `(PVOID)inh.OptionalHeader.ImageBase`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L610) **assignment_expression** `dwPreferredSize = inh.OptionalHeader.SizeOfImage`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L613) **call_expression** `CloseHandle(hProcess)`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L614) **return_statement** `return bResult;`

### CEnumProcess::Enum16Proc — [L630–645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L630-L645)

`BOOL CALLBACK CEnumProcess::Enum16Proc(DWORD dwThreadId, WORD hModule16, WORD hTask16, PSZ pszModuleName, PSZ pszProcessName, LPARAM lpUserDefined)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L633) **cast_expression** `(CEnum16Param*)lpUserDefined`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L633) **init_declarator** `* pParam = (CEnum16Param*)lpUserDefined`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L634) **init_declarator** `* _this = pParam->_this`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L636) **call_expression** `_this->m_arrProcesses16.AddItem()`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L636) **init_declarator** `& rEntry = _this->m_arrProcesses16.AddItem()`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L638) **call_expression** `MultiByteToWideChar(CP_ACP, 0, pszProcessName, -1, rEntry.m_szProcessName, countof(rEntry.m_szProcessName))`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L638) **call_expression** `countof(rEntry.m_szProcessName)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L640) **call_expression** `_tcscpy_s(rEntry.m_szProcessName, countof(rEntry.m_szProcessName), pszProcessName)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L640) **call_expression** `countof(rEntry.m_szProcessName)`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L642) **assignment_expression** `rEntry.m_dwProcessID = pParam->dwProcessID`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L643) **assignment_expression** `rEntry.m_hTask16 = hTask16`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L644) **return_statement** `return FALSE;`

## Global, member initializer and inline expression evidence
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L25) **call_expression** `_T("<string>")`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L25) **init_declarator** `szNAError[] = _T("<string>")`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L58) **call_expression** `m_arrProcesses16(0)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L60) **call_expression** `m_arrModules(0)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L62) **assignment_expression** `m_hPsApiDll = LoadLibrary(_T("<string>"))`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L62) **call_expression** `LoadLibrary(_T("<string>"))`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L62) **call_expression** `_T("<string>")`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L63) **if_statement** `if (m_hPsApiDll)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L66) **call_expression** `m_arrProcesses.EnsureSize(256, false)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L67) **assignment_expression** `m_dwCurrentProcess = 0`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L68) **call_expression** `m_arrModules.EnsureSize(256, false)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L69) **assignment_expression** `m_dwCurrentModule = 0`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L72) **assignment_expression** `FEnumProcesses = (PFEnumProcesses)GetProcAddress(m_hPsApiDll, "<string>")`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L72) **call_expression** `GetProcAddress(m_hPsApiDll, "<string>")`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L72) **cast_expression** `(PFEnumProcesses)GetProcAddress(m_hPsApiDll, "<string>")`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L73) **assignment_expression** `FEnumProcessModules = (PFEnumProcessModules)GetProcAddress(m_hPsApiDll, "<string>")`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L73) **call_expression** `GetProcAddress(m_hPsApiDll, "<string>")`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L73) **cast_expression** `(PFEnumProcessModules)GetProcAddress(m_hPsApiDll, "<string>")`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L75) **assignment_expression** `FGetModuleFileNameEx = (PFGetModuleFileNameEx)GetProcAddress(m_hPsApiDll, "<string>")`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L75) **call_expression** `GetProcAddress(m_hPsApiDll, "<string>")`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L75) **cast_expression** `(PFGetModuleFileNameEx)GetProcAddress(m_hPsApiDll, "<string>")`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L77) **assignment_expression** `FGetModuleFileNameEx = (PFGetModuleFileNameEx)GetProcAddress(m_hPsApiDll, "<string>")`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L77) **call_expression** `GetProcAddress(m_hPsApiDll, "<string>")`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L77) **cast_expression** `(PFGetModuleFileNameEx)GetProcAddress(m_hPsApiDll, "<string>")`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L81) **assignment_expression** `osvi.dwOSVersionInfoSize = sizeof(osvi)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L81) **sizeof_expression** `sizeof(osvi)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L82) **call_expression** `GetVersionEx(&osvi)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L83) **binary_expression** `osvi.dwMajorVersion >= 5`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L83) **if_statement** `if (osvi.dwMajorVersion >= 5) // Windows 2000 and newer`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L84) **binary_expression** `osvi.dwMinorVersion == 0`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L84) **if_statement** `if (osvi.dwMinorVersion == 0)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L85) **assignment_expression** `m_dwSystemID = 2`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L87) **assignment_expression** `m_dwSystemID = 4`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L89) **assignment_expression** `m_dwSystemID = 8`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L92) **assignment_expression** `m_hKernelDll = GetModuleHandle(_T("<string>"))`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L92) **call_expression** `GetModuleHandle(_T("<string>"))`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L92) **call_expression** `_T("<string>")`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L93) **if_statement** `if (m_hKernelDll)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L96) **assignment_expression** `m_hProcessSnap = INVALID_HANDLE_VALUE`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L97) **assignment_expression** `m_hModuleSnap = INVALID_HANDLE_VALUE`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L98) **assignment_expression** `m_hThreadSnap = INVALID_HANDLE_VALUE`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L101) **assignment_expression** `FCreateToolhelp32Snapshot = (PFCreateToolhelp32Snapshot)GetProcAddress(m_hKernelDll, "<string>")`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L101) **call_expression** `GetProcAddress(m_hKernelDll, "<string>")`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L101) **cast_expression** `(PFCreateToolhelp32Snapshot)GetProcAddress(m_hKernelDll, "<string>")`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L102) **assignment_expression** `FThread32First = (PFThread32First)GetProcAddress(m_hKernelDll, "<string>")`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L102) **call_expression** `GetProcAddress(m_hKernelDll, "<string>")`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L102) **cast_expression** `(PFThread32First)GetProcAddress(m_hKernelDll, "<string>")`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L103) **assignment_expression** `FThread32Next = (PFThread32Next)GetProcAddress(m_hKernelDll, "<string>")`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L103) **call_expression** `GetProcAddress(m_hKernelDll, "<string>")`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L103) **cast_expression** `(PFThread32Next)GetProcAddress(m_hKernelDll, "<string>")`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L105) **assignment_expression** `FProcess32First = (PFProcess32First)GetProcAddress(m_hKernelDll, "<string>")`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L105) **call_expression** `GetProcAddress(m_hKernelDll, "<string>")`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L105) **cast_expression** `(PFProcess32First)GetProcAddress(m_hKernelDll, "<string>")`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L106) **assignment_expression** `FProcess32Next = (PFProcess32Next)GetProcAddress(m_hKernelDll, "<string>")`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L106) **call_expression** `GetProcAddress(m_hKernelDll, "<string>")`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L106) **cast_expression** `(PFProcess32Next)GetProcAddress(m_hKernelDll, "<string>")`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L107) **assignment_expression** `FModule32First = (PFModule32First)GetProcAddress(m_hKernelDll, "<string>")`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L107) **call_expression** `GetProcAddress(m_hKernelDll, "<string>")`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L107) **cast_expression** `(PFModule32First)GetProcAddress(m_hKernelDll, "<string>")`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L108) **assignment_expression** `FModule32Next = (PFModule32Next)GetProcAddress(m_hKernelDll, "<string>")`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L108) **call_expression** `GetProcAddress(m_hKernelDll, "<string>")`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L108) **cast_expression** `(PFModule32Next)GetProcAddress(m_hKernelDll, "<string>")`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L110) **assignment_expression** `FProcess32First = (PFProcess32First)GetProcAddress(m_hKernelDll, "<string>")`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L110) **call_expression** `GetProcAddress(m_hKernelDll, "<string>")`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L110) **cast_expression** `(PFProcess32First)GetProcAddress(m_hKernelDll, "<string>")`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L111) **assignment_expression** `FProcess32Next = (PFProcess32Next)GetProcAddress(m_hKernelDll, "<string>")`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L111) **call_expression** `GetProcAddress(m_hKernelDll, "<string>")`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L111) **cast_expression** `(PFProcess32Next)GetProcAddress(m_hKernelDll, "<string>")`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L112) **assignment_expression** `FModule32First = (PFModule32First)GetProcAddress(m_hKernelDll, "<string>")`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L112) **call_expression** `GetProcAddress(m_hKernelDll, "<string>")`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L112) **cast_expression** `(PFModule32First)GetProcAddress(m_hKernelDll, "<string>")`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L113) **assignment_expression** `FModule32Next = (PFModule32Next)GetProcAddress(m_hKernelDll, "<string>")`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L113) **call_expression** `GetProcAddress(m_hKernelDll, "<string>")`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L113) **cast_expression** `(PFModule32Next)GetProcAddress(m_hKernelDll, "<string>")`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L118) **assignment_expression** `m_hVmDbgDll = LoadLibrary(_T("<string>"))`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L118) **call_expression** `LoadLibrary(_T("<string>"))`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L118) **call_expression** `_T("<string>")`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L119) **if_statement** `if (m_hVmDbgDll)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L122) **assignment_expression** `FVDMEnumTaskWOWEx = (PFVDMEnumTaskWOWEx)GetProcAddress(m_hVmDbgDll, "<string>")`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L122) **call_expression** `GetProcAddress(m_hVmDbgDll, "<string>")`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L122) **cast_expression** `(PFVDMEnumTaskWOWEx)GetProcAddress(m_hVmDbgDll, "<string>")`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L123) **call_expression** `m_arrProcesses16.EnsureSize(256, false)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L124) **assignment_expression** `m_dwCurrentProcess16 = 0`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L128) **assignment_expression** `m_dwAvailMethods = EM_NONE`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L130) **if_statement** `if (m_hPsApiDll && FEnumProcesses && FEnumProcessModules && FGetModuleFileNameEx)`
- [L130–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L130-L131) **binary_expression** `m_hPsApiDll && FEnumProcesses`
- [L130–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L130-L132) **binary_expression** `m_hPsApiDll && FEnumProcesses && FEnumProcessModules`
- [L130–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L130-L133) **binary_expression** `m_hPsApiDll && FEnumProcesses && FEnumProcessModules && FGetModuleFileNameEx`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L135) **assignment_expression** `m_dwAvailMethods \|= EM_PSAPI`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L139) **if_statement** `if (m_hKernelDll && FCreateToolhelp32Snapshot && FProcess32Next && FProcess32Next && FModule32First && FModule32Next && FThread32First && FThread32Next)`
- [L139–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L139-L140) **binary_expression** `m_hKernelDll && FCreateToolhelp32Snapshot`
- [L139–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L139-L141) **binary_expression** `m_hKernelDll && FCreateToolhelp32Snapshot && FProcess32Next`
- [L139–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L139-L141) **binary_expression** `m_hKernelDll && FCreateToolhelp32Snapshot && FProcess32Next && FProcess32Next`
- [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L139-L142) **binary_expression** `m_hKernelDll && FCreateToolhelp32Snapshot && FProcess32Next && FProcess32Next && FModule32First`
- [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L139-L142) **binary_expression** `m_hKernelDll && FCreateToolhelp32Snapshot && FProcess32Next && FProcess32Next && FModule32First && FModule32Next`
- [L139–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L139-L143) **binary_expression** `m_hKernelDll && FCreateToolhelp32Snapshot && FProcess32Next && FProcess32Next && FModule32First && FModule32Next && FThread32First`
- [L139–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L139-L143) **binary_expression** `m_hKernelDll && FCreateToolhelp32Snapshot && FProcess32Next && FProcess32Next && FModule32First && FModule32Next && FThread32First && FThread32Next`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L145) **assignment_expression** `m_dwAvailMethods \|= EM_TOOLHELP`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L150) **if_statement** `if (m_hVmDbgDll && FVDMEnumTaskWOWEx && m_dwAvailMethods != EM_NONE)`
- [L150–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L150-L151) **binary_expression** `m_hVmDbgDll && FVDMEnumTaskWOWEx`
- [L150–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L150-L152) **binary_expression** `m_hVmDbgDll && FVDMEnumTaskWOWEx && m_dwAvailMethods != EM_NONE`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L152) **binary_expression** `m_dwAvailMethods != EM_NONE`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L154) **assignment_expression** `m_dwAvailMethods \|= EM_PROC16`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L159) **assignment_expression** `m_dwMethod = EM_NONE`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L160) **binary_expression** `m_dwAvailMethods & EM_TOOLHELP`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L160) **if_statement** `if (m_dwAvailMethods & EM_TOOLHELP)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L161) **assignment_expression** `m_dwMethod = EM_TOOLHELP`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L162) **binary_expression** `m_dwAvailMethods & EM_PSAPI`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L162) **if_statement** `if (m_dwAvailMethods & EM_PSAPI)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L163) **assignment_expression** `m_dwMethod = EM_PSAPI`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L165) **binary_expression** `m_dwAvailMethods & EM_PROC16`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L165) **if_statement** `if (m_dwAvailMethods & EM_PROC16)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L166) **assignment_expression** `m_dwMethod \|= EM_PROC16`

## Call-name cross-reference candidates
- [`AddItem`](../../symbols/34.md#sym-34951baf1d6c0f88f534cfbff9e2ddfd724dd1de): [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L636)
- [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L172)
- [`CloseHandle`](../../symbols/7c.md#sym-7c376981e20d6d653e0df1db5c58fa5d8bb42c5c): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L189), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L194), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L199), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L252), [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L368), [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L410), [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L466), [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L539), [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L542), [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L571), [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L613)
- [`DeleteAll`](../../symbols/d0.md#sym-d0f7660eebfeaf540723ada3e5df0dfe8036ed06): [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L204), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L206), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L208), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L229), [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L343)
- [`EnsureSize`](../../symbols/69.md#sym-6986241b4944f2e467d7ec4b623c2be04d2a1430): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L66), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L68), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L123)
- [`FCreateToolhelp32Snapshot`](../../symbols/0e.md#sym-0e4fc7ce14db2c95d3e295d98b33da5cf057e20a): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L253), [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L369), [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L467)
- [`FEnumProcessModules`](../../symbols/88.md#sym-885704578bf2fb929c87d0f73da0c7f91ad1eeb0): [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L399), [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L533)
- [`FEnumProcesses`](../../symbols/93.md#sym-931f4fcea12763612aeca699a18bc28895d1928d): [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L276)
- [`FGetModuleFileNameEx`](../../symbols/b5.md#sym-b57c2baff81f68b179e11f84a601a0fe9a8ec824): [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L534), [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L564)
- [`FModule32First`](../../symbols/da.md#sym-da8716e1d32fafdb44fd4568af9bf7c40faf487b): [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L373)
- [`FModule32Next`](../../symbols/6e.md#sym-6e65f6117ed2d581a3d26218e8f497689f418883): [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L434)
- [`FProcess32First`](../../symbols/81.md#sym-81d7f4f346673a635315bcc87a09ca7edc5d8379): [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L257)
- [`FProcess32Next`](../../symbols/05.md#sym-050fb1cf1ae9b28c9dd8df6ede9e92750050b05a): [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L318)
- [`FThread32First`](../../symbols/96.md#sym-9682a759e6568f2470df0f755484da3955b1bb05): [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L471)
- [`FThread32Next`](../../symbols/3f.md#sym-3f5f7d32ed3745a182da37c5089eda2c28ab8dfa): [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L476), [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L504)
- [`FVDMEnumTaskWOWEx`](../../symbols/7d.md#sym-7d261094198a43a24c3a513022580532dda4b05c): [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L347)
- [`FillMStructPSAPI`](../../symbols/b8.md#sym-b8989eaaec3ae10e946ac4eeb1d05f773305caa8): [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L415), [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L449)
- [`FillPStructPSAPI`](../../symbols/32.md#sym-32e2761515f7e9df80b88e526ac7940058e9cc5e): [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L291), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L328)
- [`FreeLibrary`](../../symbols/20.md#sym-20a15e52ce2e5b5c2fa1db7944e7e06d1de4a24f): [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L175), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L179)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L274), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L283), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L306), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L326), [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L397), [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L406), [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L447)
- [`GetCurrentProcessId`](../../symbols/16.md#sym-164a03a172aea8814d78dabe102b276b704ca4b6): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L232)
- [`GetLastError`](../../symbols/01.md#sym-014f95e7fe494efb615cafb9df74edca26637353): [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L549), [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L565)
- [`GetModuleFileName`](../../symbols/f6.md#sym-f6e1b53a310c3df75ea3c1837d8874b8453cf73f): [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L233)
- [`GetModuleHandle`](../../symbols/47.md#sym-479792408c3521d13fffa6dce099ef67d37644a4): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L92)
- [`GetPreferredModuleLocation`](../../symbols/30.md#sym-30913d56078b9bdb5cae1063fb041efa8f8230f3): [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L379), [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L440), [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L569)
- [`GetProcAddress`](../../symbols/13.md#sym-135f7104e9649101d99d1d6155b0d224f268bb75): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L72), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L73), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L75), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L77), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L101), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L102), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L103), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L105), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L106), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L107), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L108), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L110), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L111), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L112), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L113), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L122)
- [`GetSize`](../../symbols/b2.md#sym-b222f6a1ed8d087a58cf656004068d4cf658e293): [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L268), [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L391)
- [`GetVersionEx`](../../symbols/8e.md#sym-8e2d7330eb20343cd57e39d91012d3273515140b): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L82)
- [`LoadLibrary`](../../symbols/b1.md#sym-b11e122b16abfacf72fc0633b031995a622550f9): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L62), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L118)
- [`MoveMemory`](../../symbols/70.md#sym-7075bd549f333e69f3cd7cdcc4ae53fdae690fc9): [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L236), [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L538)
- [`MultiByteToWideChar`](../../symbols/52.md#sym-521b4d34287cd8038dacba8301501692a37c7278): [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L638)
- [`OpenProcess`](../../symbols/55.md#sym-55b65fa27b3ddb5c3fabd4064909a0568d1946df): [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L386), [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L527), [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L561), [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L592)
- [`PathFindFileName`](../../symbols/7b.md#sym-7b29a793e916df7533d54d533a77d5db55f2612e): [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L234), [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L536)
- [`ReadProcessMemory`](../../symbols/41.md#sym-41cc320dac91553ce7ff8661771470955fddae23): [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L598), [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L603)
- [`SetCount`](../../symbols/9d.md#sym-9df747dc51560bc7e0182e957c91631e01389c0a): [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L269), [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L282), [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L290), [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L392), [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L405), [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L414)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L25), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L39), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L52), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L62), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L92), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L118), [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L337), [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L545), [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L547)
- [`_stprintf_s`](../../symbols/89.md#sym-89d7a2f9ab964719c42c4993439fb60abc4ba1a1): [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L549), [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L565)
- [`_tcscpy_s`](../../symbols/3b.md#sym-3b69d618f68f917e3cce2d70eb3415063d90b8ea): [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L260), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L321), [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L375), [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L436), [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L545), [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L547), [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L640)
- [`_tcsicmp`](../../symbols/a7.md#sym-a76433e0f48f02a9bc75dc280d8221bd1011e14a): [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L341)
- [`_tcslen`](../../symbols/34.md#sym-34a2517e6dd24e3885de3a7ea3e52c73651e95ab): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L235), [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L339), [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L537)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L233), [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L260), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L321), [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L338), [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L375), [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L436), [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L534), [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L545), [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L547), [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L549), [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L564), [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L565), [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L638), [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L640)
- [`m_arrModules`](../../symbols/45.md#sym-45d3fd37968798e13705401fe8bb0e5df52d15b3): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L60)
- [`m_arrProcesses16`](../../symbols/a1.md#sym-a17271461463430ffde61478a16b664253602323): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L58)

## Lexical fallback (review macro or parser coverage)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L31) `CEnumProcess* _this;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L86) `else`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L88) `else`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L263) `else`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L323) `else`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L383) `else`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L444) `else`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L482) `else`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L511) `else`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L548) `else`

## Parser issue locations
- [L55–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L55-L56) ERROR
- [L59–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L59-L61) ERROR
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L168) ERROR
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp#L630) ERROR
