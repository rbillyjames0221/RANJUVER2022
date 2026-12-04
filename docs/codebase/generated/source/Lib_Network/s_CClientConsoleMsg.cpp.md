# RanSource/Lib_Network/s_CClientConsoleMsg.cpp

Source: [RanSource/Lib_Network/s_CClientConsoleMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp)

- Encoding: `utf-8-sig`; lines: 172
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L3) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L5) `stdio.h` — external/unresolved
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L6) `s_CClientConsoleMsg.h` — relative-exact: [RanSource/Lib_Network/s_CClientConsoleMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L7) `strsafe.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L1–2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L1-L2) **preproc_def** `#define STRSAFE_LIB`
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L2-L3) **preproc_def** `#define STRSAFE_NO_DEPRECATE`
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L13-L14) **preproc_def** `#define new DEBUG_NEW`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L16) **declaration** `CClientConsoleMessage* CClientConsoleMessage::SelfInstance = NULL;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L1) `#define STRSAFE_LIB`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L2) `#define STRSAFE_NO_DEPRECATE`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L12) `#ifdef _DEBUG`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L13) `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L14) `#endif`

## Function list
- [L18–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L18-L23) `CClientConsoleMessage::CClientConsoleMessage(int nType)` → [`CClientConsoleMessage`](../../symbols/e7.md#sym-e72bb73bdd4547c924b52abc0efcf95a102ccbaf)
- [L25–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L25-L28) `CClientConsoleMessage::~CClientConsoleMessage()` → [`~CClientConsoleMessage`](../../symbols/e3.md#sym-e369bcabb3dcd395f8bf87109f0df34f912966e5)
- [L31–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L31-L36) `CClientConsoleMessage* CClientConsoleMessage::GetInstance()` → [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L38–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L38-L45) `void CClientConsoleMessage::ReleaseInstance()` → [`ReleaseInstance`](../../symbols/f0.md#sym-f00a5e45b4c0d24dc3b5433c47d477924cb021a4)
- [L48–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L48-L51) `void CClientConsoleMessage::LockOn()` → [`LockOn`](../../symbols/5d.md#sym-5d59ff7971f860c0ec54b3eebc4606846e852266)
- [L53–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L53-L56) `void CClientConsoleMessage::LockOff()` → [`LockOff`](../../symbols/bc.md#sym-bc63aef8991ad4bc2dc269881b4af4ac948d395d)
- [L58–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L58-L64) `void CClientConsoleMessage::SetControl(HWND hControl)` → [`SetControl`](../../symbols/6a.md#sym-6ad9fc2d4af224e1201d11fc31802beeea8d87af)
- [L66–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L66-L69) `HWND CClientConsoleMessage::GetControl(void)` → [`GetControl`](../../symbols/3a.md#sym-3a60864d8ed215b15928288a632aa08a94f98086)
- [L71–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L71-L84) `void CClientConsoleMessage::Write(const char* msg, ...)` → [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c)
- [L86–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L86-L103) `void CClientConsoleMessage::WriteWithTime(const char* msg, ...)` → [`WriteWithTime`](../../symbols/b8.md#sym-b8e0ed9fcfb99b424ded03234fa9701150ab7f5d)
- [L105–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L105-L154) `void CClientConsoleMessage::Write(int nType, const char* msg, ...)` → [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c)
- [L156–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L156-L172) `void CClientConsoleMessage::UpdateEditControl(char* sbuf)` → [`UpdateEditControl`](../../symbols/72.md#sym-72a4429ef883d097ca74176284887452283162d1)

### CClientConsoleMessage::CClientConsoleMessage — [L18–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L18-L23)

`CClientConsoleMessage::CClientConsoleMessage(int nType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L20) **call_expression** `::InitializeCriticalSection(&m_CriticalSection)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L21) **assignment_expression** `m_pEditBox = NULL`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L22) **assignment_expression** `nDefaultType = nType`

### CClientConsoleMessage::~CClientConsoleMessage — [L25–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L25-L28)

`CClientConsoleMessage::~CClientConsoleMessage()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L27) **call_expression** `::DeleteCriticalSection(&m_CriticalSection)`

### CClientConsoleMessage::GetInstance — [L31–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L31-L36)

`CClientConsoleMessage* CClientConsoleMessage::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L33) **binary_expression** `SelfInstance == NULL`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L33) **if_statement** `if (SelfInstance == NULL)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L34) **assignment_expression** `SelfInstance = new CClientConsoleMessage()`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L34) **new_expression** `new CClientConsoleMessage()`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L35) **return_statement** `return SelfInstance;`

### CClientConsoleMessage::ReleaseInstance — [L38–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L38-L45)

`void CClientConsoleMessage::ReleaseInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L40) **binary_expression** `SelfInstance != NULL`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L40) **if_statement** `if (SelfInstance != NULL)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L42) **delete_expression** `delete SelfInstance`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L43) **assignment_expression** `SelfInstance = NULL`

### CClientConsoleMessage::LockOn — [L48–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L48-L51)

`void CClientConsoleMessage::LockOn()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L50) **call_expression** `::EnterCriticalSection(&m_CriticalSection)`

### CClientConsoleMessage::LockOff — [L53–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L53-L56)

`void CClientConsoleMessage::LockOff()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L55) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`

### CClientConsoleMessage::SetControl — [L58–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L58-L64)

`void CClientConsoleMessage::SetControl(HWND hControl)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L60) **assignment_expression** `m_pEditBox = hControl`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L63) **binary_expression** `10 * 1024`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L63) **call_expression** `(WPARAM) (10 * 1024)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L63) **call_expression** `::SendMessage(m_pEditBox, EM_LIMITTEXT, (WPARAM) (10 * 1024), (LPARAM) 0)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L63) **cast_expression** `(LPARAM) 0`

### CClientConsoleMessage::GetControl — [L66–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L66-L69)

`HWND CClientConsoleMessage::GetControl(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L68) **return_statement** `return m_pEditBox;`

### CClientConsoleMessage::Write — [L71–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L71-L84)

`void CClientConsoleMessage::Write(const char* msg, ...)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L73) **init_declarator** `sbuf[C_BUFFER_SIZE] = {0}`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L78) **call_expression** `va_start(ap, msg)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L80) **call_expression** `StringCchVPrintf(sbuf, C_BUFFER_SIZE, msg, ap)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L81) **call_expression** `va_end(ap)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L83) **call_expression** `Write(C_MSG_CONSOLE, sbuf)`

### CClientConsoleMessage::WriteWithTime — [L86–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L86-L103)

`void CClientConsoleMessage::WriteWithTime(const char* msg, ...)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L88) **init_declarator** `sbuf[C_BUFFER_SIZE] = {0}`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L93) **call_expression** `va_start(ap, msg)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L95) **call_expression** `StringCchVPrintf(sbuf, C_BUFFER_SIZE, msg, ap)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L96) **call_expression** `va_end(ap)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L99) **call_expression** `CTime::GetCurrentTime()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L99) **init_declarator** `cTime = CTime::GetCurrentTime()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L100) **call_expression** `cTime.Format("<string>")`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L100) **init_declarator** `strTime = cTime.Format("<string>")`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L101) **binary_expression** `strTime + strTemp`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L101) **init_declarator** `strWrite = strTime + strTemp`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L102) **call_expression** `Write(C_MSG_CONSOLE, strWrite.GetString())`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L102) **call_expression** `strWrite.GetString()`

### CClientConsoleMessage::Write — [L105–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L105-L154)

`void CClientConsoleMessage::Write(int nType, const char* msg, ...)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L108) **init_declarator** `sbuf[C_BUFFER_SIZE] = {0}`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L110) **call_expression** `LockOn()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L115) **call_expression** `va_start(ap, msg)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L117) **call_expression** `StringCchVPrintf(sbuf, C_BUFFER_SIZE, msg, ap)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L118) **call_expression** `va_end(ap)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L120) **switch_statement** `switch(nType)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L122) **case_statement** `case C_MSG_CONSOLE`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L123) **call_expression** `UpdateEditControl(sbuf)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L124) **break_statement** `break;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L125) **case_statement** `case C_MSG_FILE`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L127) **break_statement** `break;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L128) **case_statement** `case C_MSG_FILE_CONSOLE`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L130) **call_expression** `UpdateEditControl(sbuf)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L131) **break_statement** `break;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L132) **case_statement** `case C_MSG_DB`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L134) **break_statement** `break;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L135) **case_statement** `case C_MSG_DB_FILE`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L138) **break_statement** `break;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L145) **case_statement** `case C_MSG_ALL`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L148) **call_expression** `UpdateEditControl(sbuf)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L149) **break_statement** `break;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L150) **case_statement** `default`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L151) **break_statement** `break;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L153) **call_expression** `LockOff()`

### CClientConsoleMessage::UpdateEditControl — [L156–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L156-L172)

`void CClientConsoleMessage::UpdateEditControl(char* sbuf)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L158) **if_statement** `if (!m_pEditBox)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L158) **return_statement** `return;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L158) **unary_expression** `!m_pEditBox`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L162) **binary_expression** `C_BUFFER_SIZE+3`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L162) **init_declarator** `TempBuffer[C_BUFFER_SIZE+3] = {0}`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L163) **call_expression** `::StringCchCopy(TempBuffer, C_BUFFER_SIZE, sbuf)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L164) **binary_expression** `C_BUFFER_SIZE+3`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L164) **call_expression** `::StringCchCat (TempBuffer, C_BUFFER_SIZE+3, "<string>")`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L166) **binary_expression** `(WPARAM) UINT_MAX-1`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L166) **call_expression** `::SendMessageTimeout(m_pEditBox, EM_SETSEL, (WPARAM) UINT_MAX-1, (LPARAM) UINT_MAX, SMTO_BLOCK, 15, &dwRetCode)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L166) **cast_expression** `(LPARAM) UINT_MAX`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L166) **cast_expression** `(WPARAM) UINT_MAX`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L167) **call_expression** `::SendMessageTimeout(m_pEditBox, EM_SCROLL, (WPARAM) SB_PAGEDOWN, (LPARAM) 0, SMTO_BLOCK, 15, &dwRetCode)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L167) **cast_expression** `(LPARAM) 0`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L167) **cast_expression** `(WPARAM) SB_PAGEDOWN`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L168) **call_expression** `::SendMessageTimeout(m_pEditBox, EM_SCROLLCARET,(WPARAM) 0, (LPARAM) 0, SMTO_BLOCK, 15, &dwRetCode)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L168) **cast_expression** `(LPARAM) 0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L168) **cast_expression** `(WPARAM) 0`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L169) **call_expression** `::SendMessageTimeout(m_pEditBox, EM_REPLACESEL, (WPARAM) FALSE, (LPARAM) TempBuffer, SMTO_BLOCK, 15, &dwRetCode)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L169) **cast_expression** `(LPARAM) TempBuffer`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L169) **cast_expression** `(WPARAM) FALSE`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L170) **call_expression** `::SendMessageTimeout(m_pEditBox, EM_LINESCROLL, (WPARAM) 0, (LPARAM) 1, SMTO_BLOCK, 15, &dwRetCode)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L170) **cast_expression** `(LPARAM) 1`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L170) **cast_expression** `(WPARAM) 0`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L171) **binary_expression** `(WPARAM) -1`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L171) **call_expression** `::SendMessageTimeout(m_pEditBox, EM_SETSEL, (WPARAM) -1, (LPARAM) UINT_MAX, SMTO_BLOCK, 15, &dwRetCode)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L171) **cast_expression** `(LPARAM) UINT_MAX`

## Global, member initializer and inline expression evidence
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L16) **init_declarator** `* CClientConsoleMessage::SelfInstance = NULL`

## Call-name cross-reference candidates
- [`DeleteCriticalSection`](../../symbols/c3.md#sym-c3deb9ae3a4fb2f2a3808ba083cc20819f585670): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L27)
- [`EnterCriticalSection`](../../symbols/ee.md#sym-ee988a94ce06a903a7e15fdcee158be2b72bdbd0): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L50)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L100)
- [`GetCurrentTime`](../../symbols/16.md#sym-16b39430f26563609bf8c1638441c269b636340d): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L99)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L102)
- [`InitializeCriticalSection`](../../symbols/a6.md#sym-a6e6dca0c3cf7cefd1bc2d438c51763c7bb09902): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L20)
- [`LeaveCriticalSection`](../../symbols/26.md#sym-262a4d36379fa349b233efe075332b0a78a9ed05): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L55)
- [`LockOff`](../../symbols/bc.md#sym-bc63aef8991ad4bc2dc269881b4af4ac948d395d): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L153)
- [`LockOn`](../../symbols/5d.md#sym-5d59ff7971f860c0ec54b3eebc4606846e852266): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L110)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L63)
- [`SendMessageTimeout`](../../symbols/38.md#sym-380f135ce6a49821e93fb42dea2200016b91161e): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L166), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L167), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L168), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L169), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L170), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L171)
- [`StringCchCat`](../../symbols/c0.md#sym-c0169d3e9036cb48ca8c934864ada28cc91a99f7): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L164)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L163)
- [`StringCchVPrintf`](../../symbols/f1.md#sym-f15ffe82878e85c968986362370a9afefad0f563): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L80), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L95), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L117)
- [`UpdateEditControl`](../../symbols/72.md#sym-72a4429ef883d097ca74176284887452283162d1): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L123), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L130), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L148)
- [`WPARAM`](../../symbols/43.md#sym-430f8d35dbcd6de24ccbd7d66bfdb1103a3b3b50): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L63)
- [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L83), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L102)
- [`va_end`](../../symbols/5a.md#sym-5a3ba1f41fca8224bf489cd8b80fbede9b391857): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L81), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L96), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L118)
- [`va_start`](../../symbols/de.md#sym-de59d14e3fe43a9f2e74cffa7e24dd9a0320e01d): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L78), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L93), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L115)

## Lexical fallback (review macro or parser coverage)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L31) `CClientConsoleMessage* CClientConsoleMessage::GetInstance()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L71) `void CClientConsoleMessage::Write(const char* msg, ...)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L86) `void CClientConsoleMessage::WriteWithTime(const char* msg, ...)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L105) `void CClientConsoleMessage::Write(int nType, const char* msg, ...)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp#L156) `void CClientConsoleMessage::UpdateEditControl(char* sbuf)`
