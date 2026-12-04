# RanSource/Lib_Network/s_CPatch.cpp

Source: [RanSource/Lib_Network/s_CPatch.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp)

- Encoding: `cp949`; lines: 294
- Parsed function definitions: 15; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L2) `s_CPatch.h` — relative-exact: [RanSource/Lib_Network/s_CPatch.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L3) `s_NetGlobal.h` — relative-exact: [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L4) `s_CClientConsoleMsg.h` — relative-exact: [RanSource/Lib_Network/s_CClientConsoleMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.h)

## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L7-L8) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L6) `#ifdef _DEBUG`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L7) `#define new DEBUG_NEW`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L8) `#endif`

## Function list
- [L10–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L10-L22) `CPatch::CPatch() : m_pIsession(NULL) , m_pConnect(NULL) , m_pFileSizeUL(NULL) , m_pReceivedUL(NULL) , m_pbForceTerminate(NULL) , m_bPassive(FALSE)` → [`CPatch`](../../symbols/c4.md#sym-c47e479c6764a02bea02023b93c38dea6b966dca)
- [L24–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L24-L30) `CPatch::~CPatch()` → [`~CPatch`](../../symbols/86.md#sym-8689fb1745db650a4dbe9b041344e187b3e37f96)
- [L32–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L32-L36) `void CPatch::SetProgressValue(ULONGLONG* pReceivedUL, ULONGLONG* pFileSizeUL)` → [`SetProgressValue`](../../symbols/ab.md#sym-ab473c9621f0a112925adb825a1d5db179add8f9)
- [L38–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L38-L41) `void CPatch::SetForceTerminateToggle ( BOOL* pForceTerminate )` → [`SetForceTerminateToggle`](../../symbols/3d.md#sym-3dbb1382c03f9e4614f0f5d00f7a9f63b0ac4510)
- [L43–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L43-L46) `void CPatch::SetServerName(const char* strName)` → [`SetServerName`](../../symbols/9a.md#sym-9a3ce47488cc0348f5405fe28c82c7130e5e142b)
- [L48–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L48-L51) `void CPatch::SetServerPort(int nPort)` → [`SetServerPort`](../../symbols/d0.md#sym-d06cb353f67e7021c610a78267b5b1e9b5b4402c)
- [L53–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L53-L56) `void CPatch::SetUserID(const char* strID)` → [`SetUserID`](../../symbols/22.md#sym-226455f042820f9df638ee8f9f4dbd9925cd7926)
- [L58–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L58-L61) `void CPatch::SetUserPass(const char* strPass)` → [`SetUserPass`](../../symbols/2a.md#sym-2ac1e1b9fea9b5385e6ffdc0116a2f744ddc6064)
- [L63–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L63-L69) `void CPatch::SetServer(const char* strName, int nPort, const char* strID, const char* strPass)` → [`SetServer`](../../symbols/ad.md#sym-ad4bb5c69f515aa444f353960a644a1af0b27b2b)
- [L71–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L71-L124) `int CPatch::Connect(const char* strName, int nPort, const char* strID, const char* strPass, BOOL bPassive)` → [`Connect`](../../symbols/b6.md#sym-b65463cb6a42a17de514acc4659f7fd331e0876a)
- [L126–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L126-L133) `void CPatch::DisConnect()` → [`DisConnect`](../../symbols/79.md#sym-7982e9a64fe87c2331fef943b047bd6d6eff5dfe)
- [L136–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L136-L166) `int CPatch::SetCurrentDirectory(LPCTSTR pstrDirName)` → [`SetCurrentDirectory`](../../symbols/36.md#sym-3639b5d5176fde39f64763d721cb8da5af8e8ac8)
- [L169–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L169-L179) `int CPatch::GetCurrentDirectory( LPTSTR pstrDirName, LPDWORD lpdwLen)` → [`GetCurrentDirectory`](../../symbols/af.md#sym-af6bbe3b9efab796e0238091ad8e54ae3f221be3)
- [L182–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L182-L289) `int CPatch::GetFile(const char* filename)` → [`GetFile`](../../symbols/50.md#sym-508b776a5f8040635d99f72531652964fc2cc0be)
- [L291–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L291-L294) `void CPatch::SetLocalDir( char* szLocalFullPath )` → [`SetLocalDir`](../../symbols/08.md#sym-08247d96bf5fe67b834872c863ce0d3bb66cd322)

### CPatch::CPatch — [L10–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L10-L22)

`CPatch::CPatch() : m_pIsession(NULL) , m_pConnect(NULL) , m_pFileSizeUL(NULL) , m_pReceivedUL(NULL) , m_pbForceTerminate(NULL) , m_bPassive(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L18) **binary_expression** `MAX_PATH+1`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L18) **binary_expression** `sizeof(char) * (MAX_PATH+1)`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L18) **call_expression** `::memset ( LocalFullPath, 0, sizeof(char) * (MAX_PATH+1) )`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L18) **sizeof_expression** `sizeof(char)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L19) **binary_expression** `MAX_FTP_SERVER_NAME+1`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L19) **binary_expression** `sizeof(char) * (MAX_FTP_SERVER_NAME+1)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L19) **call_expression** `::memset ( ServerName, 0, sizeof(char) * (MAX_FTP_SERVER_NAME+1))`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L19) **sizeof_expression** `sizeof(char)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L20) **binary_expression** `MAX_FTP_USER_ID+1`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L20) **binary_expression** `sizeof(char) * (MAX_FTP_USER_ID+1)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L20) **call_expression** `::memset ( UserID, 0, sizeof(char) * (MAX_FTP_USER_ID+1))`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L20) **sizeof_expression** `sizeof(char)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L21) **binary_expression** `MAX_FTP_PASSWORD+<number>`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L21) **binary_expression** `sizeof(char) *(MAX_FTP_PASSWORD+<number>)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L21) **call_expression** `::memset ( UserPass, <number>, sizeof(char) *(MAX_FTP_PASSWORD+<number>))`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L21) **sizeof_expression** `sizeof(char)`

### CPatch::~CPatch — [L24–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L24-L30)

`CPatch::~CPatch()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L26) **if_statement** `if (m_pConnect)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L27) **delete_expression** `delete m_pConnect`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L28) **if_statement** `if (m_pIsession)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L29) **delete_expression** `delete m_pIsession`

### CPatch::SetProgressValue — [L32–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L32-L36)

`void CPatch::SetProgressValue(ULONGLONG* pReceivedUL, ULONGLONG* pFileSizeUL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L34) **assignment_expression** `m_pReceivedUL = pReceivedUL`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L35) **assignment_expression** `m_pFileSizeUL = pFileSizeUL`

### CPatch::SetForceTerminateToggle — [L38–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L38-L41)

`void CPatch::SetForceTerminateToggle ( BOOL* pForceTerminate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L40) **assignment_expression** `m_pbForceTerminate = pForceTerminate`

### CPatch::SetServerName — [L43–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L43-L46)

`void CPatch::SetServerName(const char* strName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L45) **binary_expression** `MAX_FTP_SERVER_NAME+1`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L45) **call_expression** `StringCchCopy(ServerName, MAX_FTP_SERVER_NAME+1, strName)`

### CPatch::SetServerPort — [L48–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L48-L51)

`void CPatch::SetServerPort(int nPort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L50) **assignment_expression** `ServerPort = nPort`

### CPatch::SetUserID — [L53–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L53-L56)

`void CPatch::SetUserID(const char* strID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L55) **binary_expression** `MAX_FTP_USER_ID+1`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L55) **call_expression** `StringCchCopy(UserID, MAX_FTP_USER_ID+1, strID)`

### CPatch::SetUserPass — [L58–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L58-L61)

`void CPatch::SetUserPass(const char* strPass)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L60) **binary_expression** `MAX_FTP_PASSWORD+<number>`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L60) **call_expression** `StringCchCopy(UserPass, MAX_FTP_PASSWORD+<number>, strPass)`

### CPatch::SetServer — [L63–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L63-L69)

`void CPatch::SetServer(const char* strName, int nPort, const char* strID, const char* strPass)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L65) **call_expression** `SetServerName(strName)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L66) **call_expression** `SetServerPort(nPort)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L67) **call_expression** `SetUserID(strID)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L68) **call_expression** `SetUserPass(strPass)`

### CPatch::Connect — [L71–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L71-L124)

`int CPatch::Connect(const char* strName, int nPort, const char* strID, const char* strPass, BOOL bPassive)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L73) **call_expression** `SetServerName(strName)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L74) **call_expression** `SetServerPort(nPort)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L75) **call_expression** `SetUserID(strID)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L76) **call_expression** `SetUserPass(strPass)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L78) **assignment_expression** `m_bPassive = bPassive`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L80) **assignment_expression** `m_pIsession = new CInternetSession("<string>")`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L80) **new_expression** `new CInternetSession("<string>")`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L81) **binary_expression** `m_pIsession == NULL`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L81) **if_statement** `if (m_pIsession == NULL)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L83) **call_expression** `CDebugSet::ToLogFile("<string>")`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L84) **return_statement** `return NET_ERROR;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L87) **try_statement** `try`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L89) **if_statement** `if (m_bPassive)`
- [L92–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L92-L97) **assignment_expression** `m_pConnect = m_pIsession->GetFtpConnection( ServerName, UserID, UserPass, ServerPort, TRUE)`
- [L92–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L92-L97) **call_expression** `m_pIsession->GetFtpConnection( ServerName, UserID, UserPass, ServerPort, TRUE)`
- [L102–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L102-L107) **assignment_expression** `m_pConnect = m_pIsession->GetFtpConnection( ServerName, UserID, UserPass, ServerPort, FALSE)`
- [L102–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L102-L107) **call_expression** `m_pIsession->GetFtpConnection( ServerName, UserID, UserPass, ServerPort, FALSE)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L110) **catch_clause** `catch(CInternetException* pEx)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L115) **call_expression** `pEx->Delete()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L116) **call_expression** `m_pIsession->Close()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L117) **call_expression** `SAFE_DELETE(m_pIsession)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L118) **return_statement** `return NET_ERROR;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L120) **call_expression** `m_pConnect->GetCurrentDirectory(strFirstDir)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L121) **assignment_expression** `strCrtDir = strFirstDir`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L123) **return_statement** `return NET_OK;`

### CPatch::DisConnect — [L126–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L126-L133)

`void CPatch::DisConnect()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L128) **if_statement** `if ( m_pConnect )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L130) **call_expression** `m_pConnect->Close()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L131) **call_expression** `SAFE_DELETE(m_pConnect)`

### CPatch::SetCurrentDirectory — [L136–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L136-L166)

`int CPatch::SetCurrentDirectory(LPCTSTR pstrDirName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L138) **init_declarator** `nRetCode = 0`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L139) **if_statement** `if (m_pConnect)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L143) **assignment_expression** `strTemp = strTemp.MakeLower()`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L143) **call_expression** `strTemp.MakeLower()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L144) **binary_expression** `strFirstDir + "<string>"`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L144) **binary_expression** `strFirstDir + "<string>" + strTemp`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L144) **binary_expression** `strFirstDir + "<string>" + strTemp + "<string>"`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L144) **init_declarator** `strFullPath = strFirstDir + "<string>" + strTemp + "<string>"`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L146) **call_expression** `strFullPath.Replace("<string>", "<string>")`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L147) **call_expression** `strFullPath.Replace("<string>", "<string>")`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L150) **init_declarator** `nPos=0`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L152) **assignment_expression** `strToken = strFullPath.Tokenize("<string>", nPos)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L152) **call_expression** `strFullPath.Tokenize("<string>", nPos)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L153) **binary_expression** `strToken != "<string>"`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L153) **while_statement** `while (strToken != "<string>")`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L155) **call_expression** `m_pConnect->SetCurrentDirectory(strToken)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L156) **assignment_expression** `strToken = strFullPath.Tokenize("<string>", nPos)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L156) **call_expression** `strFullPath.Tokenize("<string>", nPos)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L158) **assignment_expression** `strCrtDir = strFullPath + "<string>"`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L158) **binary_expression** `strFullPath + "<string>"`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L159) **call_expression** `strCrtDir.Replace("<string>", "<string>")`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L162) **binary_expression** `nRetCode == 0`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L162) **if_statement** `if (nRetCode == 0)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L163) **return_statement** `return NET_ERROR;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L165) **return_statement** `return NET_OK;`

### CPatch::GetCurrentDirectory — [L169–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L169-L179)

`int CPatch::GetCurrentDirectory( LPTSTR pstrDirName, LPDWORD lpdwLen)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L171) **init_declarator** `nRetCode = 0`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L172) **if_statement** `if (m_pConnect)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L173) **assignment_expression** `nRetCode = GetCurrentDirectory(pstrDirName, lpdwLen)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L173) **call_expression** `GetCurrentDirectory(pstrDirName, lpdwLen)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L175) **binary_expression** `nRetCode == 0`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L175) **if_statement** `if (nRetCode == 0)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L176) **return_statement** `return NET_ERROR;`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L178) **return_statement** `return NET_OK;`

### CPatch::GetFile — [L182–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L182-L289)

`int CPatch::GetFile(const char* filename)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L184) **init_declarator** `nRetCode = 0`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L185) **init_declarator** `nPercent = 0`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L186) **init_declarator** `m_filesize = 0`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L187) **init_declarator** `hFile = NULL`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L188) **init_declarator** `m_iReadBufSize = 0`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L190) **init_declarator** `dwTbytes = 0`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L192) **init_declarator** `nBufSize = 1024`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L193) **init_declarator** `m_rBuf[1024] = {0}`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L196) **if_statement** `if ( !m_pbForceTerminate )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L196) **unary_expression** `!m_pbForceTerminate`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L198) **return_statement** `return NET_ERROR;`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L203) **init_declarator** `* pInternetFile = NULL`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L207) **assignment_expression** `strFullPath = strCrtDir + filename`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L207) **binary_expression** `strCrtDir + filename`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L209) **assignment_expression** `nRetCode = finder.FindFile(strFullPath, INTERNET_FLAG_RELOAD)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L209) **call_expression** `finder.FindFile(strFullPath, INTERNET_FLAG_RELOAD)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L211) **binary_expression** `nRetCode == 0`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L211) **if_statement** `if (nRetCode == 0)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L213) **call_expression** `finder.Close()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L214) **return_statement** `return NET_ERROR;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L216) **call_expression** `finder.FindNextFile()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L218) **try_statement** `try`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L220) **assignment_expression** `pInternetFile = m_pConnect->OpenFile(strFullPath, GENERIC_READ, FTP_TRANSFER_TYPE_BINARY, 1)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L220) **call_expression** `m_pConnect->OpenFile(strFullPath, GENERIC_READ, FTP_TRANSFER_TYPE_BINARY, 1)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L222) **catch_clause** `catch (CInternetException* pEx)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L224) **init_declarator** `szCause[255] = {0}`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L225) **call_expression** `pEx->GetErrorMessage(szCause, 255)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L226) **call_expression** `finder.Close()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L227) **delete_expression** `delete m_pIsession`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L228) **assignment_expression** `m_pIsession = NULL`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L229) **return_statement** `return NET_ERROR;`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L232) **binary_expression** `pInternetFile == NULL`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L232) **if_statement** `if (pInternetFile == NULL)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L234) **call_expression** `finder.Close()`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L235) **return_statement** `return NET_ERROR;`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L238) **assignment_expression** `m_filesize = finder.GetLength()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L238) **call_expression** `finder.GetLength()`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L239) **assignment_expression** `*m_pFileSizeUL = m_filesize`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L239) **if_statement** `if ( m_pFileSizeUL )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L242) **binary_expression** `MAX_PATH+1`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L242) **init_declarator** `szFullPathFile[MAX_PATH+1] = {0}`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L243) **binary_expression** `MAX_PATH+1`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L243) **call_expression** `StringCchCopy ( szFullPathFile, MAX_PATH+1, LocalFullPath )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L244) **binary_expression** `MAX_PATH+1`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L244) **call_expression** `StringCchCat ( szFullPathFile, MAX_PATH+1, filename )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L245) **assignment_expression** `hFile = ::CreateFile(szFullPathFile, GENERIC_WRITE, NULL, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L245) **call_expression** `::CreateFile(szFullPathFile, GENERIC_WRITE, NULL, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L247) **try_statement** `try`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L249) **while_statement** `while ( 1 )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L252) **binary_expression** `m_pbForceTerminate && *m_pbForceTerminate`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L252) **if_statement** `if ( m_pbForceTerminate && *m_pbForceTerminate )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L252) **return_statement** `return NET_OK;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L254) **call_expression** `pInternetFile->SetWriteBufferSize(nBufSize)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L255) **call_expression** `pInternetFile->SetReadBufferSize(nBufSize)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L258) **assignment_expression** `m_iReadBufSize = pInternetFile->Read(m_rBuf, nBufSize)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L258) **call_expression** `pInternetFile->Read(m_rBuf, nBufSize)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L260) **binary_expression** `m_iReadBufSize == 0`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L260) **if_statement** `if (m_iReadBufSize == 0)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L263) **break_statement** `break;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L268) **call_expression** `WriteFile(hFile, m_rBuf, m_iReadBufSize, &dwWritten, NULL)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L269) **assignment_expression** `dwTbytes += dwWritten`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L271) **assignment_expression** `*m_pReceivedUL = dwTbytes`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L271) **if_statement** `if ( m_pReceivedUL )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L273) **call_expression** `Sleep( 0 )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L276) **catch_clause** `catch (CInternetException* pEx)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L278) **init_declarator** `szCause[255] = {0}`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L279) **call_expression** `pEx->GetErrorMessage(szCause, 255)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L283) **call_expression** `CloseHandle(hFile)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L284) **call_expression** `pInternetFile->Close()`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L285) **call_expression** `finder.Close()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L286) **delete_expression** `delete pInternetFile`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L288) **return_statement** `return NET_OK;`

### CPatch::SetLocalDir — [L291–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L291-L294)

`void CPatch::SetLocalDir( char* szLocalFullPath )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L293) **binary_expression** `MAX_PATH+1`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L293) **call_expression** `StringCchCopy ( LocalFullPath, MAX_PATH+1, szLocalFullPath )`

## Call-name cross-reference candidates
- [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L116), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L130), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L213), [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L226), [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L234), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L284), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L285)
- [`CloseHandle`](../../symbols/7c.md#sym-7c376981e20d6d653e0df1db5c58fa5d8bb42c5c): [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L283)
- [`CreateFile`](../../symbols/8f.md#sym-8f40f57f9492b3e48f797cfcaf50c07df2a5569c): [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L245)
- [`Delete`](../../symbols/f6.md#sym-f6fdbe48dc54dd86f63097a03bd24094dedd713a): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L115)
- [`FindFile`](../../symbols/7d.md#sym-7d9ce6d8f35145b461b3fc7ce0395c3e93dab5a9): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L209)
- [`FindNextFile`](../../symbols/b6.md#sym-b6007b1f3b33b43d89e3f59b1b4a90997edf619e): [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L216)
- [`GetCurrentDirectory`](../../symbols/af.md#sym-af6bbe3b9efab796e0238091ad8e54ae3f221be3): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L120), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L173)
- [`GetErrorMessage`](../../symbols/63.md#sym-6310da54b9435d8290eb4434f495bcdf7f30bcd7): [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L225), [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L279)
- [`GetFtpConnection`](../../symbols/e9.md#sym-e976c3d46eaccdd10dec31038c92ce06312f0f0e): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L92), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L102)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L238)
- [`MakeLower`](../../symbols/ff.md#sym-ffce9cf4e2150954e54a7fff9ce4ae4b1906f717): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L143)
- [`OpenFile`](../../symbols/f8.md#sym-f89511e6449f4d72c17e5b2730171b3d593b5ed7): [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L220)
- [`Read`](../../symbols/85.md#sym-852b438f91ad9eb2cdd84419a675a216d543c687): [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L258)
- [`Replace`](../../symbols/a7.md#sym-a7cf7b25a703b308887c7f1d100c4326ef20ac46): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L146), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L147), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L159)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L117), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L131)
- [`SetCurrentDirectory`](../../symbols/36.md#sym-3639b5d5176fde39f64763d721cb8da5af8e8ac8): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L155)
- [`SetReadBufferSize`](../../symbols/b2.md#sym-b20f0c72a18edefe08742ac6f0247301a4ebffba): [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L255)
- [`SetServerName`](../../symbols/9a.md#sym-9a3ce47488cc0348f5405fe28c82c7130e5e142b): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L65), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L73)
- [`SetServerPort`](../../symbols/d0.md#sym-d06cb353f67e7021c610a78267b5b1e9b5b4402c): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L66), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L74)
- [`SetUserID`](../../symbols/22.md#sym-226455f042820f9df638ee8f9f4dbd9925cd7926): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L67), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L75)
- [`SetUserPass`](../../symbols/2a.md#sym-2ac1e1b9fea9b5385e6ffdc0116a2f744ddc6064): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L68), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L76)
- [`SetWriteBufferSize`](../../symbols/55.md#sym-55c075250972280d298c4e6d8d77614dea21e1de): [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L254)
- [`Sleep`](../../symbols/3c.md#sym-3cac34e674464c2b62286054cd9a2d2c81149efc): [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L273)
- [`StringCchCat`](../../symbols/c0.md#sym-c0169d3e9036cb48ca8c934864ada28cc91a99f7): [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L244)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L45), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L55), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L60), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L243), [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L293)
- [`ToLogFile`](../../symbols/d6.md#sym-d619bc04f4eb61ab12a650c79390c4fad340411a): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L83)
- [`Tokenize`](../../symbols/fd.md#sym-fd823535e3950af590f175e07c14e52e3bdf0e7e): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L152), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L156)
- [`WriteFile`](../../symbols/94.md#sym-94dee2fafe1d10d5ce6db659eb0c0fcb3d5842be): [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L268)
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L18), [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L19), [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L20), [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L21)

## Lexical fallback (review macro or parser coverage)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L32) `void CPatch::SetProgressValue(ULONGLONG* pReceivedUL, ULONGLONG* pFileSizeUL)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L38) `void CPatch::SetForceTerminateToggle ( BOOL* pForceTerminate )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L43) `void CPatch::SetServerName(const char* strName)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L53) `void CPatch::SetUserID(const char* strID)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L58) `void CPatch::SetUserPass(const char* strPass)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L63) `void CPatch::SetServer(const char* strName, int nPort, const char* strID, const char* strPass)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L71) `int CPatch::Connect(const char* strName, int nPort, const char* strID, const char* strPass, BOOL bPassive)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L99) `else`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L164) `else`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L177) `else`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L182) `int CPatch::GetFile(const char* filename)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L265) `else`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp#L291) `void CPatch::SetLocalDir( char* szLocalFullPath )`
