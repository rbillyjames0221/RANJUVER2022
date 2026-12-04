# RanSource/Lib_Network/s_CSystemInfo.cpp

Source: [RanSource/Lib_Network/s_CSystemInfo.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp)

- Encoding: `utf-8-sig`; lines: 440
- Parsed function definitions: 27; syntax errors: 2
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L2) `s_CSystemInfo.h` — relative-exact: [RanSource/Lib_Network/s_CSystemInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`
- [L178–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L178-L179) **preproc_def** `#define UINT_MAX 0xffffffff`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L6) `#endif`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L177) `#ifndef UINT_MAX`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L178) `#define UINT_MAX 0xffffffff`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L179) `#endif`

## Function list
- [L11–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L11-L13) `CSystemInfo::CSystemInfo()` → [`CSystemInfo`](../../symbols/f2.md#sym-f2cb40ee5a7c99e7d428f62e7df5b33c04903831)
- [L14–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L14-L16) `CSystemInfo::~CSystemInfo()` → [`~CSystemInfo`](../../symbols/13.md#sym-13fc4e6c88f459dc2471753980890d6f2654c3cc)
- [L18–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L18-L23) `DWORD CSystemInfo::GetProcessorNumber(void)` → [`GetProcessorNumber`](../../symbols/12.md#sym-12abf71861c1eb657e4ec422ce6f44d6670d7f91)
- [L25–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L25-L30) `DWORD CSystemInfo::GetProcessorType(void)` → [`GetProcessorType`](../../symbols/61.md#sym-61a6be893c4b66a1400e4b9df047983454c2d3aa)
- [L32–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L32-L37) `WORD CSystemInfo::GetProcessorFamilyCode(void)` → [`GetProcessorFamilyCode`](../../symbols/ca.md#sym-cabc256d6b9123f18cd8ab17a86ddd0039e4e674)
- [L39–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L39-L44) `WORD CSystemInfo::GetProcessorModelNumber(void)` → [`GetProcessorModelNumber`](../../symbols/fa.md#sym-fa8d1059d40b3b27e2b54db359e4136d65ae73a5)
- [L46–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L46-L51) `WORD CSystemInfo::GetProcessorSteppingID(void)` → [`GetProcessorSteppingID`](../../symbols/8d.md#sym-8d1169ebaa8991e676e6bf58b8024ea3116b49db)
- [L54–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L54-L102) `void CSystemInfo::GetProcessorName(char* szPname)` → [`GetProcessorName`](../../symbols/ca.md#sym-ca358f99f61b0c64a8d946b1a08880faa00a1723)
- [L104–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L104-L175) `void CSystemInfo::GetOSName(char* szName)` → [`GetOSName`](../../symbols/74.md#sym-74a1bed1aa636c8843c3574d6b0bc9ea38711e01)
- [L181–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L181-L203) `DWORD CSystemInfo::GetCpuSpeed(void)` → [`GetCpuSpeed`](../../symbols/ae.md#sym-aea62db9e20adf35aabc9cf8f15193b5c71b8b19)
- [L206–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L206-L216) `DWORD CSystemInfo::DetermineTimeStamp(void)` → [`DetermineTimeStamp`](../../symbols/89.md#sym-89cc6f38975bdfac78b2d38e358abe4458269d14)
- [L218–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L218-L250) `DWORD CSystemInfo::CalculateCpuSpeed()` → [`CalculateCpuSpeed`](../../symbols/a1.md#sym-a13fb3f97226b8e7ca52a5e7de2b46e2c58fecbf)
- [L255–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L255-L260) `int CSystemInfo::GetCurrentDirectory(DWORD nBufferLength, LPTSTR lpBuffer)` → [`GetCurrentDirectory`](../../symbols/af.md#sym-af6bbe3b9efab796e0238091ad8e54ae3f221be3)
- [L262–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L262-L295) `CString CSystemInfo::GetAppPath ()` → [`GetAppPath`](../../symbols/8f.md#sym-8f80067fa642e2d67846addcb03c6230244f950f)
- [L297–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L297-L303) `MEMORYSTATUSEX CSystemInfo::GetMemoryStatus()` → [`GetMemoryStatus`](../../symbols/5c.md#sym-5c1ece99e6bf2224ed9d57a147914967003ca00c)
- [L305–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L305-L311) `DWORD CSystemInfo::GetMemoryUsagePercent()` → [`GetMemoryUsagePercent`](../../symbols/b5.md#sym-b566fc87f2fbe381d7d83032ac0f0dc003dcc5b9)
- [L313–319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L313-L319) `DWORDLONG CSystemInfo::GetMemoryPhysicalTotal()` → [`GetMemoryPhysicalTotal`](../../symbols/28.md#sym-280fb4d89e7a62b9e52c973fd1d2fa8d54b784df)
- [L321–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L321-L327) `DWORDLONG CSystemInfo::GetMemoryPhysicalAvail()` → [`GetMemoryPhysicalAvail`](../../symbols/35.md#sym-35de89b5643a58043ada86d47da64ea5f8110b50)
- [L329–335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L329-L335) `DWORDLONG CSystemInfo::GetMemoryPhysicalUse()` → [`GetMemoryPhysicalUse`](../../symbols/da.md#sym-da446cfd5dcaa0c73d0961787d8921d15fda6d11)
- [L337–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L337-L343) `DWORDLONG CSystemInfo::GetMemoryVirtualTotal()` → [`GetMemoryVirtualTotal`](../../symbols/40.md#sym-40e5d209a9448103de1cb942064a8b7333cbe29a)
- [L345–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L345-L351) `DWORDLONG CSystemInfo::GetMemoryVirtualAvail()` → [`GetMemoryVirtualAvail`](../../symbols/36.md#sym-36db164606186038f0e69a24d639462c7bb5f6f4)
- [L353–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L353-L359) `DWORDLONG CSystemInfo::GetMemoryVirtualUse()` → [`GetMemoryVirtualUse`](../../symbols/22.md#sym-22a0741a420aaffc6834589153202b4e121da23d)
- [L394–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L394-L418) `BOOL CSystemInfo::SystemDown(int nMethod)` → [`SystemDown`](../../symbols/d8.md#sym-d8e3ceaa2eac8b518c4eb9f0773ab7afa76f13e3)
- [L420–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L420-L423) `BOOL CSystemInfo::SystemLogoff()` → [`SystemLogoff`](../../symbols/d1.md#sym-d1516467b7e738d211cc26589b4d5f7bb0559213)
- [L425–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L425-L428) `BOOL CSystemInfo::SystemShutdown()` → [`SystemShutdown`](../../symbols/82.md#sym-82ea3b42d2ae1a37f2becab6ab7c9cb17adce674)
- [L430–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L430-L433) `BOOL CSystemInfo::SystemReboot()` → [`SystemReboot`](../../symbols/fd.md#sym-fdf2d9bc6744971007e8459f4f2399ffbbd01208)
- [L435–438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L435-L438) `BOOL CSystemInfo::SystemPoweroff()` → [`SystemPoweroff`](../../symbols/61.md#sym-615f7e241800f7edb376021814bd103b55bf9c62)

### CSystemInfo::CSystemInfo — [L11–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L11-L13)

`CSystemInfo::CSystemInfo()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSystemInfo::~CSystemInfo — [L14–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L14-L16)

`CSystemInfo::~CSystemInfo()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSystemInfo::GetProcessorNumber — [L18–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L18-L23)

`DWORD CSystemInfo::GetProcessorNumber(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L21) **call_expression** `GetSystemInfo(&SystemInfo)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L22) **return_statement** `return SystemInfo.dwNumberOfProcessors;`

### CSystemInfo::GetProcessorType — [L25–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L25-L30)

`DWORD CSystemInfo::GetProcessorType(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L28) **call_expression** `GetSystemInfo(&SystemInfo)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L29) **return_statement** `return SystemInfo.dwProcessorType;`

### CSystemInfo::GetProcessorFamilyCode — [L32–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L32-L37)

`WORD CSystemInfo::GetProcessorFamilyCode(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L35) **call_expression** `GetSystemInfo(&SystemInfo)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L36) **return_statement** `return SystemInfo.wProcessorLevel;`

### CSystemInfo::GetProcessorModelNumber — [L39–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L39-L44)

`WORD CSystemInfo::GetProcessorModelNumber(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L42) **call_expression** `GetSystemInfo(&SystemInfo)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L43) **call_expression** `HIBYTE(SystemInfo.wProcessorRevision)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L43) **return_statement** `return HIBYTE(SystemInfo.wProcessorRevision);`

### CSystemInfo::GetProcessorSteppingID — [L46–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L46-L51)

`WORD CSystemInfo::GetProcessorSteppingID(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L49) **call_expression** `GetSystemInfo(&SystemInfo)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L50) **call_expression** `LOBYTE(SystemInfo.wProcessorRevision)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L50) **return_statement** `return LOBYTE(SystemInfo.wProcessorRevision);`

### CSystemInfo::GetProcessorName — [L54–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L54-L102)

`void CSystemInfo::GetProcessorName(char* szPname)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L57) **call_expression** `GetSystemInfo(&SystemInfo)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L59) **switch_statement** `switch(SystemInfo.wProcessorLevel)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L61) **case_statement** `case 6`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L62) **call_expression** `StringCchCopy(szPname, MAX_PROCESSOR_NAME, _T("<string>"))`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L62) **call_expression** `_T("<string>")`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L64) **call_expression** `HIBYTE(SystemInfo.wProcessorRevision)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L64) **switch_statement** `switch(HIBYTE(SystemInfo.wProcessorRevision))`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L66) **case_statement** `case 6`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L68) **call_expression** `StringCchCopy(szPname, MAX_PROCESSOR_NAME, _T("<string>"))`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L68) **call_expression** `_T("<string>")`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L69) **break_statement** `break;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L70) **case_statement** `case 7`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L72) **call_expression** `StringCchCopy(szPname, MAX_PROCESSOR_NAME, _T("<string>"))`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L72) **call_expression** `_T("<string>")`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L73) **break_statement** `break;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L74) **case_statement** `case 8`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L76) **call_expression** `StringCchCopy(szPname, MAX_PROCESSOR_NAME, _T("<string>"))`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L76) **call_expression** `_T("<string>")`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L77) **break_statement** `break;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L78) **case_statement** `case 10`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L80) **call_expression** `StringCchCopy(szPname, MAX_PROCESSOR_NAME, _T("<string>"))`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L80) **call_expression** `_T("<string>")`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L81) **break_statement** `break;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L82) **case_statement** `case 11`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L84) **call_expression** `StringCchCopy(szPname, MAX_PROCESSOR_NAME, _T("<string>"))`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L84) **call_expression** `_T("<string>")`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L85) **break_statement** `break;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L86) **case_statement** `case 3`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L88) **call_expression** `StringCchCopy(szPname, MAX_PROCESSOR_NAME, _T("<string>"))`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L88) **call_expression** `_T("<string>")`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L89) **break_statement** `break;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L90) **case_statement** `default`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L91) **break_statement** `break;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L93) **break_statement** `break;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L94) **case_statement** `case 15`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L96) **call_expression** `StringCchCopy(szPname, MAX_PROCESSOR_NAME, _T("<string>"))`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L96) **call_expression** `_T("<string>")`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L97) **break_statement** `break;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L98) **case_statement** `default`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L99) **call_expression** `StringCchCopy(szPname, MAX_PROCESSOR_NAME, _T("<string>"))`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L99) **call_expression** `_T("<string>")`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L100) **break_statement** `break;`

### CSystemInfo::GetOSName — [L104–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L104-L175)

`void CSystemInfo::GetOSName(char* szName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L107) **call_expression** `memset(&OSInfo, 0, sizeof(OSInfo))`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L107) **sizeof_expression** `sizeof(OSInfo)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L110) **assignment_expression** `OSInfo.dwOSVersionInfoSize = sizeof(OSVERSIONINFO)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L110) **sizeof_expression** `sizeof(OSVERSIONINFO)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L112) **call_expression** `StringCchCopy(szName, MAX_OS_NAME, _T("<string>"))`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L112) **call_expression** `_T("<string>")`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L114) **binary_expression** `GetVersionEx((OSVERSIONINFO *) &OSInfo) == FALSE`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L114) **call_expression** `GetVersionEx((OSVERSIONINFO *) &OSInfo)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L114) **cast_expression** `(OSVERSIONINFO *) &OSInfo`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L114) **if_statement** `if (GetVersionEx((OSVERSIONINFO *) &OSInfo) == FALSE)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L116) **return_statement** `return;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L119) **switch_statement** `switch(OSInfo.dwPlatformId)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L121) **case_statement** `case VER_PLATFORM_WIN32_NT`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L123) **binary_expression** `(OSInfo.dwMajorVersion == 5) && (OSInfo.dwMinorVersion == 2)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L123) **binary_expression** `OSInfo.dwMajorVersion == 5`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L123) **binary_expression** `OSInfo.dwMinorVersion == 2`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L123) **if_statement** `if ((OSInfo.dwMajorVersion == 5) && (OSInfo.dwMinorVersion == 2))`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L124) **call_expression** `StringCchCopy(szName, MAX_OS_NAME, _T("<string>"))`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L124) **call_expression** `_T("<string>")`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L127) **binary_expression** `(OSInfo.dwMajorVersion == 5) && (OSInfo.dwMinorVersion == 1)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L127) **binary_expression** `OSInfo.dwMajorVersion == 5`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L127) **binary_expression** `OSInfo.dwMinorVersion == 1`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L127) **if_statement** `if ((OSInfo.dwMajorVersion == 5) && (OSInfo.dwMinorVersion == 1))`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L128) **call_expression** `StringCchCopy(szName, MAX_OS_NAME, _T("<string>"))`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L128) **call_expression** `_T("<string>")`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L131) **binary_expression** `(OSInfo.dwMajorVersion == 5) && (OSInfo.dwMinorVersion == 0)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L131) **binary_expression** `OSInfo.dwMajorVersion == 5`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L131) **binary_expression** `OSInfo.dwMinorVersion == 0`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L131) **if_statement** `if ((OSInfo.dwMajorVersion == 5) && (OSInfo.dwMinorVersion == 0))`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L132) **call_expression** `StringCchCopy(szName, MAX_OS_NAME, _T("<string>"))`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L132) **call_expression** `_T("<string>")`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L135) **binary_expression** `OSInfo.dwMajorVersion <= 4`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L135) **if_statement** `if (OSInfo.dwMajorVersion <= 4)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L136) **call_expression** `StringCchCopy(szName, MAX_OS_NAME, _T("<string>"))`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L136) **call_expression** `_T("<string>")`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L137) **break_statement** `break;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L139) **case_statement** `case VER_PLATFORM_WIN32_WINDOWS`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L140) **binary_expression** `(OSInfo.dwMajorVersion == 4) && (!OSInfo.dwMinorVersion)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L140) **binary_expression** `OSInfo.dwMajorVersion == 4`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L140) **if_statement** `if((OSInfo.dwMajorVersion == 4) && (!OSInfo.dwMinorVersion))`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L140) **unary_expression** `!OSInfo.dwMinorVersion`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L143) **binary_expression** `OSInfo.szCSDVersion[1] == "<string>"`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L143) **if_statement** `if(OSInfo.szCSDVersion[1] == "<string>")`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L145) **call_expression** `StringCchCopy(szName, MAX_OS_NAME, _T("<string>"))`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L145) **call_expression** `_T("<string>")`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L150) **call_expression** `StringCchCopy(szName, MAX_OS_NAME, _T("<string>"))`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L150) **call_expression** `_T("<string>")`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L153) **binary_expression** `(OSInfo.dwMajorVersion == 4) && (OSInfo.dwMinorVersion == 10)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L153) **binary_expression** `OSInfo.dwMajorVersion == 4`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L153) **binary_expression** `OSInfo.dwMinorVersion == 10`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L153) **if_statement** `if((OSInfo.dwMajorVersion == 4) && (OSInfo.dwMinorVersion == 10))`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L156) **binary_expression** `OSInfo.szCSDVersion[1] == "<string>"`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L156) **if_statement** `if(OSInfo.szCSDVersion[1] == "<string>")`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L158) **call_expression** `StringCchCopy(szName, MAX_OS_NAME, _T("<string>"))`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L158) **call_expression** `_T("<string>")`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L163) **call_expression** `StringCchCopy(szName, MAX_OS_NAME, _T("<string>"))`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L163) **call_expression** `_T("<string>")`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L167) **binary_expression** `(OSInfo.dwMajorVersion == 4) && (OSInfo.dwMinorVersion == 90)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L167) **binary_expression** `OSInfo.dwMajorVersion == 4`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L167) **binary_expression** `OSInfo.dwMinorVersion == 90`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L167) **if_statement** `if((OSInfo.dwMajorVersion == 4) && (OSInfo.dwMinorVersion == 90))`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L168) **call_expression** `StringCchCopy(szName, MAX_OS_NAME, "<string>")`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L169) **break_statement** `break;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L170) **case_statement** `case VER_PLATFORM_WIN32s`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L172) **call_expression** `StringCchCopy(szName, MAX_OS_NAME, _T("<string>"))`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L172) **call_expression** `_T("<string>")`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L173) **break_statement** `break;`

### CSystemInfo::GetCpuSpeed — [L181–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L181-L203)

`DWORD CSystemInfo::GetCpuSpeed(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L183) **init_declarator** `MAX_TRIES = 10`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L184) **init_declarator** `dwSpeed = 0`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L185) **init_declarator** `dwTestValue = UINT_MAX`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L186) **init_declarator** `nNumTimes = 0`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L188) **call_expression** `GetCurrentProcess()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L188) **call_expression** `GetPriorityClass(GetCurrentProcess())`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L188) **init_declarator** `dwStartingPriority = GetPriorityClass(GetCurrentProcess())`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L189) **call_expression** `GetCurrentProcess()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L189) **call_expression** `SetPriorityClass(GetCurrentProcess(), HIGH_PRIORITY_CLASS)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L195) **binary_expression** `(dwSpeed != dwTestValue) && (nNumTimes < MAX_TRIES)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L195) **binary_expression** `dwSpeed != dwTestValue`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L195) **binary_expression** `nNumTimes < MAX_TRIES`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L195) **while_statement** `while ((dwSpeed != dwTestValue) && (nNumTimes < MAX_TRIES))`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L197) **assignment_expression** `dwTestValue = dwSpeed`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L198) **assignment_expression** `dwSpeed = CalculateCpuSpeed()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L198) **call_expression** `CalculateCpuSpeed()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L199) **update_expression** `nNumTimes++`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L201) **call_expression** `GetCurrentProcess()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L201) **call_expression** `SetPriorityClass(GetCurrentProcess(), dwStartingPriority)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L202) **return_statement** `return dwSpeed;`

### CSystemInfo::DetermineTimeStamp — [L206–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L206-L216)

`DWORD CSystemInfo::DetermineTimeStamp(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L215) **return_statement** `return (dwTickVal);`

### CSystemInfo::CalculateCpuSpeed — [L218–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L218-L250)

`DWORD CSystemInfo::CalculateCpuSpeed()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L220) **init_declarator** `nTimeStart = 0`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L221) **init_declarator** `nTimeStop = 0`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L222) **init_declarator** `dwStartTicks = 0`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L223) **init_declarator** `dwEndTicks = 0`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L224) **init_declarator** `dwTotalTicks = 0`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L225) **init_declarator** `dwCpuSpeed = 0`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L227) **assignment_expression** `nTimeStart = timeGetTime()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L227) **call_expression** `timeGetTime()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L228) **for_statement** `for (;;)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L230) **assignment_expression** `nTimeStop = timeGetTime()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L230) **call_expression** `timeGetTime()`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L231) **binary_expression** `(nTimeStop - nTimeStart) > 1`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L231) **binary_expression** `nTimeStop - nTimeStart`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L231) **if_statement** `if ((nTimeStop - nTimeStart) > 1)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L233) **assignment_expression** `dwStartTicks = DetermineTimeStamp()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L233) **call_expression** `DetermineTimeStamp()`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L234) **break_statement** `break;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L237) **assignment_expression** `nTimeStart = nTimeStop`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L238) **for_statement** `for (;;)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L240) **assignment_expression** `nTimeStop = timeGetTime()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L240) **call_expression** `timeGetTime()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L241) **binary_expression** `(nTimeStop - nTimeStart) > 500`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L241) **binary_expression** `nTimeStop - nTimeStart`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L241) **if_statement** `if ((nTimeStop - nTimeStart) > 500) // one-half second`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L243) **assignment_expression** `dwEndTicks = DetermineTimeStamp()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L243) **call_expression** `DetermineTimeStamp()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L244) **break_statement** `break;`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L247) **assignment_expression** `dwTotalTicks = dwEndTicks - dwStartTicks`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L247) **binary_expression** `dwEndTicks - dwStartTicks`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L248) **assignment_expression** `dwCpuSpeed = dwTotalTicks / 500000`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L248) **binary_expression** `dwTotalTicks / 500000`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L249) **return_statement** `return (dwCpuSpeed);`

### CSystemInfo::GetCurrentDirectory — [L255–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L255-L260)

`int CSystemInfo::GetCurrentDirectory(DWORD nBufferLength, LPTSTR lpBuffer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L257) **binary_expression** `::GetCurrentDirectory(nBufferLength, lpBuffer) == 0`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L257) **call_expression** `::GetCurrentDirectory(nBufferLength, lpBuffer)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L257) **if_statement** `if (::GetCurrentDirectory(nBufferLength, lpBuffer) == 0)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L258) **return_statement** `return -1;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L259) **return_statement** `return 0;`

### CSystemInfo::GetAppPath — [L262–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L262-L295)

`CString CSystemInfo::GetAppPath ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L267) **init_declarator** `szPath[MAX_PATH] = {0}`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L268) **call_expression** `::AfxGetInstanceHandle()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L268) **call_expression** `GetModuleFileName(::AfxGetInstanceHandle(), szPath, MAX_PATH)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L269) **assignment_expression** `strCommandLine = szPath`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L271) **call_expression** `strCommandLine.IsEmpty()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L271) **if_statement** `if ( !strCommandLine.IsEmpty() )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L271) **unary_expression** `!strCommandLine.IsEmpty()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L273) **call_expression** `strCommandLine.ReverseFind ( "<string>" )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L273) **init_declarator** `dwFind = strCommandLine.ReverseFind ( "<string>" )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L274) **binary_expression** `dwFind != -1`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L274) **if_statement** `if ( dwFind != -1 )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L276) **assignment_expression** `strFullPath = strCommandLine.Left ( dwFind )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L276) **call_expression** `strCommandLine.Left ( dwFind )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L278) **call_expression** `strFullPath.IsEmpty()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L278) **if_statement** `if ( !strFullPath.IsEmpty() )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L278) **unary_expression** `!strFullPath.IsEmpty()`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L279) **binary_expression** `strFullPath.GetAt(0) == "<string>"`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L279) **call_expression** `strFullPath.GetAt(0)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L279) **if_statement** `if ( strFullPath.GetAt(0) == "<string>" )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L280) **assignment_expression** `strFullPath = strFullPath.Right ( strFullPath.GetLength() - 1 )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L280) **binary_expression** `strFullPath.GetLength() - 1`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L280) **call_expression** `strFullPath.GetLength()`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L280) **call_expression** `strFullPath.Right ( strFullPath.GetLength() - 1 )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L284) **binary_expression** `strFullPath.GetLength() < 4`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L284) **call_expression** `strFullPath.GetLength()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L284) **if_statement** `if (strFullPath.GetLength() < 4)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L286) **init_declarator** `szTest[MAX_PATH] = {0}`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L287) **call_expression** `::GetCurrentDirectory(MAX_PATH, szTest)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L289) **return_statement** `return strTest;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L293) **return_statement** `return strFullPath;`

### CSystemInfo::GetMemoryStatus — [L297–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L297-L303)

`MEMORYSTATUSEX CSystemInfo::GetMemoryStatus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L300) **assignment_expression** `statex.dwLength = sizeof (statex)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L300) **sizeof_expression** `sizeof (statex)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L301) **call_expression** `GlobalMemoryStatusEx (&statex)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L302) **return_statement** `return statex;`

### CSystemInfo::GetMemoryUsagePercent — [L305–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L305-L311)

`DWORD CSystemInfo::GetMemoryUsagePercent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L308) **assignment_expression** `statex.dwLength = sizeof (statex)`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L308) **sizeof_expression** `sizeof (statex)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L309) **call_expression** `GlobalMemoryStatusEx (&statex)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L310) **return_statement** `return statex.dwMemoryLoad;`

### CSystemInfo::GetMemoryPhysicalTotal — [L313–319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L313-L319)

`DWORDLONG CSystemInfo::GetMemoryPhysicalTotal()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L316) **assignment_expression** `statex.dwLength = sizeof (statex)`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L316) **sizeof_expression** `sizeof (statex)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L317) **call_expression** `GlobalMemoryStatusEx (&statex)`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L318) **return_statement** `return statex.ullTotalPhys;`

### CSystemInfo::GetMemoryPhysicalAvail — [L321–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L321-L327)

`DWORDLONG CSystemInfo::GetMemoryPhysicalAvail()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L324) **assignment_expression** `statex.dwLength = sizeof (statex)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L324) **sizeof_expression** `sizeof (statex)`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L325) **call_expression** `GlobalMemoryStatusEx (&statex)`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L326) **return_statement** `return statex.ullAvailPhys;`

### CSystemInfo::GetMemoryPhysicalUse — [L329–335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L329-L335)

`DWORDLONG CSystemInfo::GetMemoryPhysicalUse()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L332) **assignment_expression** `statex.dwLength = sizeof (statex)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L332) **sizeof_expression** `sizeof (statex)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L333) **call_expression** `GlobalMemoryStatusEx (&statex)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L334) **binary_expression** `statex.ullTotalPhys - statex.ullAvailPhys`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L334) **return_statement** `return (statex.ullTotalPhys - statex.ullAvailPhys);`

### CSystemInfo::GetMemoryVirtualTotal — [L337–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L337-L343)

`DWORDLONG CSystemInfo::GetMemoryVirtualTotal()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L340) **assignment_expression** `statex.dwLength = sizeof (statex)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L340) **sizeof_expression** `sizeof (statex)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L341) **call_expression** `GlobalMemoryStatusEx (&statex)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L342) **return_statement** `return statex.ullTotalVirtual;`

### CSystemInfo::GetMemoryVirtualAvail — [L345–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L345-L351)

`DWORDLONG CSystemInfo::GetMemoryVirtualAvail()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L348) **assignment_expression** `statex.dwLength = sizeof (statex)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L348) **sizeof_expression** `sizeof (statex)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L349) **call_expression** `GlobalMemoryStatusEx (&statex)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L350) **return_statement** `return statex.ullAvailVirtual;`

### CSystemInfo::GetMemoryVirtualUse — [L353–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L353-L359)

`DWORDLONG CSystemInfo::GetMemoryVirtualUse()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L356) **assignment_expression** `statex.dwLength = sizeof (statex)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L356) **sizeof_expression** `sizeof (statex)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L357) **call_expression** `GlobalMemoryStatusEx (&statex)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L358) **binary_expression** `statex.ullTotalVirtual - statex.ullAvailVirtual`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L358) **return_statement** `return (statex.ullTotalVirtual - statex.ullAvailVirtual);`

### CSystemInfo::SystemDown — [L394–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L394-L418)

`BOOL CSystemInfo::SystemDown(int nMethod)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L397) **assignment_expression** `os.dwOSVersionInfoSize = sizeof(OSVERSIONINFO)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L397) **sizeof_expression** `sizeof(OSVERSIONINFO)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L398) **call_expression** `GetVersionEx(&os)`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L399) **binary_expression** `os.dwPlatformId == VER_PLATFORM_WIN32_NT`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L399) **if_statement** `if (os.dwPlatformId == VER_PLATFORM_WIN32_NT)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L401) **binary_expression** `os.dwMajorVersion == 4`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L401) **if_statement** `if (os.dwMajorVersion == 4) // Microsoft Windows NT`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L404) **binary_expression** `(os.dwMajorVersion == 5) && (!os.dwMinorVersion)`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L404) **binary_expression** `os.dwMajorVersion == 5`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L404) **if_statement** `if ((os.dwMajorVersion == 5) && (!os.dwMinorVersion)) // Microsoft Windows 2000`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L404) **unary_expression** `!os.dwMinorVersion`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L407) **binary_expression** `(os.dwMajorVersion == 5) && (os.dwMinorVersion == 1)`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L407) **binary_expression** `os.dwMajorVersion == 5`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L407) **binary_expression** `os.dwMinorVersion == 1`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L407) **if_statement** `if ((os.dwMajorVersion == 5) && (os.dwMinorVersion == 1)) // Microsoft Windows XP`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L411) **binary_expression** `os.dwPlatformId == VER_PLATFORM_WIN32_WINDOWS`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L411) **if_statement** `if (os.dwPlatformId == VER_PLATFORM_WIN32_WINDOWS) // 95, 98, ME`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L417) **call_expression** `ExitWindowsEx(nMethod ,EWX_FORCE)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L417) **return_statement** `return ExitWindowsEx(nMethod ,EWX_FORCE);`

### CSystemInfo::SystemLogoff — [L420–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L420-L423)

`BOOL CSystemInfo::SystemLogoff()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L422) **call_expression** `SystemDown(EWX_LOGOFF)`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L422) **return_statement** `return SystemDown(EWX_LOGOFF);`

### CSystemInfo::SystemShutdown — [L425–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L425-L428)

`BOOL CSystemInfo::SystemShutdown()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L427) **call_expression** `SystemDown(EWX_SHUTDOWN)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L427) **return_statement** `return SystemDown(EWX_SHUTDOWN);`

### CSystemInfo::SystemReboot — [L430–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L430-L433)

`BOOL CSystemInfo::SystemReboot()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L432) **call_expression** `SystemDown(EWX_REBOOT)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L432) **return_statement** `return SystemDown(EWX_REBOOT);`

### CSystemInfo::SystemPoweroff — [L435–438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L435-L438)

`BOOL CSystemInfo::SystemPoweroff()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L437) **call_expression** `SystemDown(EWX_POWEROFF)`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L437) **return_statement** `return SystemDown(EWX_POWEROFF);`

## Call-name cross-reference candidates
- [`AfxGetInstanceHandle`](../../symbols/5a.md#sym-5a5a47b0fc6f1bbf82a9d00e3ac762c4de19c7b5): [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L268)
- [`CalculateCpuSpeed`](../../symbols/a1.md#sym-a13fb3f97226b8e7ca52a5e7de2b46e2c58fecbf): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L198)
- [`DetermineTimeStamp`](../../symbols/89.md#sym-89cc6f38975bdfac78b2d38e358abe4458269d14): [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L233), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L243)
- [`ExitWindowsEx`](../../symbols/ac.md#sym-ac067b046ca639c882646b3c2b2707cc3893fbe2): [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L417)
- [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L279)
- [`GetCurrentDirectory`](../../symbols/af.md#sym-af6bbe3b9efab796e0238091ad8e54ae3f221be3): [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L257), [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L287)
- [`GetCurrentProcess`](../../symbols/b4.md#sym-b4de6817d3b22d785568d6480b613c4b2520729a): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L188), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L189), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L201)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L280), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L284)
- [`GetModuleFileName`](../../symbols/f6.md#sym-f6e1b53a310c3df75ea3c1837d8874b8453cf73f): [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L268)
- [`GetPriorityClass`](../../symbols/9c.md#sym-9c59fa32c78fb9b06c2863c17cf8c08962c98dc4): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L188)
- [`GetSystemInfo`](../../symbols/5e.md#sym-5e49a4601ea1e7f173ef3688a00e242cf4068f27): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L21), [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L28), [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L35), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L42), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L49), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L57)
- [`GetVersionEx`](../../symbols/8e.md#sym-8e2d7330eb20343cd57e39d91012d3273515140b): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L114), [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L398)
- [`GlobalMemoryStatusEx`](../../symbols/42.md#sym-429829059e1bc109573d32a8dd6efcf06d58a54e): [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L301), [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L309), [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L317), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L325), [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L333), [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L341), [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L349), [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L357)
- [`HIBYTE`](../../symbols/ec.md#sym-ece62dae479a1ff1c5e61e64b4eb263d7c461616): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L43), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L64)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L271), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L278)
- [`LOBYTE`](../../symbols/96.md#sym-962c79ca1caf4b5177961c7d66d8955833269237): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L50)
- [`Left`](../../symbols/8a.md#sym-8ae1c34bd37fad49cc5f8e02da648a78e89c3ed8): [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L276)
- [`ReverseFind`](../../symbols/5c.md#sym-5cca197eaf2f00f98c538baf0d67a8553a9e7ceb): [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L273)
- [`Right`](../../symbols/95.md#sym-954daa8b00335c66e262106e01f7dc22b19a4372): [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L280)
- [`SetPriorityClass`](../../symbols/b6.md#sym-b6426e063c3f071e523cf1f92fccc3597a775baa): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L189), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L201)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L62), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L68), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L72), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L76), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L80), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L84), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L88), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L96), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L99), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L112), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L124), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L128), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L132), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L136), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L145), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L150), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L158), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L163), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L168), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L172)
- [`SystemDown`](../../symbols/d8.md#sym-d8e3ceaa2eac8b518c4eb9f0773ab7afa76f13e3): [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L422), [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L427), [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L432), [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L437)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L62), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L68), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L72), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L76), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L80), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L84), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L88), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L96), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L99), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L112), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L124), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L128), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L132), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L136), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L145), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L150), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L158), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L163), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L172)
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L107)
- [`timeGetTime`](../../symbols/53.md#sym-531e51d49a2dff868cc012e61ba7d104d928270d): [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L227), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L230), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L240)

## Lexical fallback (review macro or parser coverage)
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L54) `void CSystemInfo::GetProcessorName(char* szPname)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L104) `void CSystemInfo::GetOSName(char* szName)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L148) `else`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L161) `else`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L291) `else`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L414) `else`

## Parser issue locations
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L209) ERROR
- [L211–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp#L211-L213) ERROR
