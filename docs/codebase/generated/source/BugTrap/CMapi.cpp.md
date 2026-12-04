# RanSource/BugTrap/CMapi.cpp

Source: [RanSource/BugTrap/CMapi.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp)

- Encoding: `utf-8-sig`; lines: 538
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L18) `CMapi.h` — relative-exact: [RanSource/BugTrap/CMapi.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L19) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)

## Types, fields, declarations, enumerators and macros
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L22-L23) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L21) `#ifdef _DEBUG`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L22) `#define new DEBUG_NEW`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L23) `#endif`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L114) `#ifdef _UNICODE`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L126) `#else`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L129) `#endif`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L190) `#ifdef _UNICODE`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L194) `#else`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L196) `#endif`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L235) `#ifdef _UNICODE`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L238) `#else`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L240) `#endif`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L243) `#ifdef _UNICODE`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L246) `#else`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L248) `#endif`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L254) `#ifdef _UNICODE`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L257) `#else`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L259) `#endif`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L262) `#ifdef _UNICODE`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L265) `#else`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L267) `#endif`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L299) `#ifdef _UNICODE`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L301) `#else`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L303) `#endif`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L307) `#ifdef _UNICODE`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L309) `#else`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L311) `#endif`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L400) `#ifdef _UNICODE`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L402) `#else`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L404) `#endif`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L408) `#ifdef _UNICODE`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L410) `#else`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L412) `#endif`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L417) `#ifdef _UNICODE`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L419) `#else`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L421) `#endif`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L425) `#ifdef _UNICODE`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L427) `#else`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L429) `#endif`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L440) `#ifdef _UNICODE`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L445) `#ifdef _UNICODE`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L447) `#else`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L449) `#endif`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L465) `#ifdef _UNICODE`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L467) `#else`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L469) `#endif`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L480) `#else`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L483) `#endif`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L532) `#ifdef _UNICODE`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L535) `#endif`

## Function list
- [L25–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L25-L29) `CMapiSession::CMapiSession(void)` → [`CMapiSession`](../../symbols/50.md#sym-50aeba5733c0335c1595bf3c87c2d670a0b75c49)
- [L31–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L31-L37) `CMapiSession::~CMapiSession(void)` → [`~CMapiSession`](../../symbols/4a.md#sym-4a15dd42dca238565accee1713504b30fc51de00)
- [L39–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L39-L64) `void CMapiSession::Initialise(void)` → [`Initialise`](../../symbols/15.md#sym-1504d9457538e58618c8bc24d4a7a89e07fc0c54)
- [L66–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L66-L74) `void CMapiSession::Deinitialise(void)` → [`Deinitialise`](../../symbols/6f.md#sym-6fd133bb8ebc1e8dffbd2e21fe78116ba68aa991)
- [L79–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L79-L91) `BOOL CMapiSession::Logon(void)` → [`Logon`](../../symbols/37.md#sym-37ae775ac82c5b361e92a042deb10f5fe5a8e267)
- [L99–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L99-L135) `BOOL CMapiSession::Logon(PCTSTR pszProfileName, PCTSTR pszPassword, BOOL bNewSession)` → [`Logon`](../../symbols/37.md#sym-37ae775ac82c5b361e92a042deb10f5fe5a8e267)
- [L142–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L142-L159) `BOOL CMapiSession::Logon(HWND hwndParent, BOOL bNewSession)` → [`Logon`](../../symbols/37.md#sym-37ae775ac82c5b361e92a042deb10f5fe5a8e267)
- [L164–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L164-L178) `BOOL CMapiSession::Logoff(void)` → [`Logoff`](../../symbols/61.md#sym-617a0df48ce7bcc76f0619c86c4e33c3b8c75989)
- [L185–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L185-L201) `BOOL CMapiSession::Resolve(const CStrHolder& strName, lpMapiRecipDesc& lpRecip)` → [`Resolve`](../../symbols/ac.md#sym-ac7f958cc028becfb4b2bec9c474bd2d5e8b6095)
- [L207–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L207-L216) `BOOL CMapiSession::FreeBuffer(PVOID pBuffer)` → [`FreeBuffer`](../../symbols/bc.md#sym-bca5861fe62de7f27a83caf4a642faf17f5206c4)
- [L223–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L223-L315) `void CMapiSession::InitRecipient(ULONG ulRecipClass, MapiRecipDesc& rRecipDesc, const CStrHolder& strName)` → [`InitRecipient`](../../symbols/b4.md#sym-b4a311d5fc365f495d235f5be9af8c7c248937c3)
- [L323–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L323-L328) `void CMapiSession::InitRecipients(ULONG ulRecipClass, lpMapiRecipDesc lpRecips, size_t& nRecipIndex, const CArray<CStrHolder>& arrRecipients)` → [`InitRecipients`](../../symbols/cd.md#sym-cd911acecfcb48c82df8ae6c00139b663ac6e33d)
- [L337–538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L337-L538) `BOOL CMapiSession::Send(const CMapiMessage& rMessage, BOOL bShowMessageEditor, HWND hwndParent, BOOL bNewSession)` → [`Send`](../../symbols/9b.md#sym-9bc2575c3930437e80555f78757b783c842e8e66)

### CMapiSession::CMapiSession — [L25–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L25-L29)

`CMapiSession::CMapiSession(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L27) **call_expression** `ZeroMemory(this, sizeof(*this))`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L27) **sizeof_expression** `sizeof(*this)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L28) **call_expression** `Initialise()`

### CMapiSession::~CMapiSession — [L31–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L31-L37)

`CMapiSession::~CMapiSession(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L34) **call_expression** `Logoff()`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L36) **call_expression** `Deinitialise()`

### CMapiSession::Initialise — [L39–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L39-L64)

`void CMapiSession::Initialise(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L43) **binary_expression** `GetProfileInt(_T("<string>"), _T("<string>"), 0) != 0`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L43) **call_expression** `GetProfileInt(_T("<string>"), _T("<string>"), 0)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L43) **call_expression** `_T("<string>")`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L43) **if_statement** `if (GetProfileInt(_T("<string>"), _T("<string>"), 0) != 0)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L46) **assignment_expression** `m_hMapi = LoadLibrary(_T("<string>"))`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L46) **call_expression** `LoadLibrary(_T("<string>"))`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L46) **call_expression** `_T("<string>")`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L47) **if_statement** `if (m_hMapi)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L49) **assignment_expression** `m_pfnMAPILogon = (LPMAPILOGON) GetProcAddress(m_hMapi, "<string>")`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L49) **call_expression** `GetProcAddress(m_hMapi, "<string>")`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L49) **cast_expression** `(LPMAPILOGON) GetProcAddress(m_hMapi, "<string>")`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L50) **assignment_expression** `m_pfnMAPILogoff = (LPMAPILOGOFF) GetProcAddress(m_hMapi, "<string>")`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L50) **call_expression** `GetProcAddress(m_hMapi, "<string>")`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L50) **cast_expression** `(LPMAPILOGOFF) GetProcAddress(m_hMapi, "<string>")`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L51) **assignment_expression** `m_pfnMAPISendMail = (LPMAPISENDMAIL) GetProcAddress(m_hMapi, "<string>")`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L51) **call_expression** `GetProcAddress(m_hMapi, "<string>")`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L51) **cast_expression** `(LPMAPISENDMAIL) GetProcAddress(m_hMapi, "<string>")`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L52) **assignment_expression** `m_pfnMAPIResolveName = (LPMAPIRESOLVENAME) GetProcAddress(m_hMapi, "<string>")`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L52) **call_expression** `GetProcAddress(m_hMapi, "<string>")`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L52) **cast_expression** `(LPMAPIRESOLVENAME) GetProcAddress(m_hMapi, "<string>")`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L53) **assignment_expression** `m_pfnMAPIFreeBuffer = (LPMAPIFREEBUFFER) GetProcAddress(m_hMapi, "<string>")`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L53) **call_expression** `GetProcAddress(m_hMapi, "<string>")`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L53) **cast_expression** `(LPMAPIFREEBUFFER) GetProcAddress(m_hMapi, "<string>")`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L56) **binary_expression** `m_pfnMAPILogon == NULL`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L56) **if_statement** `if (m_pfnMAPILogon == NULL \|\| m_pfnMAPILogoff == NULL \|\| m_pfnMAPISendMail == NULL \|\| m_pfnMAPIResolveName == NULL \|\| m_pfnMAPIFreeBuffer == NULL)`
- [L56–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L56-L57) **binary_expression** `m_pfnMAPILogon == NULL \|\| m_pfnMAPILogoff == NULL`
- [L56–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L56-L58) **binary_expression** `m_pfnMAPILogon == NULL \|\| m_pfnMAPILogoff == NULL \|\| m_pfnMAPISendMail == NULL`
- [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L56-L59) **binary_expression** `m_pfnMAPILogon == NULL \|\| m_pfnMAPILogoff == NULL \|\| m_pfnMAPISendMail == NULL \|\| m_pfnMAPIResolveName == NULL`
- [L56–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L56-L60) **binary_expression** `m_pfnMAPILogon == NULL \|\| m_pfnMAPILogoff == NULL \|\| m_pfnMAPISendMail == NULL \|\| m_pfnMAPIResolveName == NULL \|\| m_pfnMAPIFreeBuffer == NULL`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L57) **binary_expression** `m_pfnMAPILogoff == NULL`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L58) **binary_expression** `m_pfnMAPISendMail == NULL`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L59) **binary_expression** `m_pfnMAPIResolveName == NULL`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L60) **binary_expression** `m_pfnMAPIFreeBuffer == NULL`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L61) **call_expression** `Deinitialise()`

### CMapiSession::Deinitialise — [L66–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L66-L74)

`void CMapiSession::Deinitialise(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L68) **if_statement** `if (m_hMapi)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L71) **call_expression** `FreeLibrary(m_hMapi)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L72) **call_expression** `ZeroMemory(this, sizeof(*this))`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L72) **sizeof_expression** `sizeof(*this)`

### CMapiSession::Logon — [L79–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L79-L91)

`BOOL CMapiSession::Logon(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L81) **call_expression** `MapiInstalled()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L81) **if_statement** `if (! MapiInstalled())`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L81) **unary_expression** `! MapiInstalled()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L82) **return_statement** `return FALSE;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L85) **call_expression** `Logoff()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L88) **assignment_expression** `m_ulLastError = m_pfnMAPILogon(0, NULL, NULL, 0, 0, &m_hSession)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L88) **call_expression** `m_pfnMAPILogon(0, NULL, NULL, 0, 0, &m_hSession)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L89) **binary_expression** `m_ulLastError == SUCCESS_SUCCESS`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L89) **call_expression** `_ASSERTE(m_ulLastError == SUCCESS_SUCCESS)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L90) **binary_expression** `m_ulLastError == SUCCESS_SUCCESS`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L90) **return_statement** `return (m_ulLastError == SUCCESS_SUCCESS);`

### CMapiSession::Logon — [L99–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L99-L135)

`BOOL CMapiSession::Logon(PCTSTR pszProfileName, PCTSTR pszPassword, BOOL bNewSession)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L101) **binary_expression** `! MapiInstalled() \|\| pszProfileName == NULL`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L101) **binary_expression** `! MapiInstalled() \|\| pszProfileName == NULL \|\| *pszProfileName == _T("<string>")`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L101) **binary_expression** `*pszProfileName == _T("<string>")`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L101) **binary_expression** `pszProfileName == NULL`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L101) **call_expression** `MapiInstalled()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L101) **call_expression** `_T("<string>")`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L101) **if_statement** `if (! MapiInstalled() \|\| pszProfileName == NULL \|\| *pszProfileName == _T("<string>"))`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L101) **unary_expression** `! MapiInstalled()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L102) **return_statement** `return FALSE;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L105) **call_expression** `Logoff()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L108) **init_declarator** `flags = 0`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L109) **if_statement** `if (bNewSession)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L110) **assignment_expression** `flags \|= MAPI_NEW_SESSION`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L116) **if_statement** `if (pszProfileName)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L117) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszProfileName, -1, szProfileNameA, countof(szProfileNameA), NULL, NULL)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L117) **call_expression** `countof(szProfileNameA)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L119) **assignment_expression** `*szProfileNameA = "<string>"`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L120) **if_statement** `if (pszPassword)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L121) **call_expression** `WideCharToMultiByte(CP_ACP, <number>, pszPassword, -<number>, szPasswordA, countof(szPasswordA), NULL, NULL)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L121) **call_expression** `countof(szPasswordA)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L123) **assignment_expression** `*szPasswordA = "<string>"`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L124) **assignment_expression** `pszProfileName2 = szProfileNameA`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L125) **assignment_expression** `pszPassword2 = szPasswordA`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L127) **assignment_expression** `pszProfileName2 = pszProfileName`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L128) **assignment_expression** `pszPassword2 = pszPassword`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L132) **assignment_expression** `m_ulLastError = m_pfnMAPILogon(<number>, (PSTR)pszProfileName2, (PSTR)pszPassword2, flags, <number>, &m_hSession)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L132) **call_expression** `m_pfnMAPILogon(<number>, (PSTR)pszProfileName2, (PSTR)pszPassword2, flags, <number>, &m_hSession)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L132) **cast_expression** `(PSTR)pszPassword2`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L132) **cast_expression** `(PSTR)pszProfileName2`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L133) **binary_expression** `m_ulLastError == SUCCESS_SUCCESS`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L133) **call_expression** `_ASSERTE(m_ulLastError == SUCCESS_SUCCESS)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L134) **binary_expression** `m_ulLastError == SUCCESS_SUCCESS`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L134) **return_statement** `return (m_ulLastError == SUCCESS_SUCCESS);`

### CMapiSession::Logon — [L142–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L142-L159)

`BOOL CMapiSession::Logon(HWND hwndParent, BOOL bNewSession)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L144) **call_expression** `MapiInstalled()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L144) **if_statement** `if (! MapiInstalled())`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L144) **unary_expression** `! MapiInstalled()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L145) **return_statement** `return FALSE;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L148) **call_expression** `Logoff()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L151) **init_declarator** `flags = MAPI_LOGON_UI`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L152) **if_statement** `if (bNewSession)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L153) **assignment_expression** `flags \|= MAPI_NEW_SESSION`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L156) **assignment_expression** `m_ulLastError = m_pfnMAPILogon((ULONG)hwndParent, NULL, NULL, flags, 0, &m_hSession)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L156) **call_expression** `m_pfnMAPILogon((ULONG)hwndParent, NULL, NULL, flags, 0, &m_hSession)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L156) **cast_expression** `(ULONG)hwndParent`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L157) **binary_expression** `m_ulLastError == SUCCESS_SUCCESS`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L157) **call_expression** `_ASSERTE(m_ulLastError == SUCCESS_SUCCESS)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L158) **binary_expression** `m_ulLastError == SUCCESS_SUCCESS`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L158) **return_statement** `return (m_ulLastError == SUCCESS_SUCCESS);`

### CMapiSession::Logoff — [L164–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L164-L178)

`BOOL CMapiSession::Logoff(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L166) **call_expression** `MapiInstalled()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L166) **if_statement** `if (! MapiInstalled())`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L166) **unary_expression** `! MapiInstalled()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L167) **return_statement** `return FALSE;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L169) **if_statement** `if (m_hSession)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L172) **assignment_expression** `m_ulLastError = m_pfnMAPILogoff(m_hSession, 0, 0, 0)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L172) **call_expression** `m_pfnMAPILogoff(m_hSession, 0, 0, 0)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L173) **binary_expression** `m_ulLastError == SUCCESS_SUCCESS`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L173) **call_expression** `_ASSERTE(m_ulLastError == SUCCESS_SUCCESS)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L174) **assignment_expression** `m_hSession = NULL`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L177) **return_statement** `return TRUE;`

### CMapiSession::Resolve — [L185–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L185-L201)

`BOOL CMapiSession::Resolve(const CStrHolder& strName, lpMapiRecipDesc& lpRecip)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L187) **binary_expression** `! MapiInstalled() \|\| ! LoggedOn()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L187) **binary_expression** `! MapiInstalled() \|\| ! LoggedOn() \|\| strName.IsEmpty()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L187) **call_expression** `LoggedOn()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L187) **call_expression** `MapiInstalled()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L187) **call_expression** `strName.IsEmpty()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L187) **if_statement** `if (! MapiInstalled() \|\| ! LoggedOn() \|\| strName.IsEmpty())`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L187) **unary_expression** `! LoggedOn()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L187) **unary_expression** `! MapiInstalled()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L188) **return_statement** `return FALSE;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L192) **call_expression** `WideCharToMultiByte(CP_ACP, 0, strName, -1, szNameA, countof(szNameA), NULL, NULL)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L192) **call_expression** `countof(szNameA)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L193) **init_declarator** `pszName = szNameA`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L195) **init_declarator** `pszName = strName`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L198) **assignment_expression** `m_ulLastError = m_pfnMAPIResolveName(m_hSession, 0, (PSTR)pszName, 0, 0, &lpRecip)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L198) **call_expression** `m_pfnMAPIResolveName(m_hSession, 0, (PSTR)pszName, 0, 0, &lpRecip)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L198) **cast_expression** `(PSTR)pszName`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L199) **binary_expression** `m_ulLastError == SUCCESS_SUCCESS`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L199) **call_expression** `_ASSERTE(m_ulLastError == SUCCESS_SUCCESS)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L200) **binary_expression** `m_ulLastError == SUCCESS_SUCCESS`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L200) **return_statement** `return (m_ulLastError == SUCCESS_SUCCESS);`

### CMapiSession::FreeBuffer — [L207–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L207-L216)

`BOOL CMapiSession::FreeBuffer(PVOID pBuffer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L209) **call_expression** `MapiInstalled()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L209) **if_statement** `if (! MapiInstalled())`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L209) **unary_expression** `! MapiInstalled()`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L210) **return_statement** `return FALSE;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L211) **binary_expression** `pBuffer == NULL`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L211) **if_statement** `if (pBuffer == NULL)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L212) **return_statement** `return TRUE;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L213) **assignment_expression** `m_ulLastError = m_pfnMAPIFreeBuffer(pBuffer)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L213) **call_expression** `m_pfnMAPIFreeBuffer(pBuffer)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L214) **binary_expression** `m_ulLastError == SUCCESS_SUCCESS`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L214) **call_expression** `_ASSERTE(m_ulLastError == SUCCESS_SUCCESS)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L215) **binary_expression** `m_ulLastError == SUCCESS_SUCCESS`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L215) **return_statement** `return (m_ulLastError == SUCCESS_SUCCESS);`

### CMapiSession::InitRecipient — [L223–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L223-L315)

`void CMapiSession::InitRecipient(ULONG ulRecipClass, MapiRecipDesc& rRecipDesc, const CStrHolder& strName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L225) **init_declarator** `pszName = strName`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L227) **assignment_expression** `rRecipDesc.ulRecipClass = ulRecipClass`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L230) **assignment_expression** `pszBracket1 = _tcschr(pszName, _T("<string>"))`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L230) **binary_expression** `(pszBracket1 = _tcschr(pszName, _T("<string>"))) != NULL`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L230) **call_expression** `_T("<string>")`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L230) **call_expression** `_tcschr(pszName, _T("<string>"))`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L230) **if_statement** `if ((pszBracket1 = _tcschr(pszName, _T("<string>"))) != NULL && (pszBracket2 = _tcschr(pszBracket1 + 1, _T("<string>"))) != NULL)`
- [L230–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L230-L231) **binary_expression** `(pszBracket1 = _tcschr(pszName, _T("<string>"))) != NULL && (pszBracket2 = _tcschr(pszBracket1 + 1, _T("<string>"))) != NULL`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L231) **assignment_expression** `pszBracket2 = _tcschr(pszBracket1 + 1, _T("<string>"))`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L231) **binary_expression** `(pszBracket2 = _tcschr(pszBracket1 + 1, _T("<string>"))) != NULL`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L231) **binary_expression** `pszBracket1 + 1`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L231) **call_expression** `_T("<string>")`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L231) **call_expression** `_tcschr(pszBracket1 + 1, _T("<string>"))`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L234) **binary_expression** `pszBracket1 - pszName`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L234) **init_declarator** `nLength = pszBracket1 - pszName`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L236) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszName, (int)nLength, NULL, 0, NULL, NULL)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L236) **cast_expression** `(int)nLength`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L236) **init_declarator** `nLengthA = WideCharToMultiByte(CP_ACP, 0, pszName, (int)nLength, NULL, 0, NULL, NULL)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L237) **assignment_expression** `rRecipDesc.lpszName = new CHAR[nLengthA + 1]`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L237) **binary_expression** `nLengthA + 1`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L237) **new_expression** `new CHAR[nLengthA + 1]`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L239) **assignment_expression** `rRecipDesc.lpszName = new CHAR[nLength + 1]`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L239) **binary_expression** `nLength + 1`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L239) **new_expression** `new CHAR[nLength + 1]`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L241) **if_statement** `if (rRecipDesc.lpszName)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L244) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszName, (int)nLength, rRecipDesc.lpszName, nLengthA, NULL, NULL)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L244) **cast_expression** `(int)nLength`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L245) **assignment_expression** `rRecipDesc.lpszName[nLengthA] = "<string>"`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L247) **binary_expression** `nLength + 1`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L247) **call_expression** `strcpy_s(rRecipDesc.lpszName, nLength + 1, pszName)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L249) **call_expression** `TrimSpacesA(rRecipDesc.lpszName)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L252) **binary_expression** `pszBracket1 + 1`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L252) **init_declarator** `pszAddress = pszBracket1 + 1`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L253) **assignment_expression** `nLength = pszBracket2 - pszAddress`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L253) **binary_expression** `pszBracket2 - pszAddress`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L255) **assignment_expression** `nLengthA = WideCharToMultiByte(CP_ACP, 0, pszAddress, (int)nLength, NULL, 0, NULL, NULL)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L255) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszAddress, (int)nLength, NULL, 0, NULL, NULL)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L255) **cast_expression** `(int)nLength`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L256) **assignment_expression** `rRecipDesc.lpszAddress = new CHAR[nLengthA + 1]`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L256) **binary_expression** `nLengthA + 1`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L256) **new_expression** `new CHAR[nLengthA + 1]`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L258) **assignment_expression** `rRecipDesc.lpszAddress = new CHAR[nLength + 1]`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L258) **binary_expression** `nLength + 1`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L258) **new_expression** `new CHAR[nLength + 1]`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L260) **if_statement** `if (rRecipDesc.lpszAddress)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L263) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszAddress, (int)nLength, rRecipDesc.lpszAddress, nLengthA, NULL, NULL)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L263) **cast_expression** `(int)nLength`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L264) **assignment_expression** `rRecipDesc.lpszAddress[nLengthA] = "<string>"`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L266) **binary_expression** `nLength + 1`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L266) **call_expression** `strcpy_s(rRecipDesc.lpszAddress, nLength + 1, pszAddress)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L268) **call_expression** `TrimSpacesA(rRecipDesc.lpszAddress)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L275) **init_declarator** `lpTempRecip = NULL`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L276) **binary_expression** `_tcschr(pszName, _T("<string>")) == NULL`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L276) **call_expression** `_T("<string>")`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L276) **call_expression** `_tcschr(pszName, _T("<string>"))`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L276) **if_statement** `if (_tcschr(pszName, _T("<string>")) == NULL && Resolve(strName, lpTempRecip))`
- [L276–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L276-L277) **binary_expression** `_tcschr(pszName, _T("<string>")) == NULL && Resolve(strName, lpTempRecip)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L277) **call_expression** `Resolve(strName, lpTempRecip)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L280) **if_statement** `if (lpTempRecip->lpszName)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L282) **assignment_expression** `nSize = strlen(lpTempRecip->lpszName) + 1`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L282) **binary_expression** `strlen(lpTempRecip->lpszName) + 1`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L282) **call_expression** `strlen(lpTempRecip->lpszName)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L283) **assignment_expression** `rRecipDesc.lpszName = new CHAR[nSize]`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L283) **new_expression** `new CHAR[nSize]`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L284) **if_statement** `if (rRecipDesc.lpszName)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L285) **call_expression** `strcpy_s(rRecipDesc.lpszName, nSize, lpTempRecip->lpszName)`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L287) **if_statement** `if (lpTempRecip->lpszAddress)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L289) **assignment_expression** `nSize = strlen(lpTempRecip->lpszAddress) + 1`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L289) **binary_expression** `strlen(lpTempRecip->lpszAddress) + 1`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L289) **call_expression** `strlen(lpTempRecip->lpszAddress)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L290) **assignment_expression** `rRecipDesc.lpszAddress = new CHAR[nSize]`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L290) **new_expression** `new CHAR[nSize]`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L291) **if_statement** `if (rRecipDesc.lpszAddress)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L292) **call_expression** `strcpy_s(rRecipDesc.lpszAddress, nSize, lpTempRecip->lpszAddress)`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L295) **call_expression** `FreeBuffer(lpTempRecip)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L300) **assignment_expression** `nSize = WideCharToMultiByte(CP_ACP, 0, pszName, -1, NULL, 0, NULL, NULL)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L300) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszName, -1, NULL, 0, NULL, NULL)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L302) **assignment_expression** `nSize = strName.GetLength() + 1`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L302) **binary_expression** `strName.GetLength() + 1`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L302) **call_expression** `strName.GetLength()`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L304) **assignment_expression** `rRecipDesc.lpszName = new CHAR[nSize]`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L304) **new_expression** `new CHAR[nSize]`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L305) **if_statement** `if (rRecipDesc.lpszName)`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L308) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszName, -1, rRecipDesc.lpszName, (int)nSize, NULL, NULL)`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L308) **cast_expression** `(int)nSize`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L310) **call_expression** `strcpy_s(rRecipDesc.lpszName, nSize, pszName)`

### CMapiSession::InitRecipients — [L323–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L323-L328)

`void CMapiSession::InitRecipients(ULONG ulRecipClass, lpMapiRecipDesc lpRecips, size_t& nRecipIndex, const CArray<CStrHolder>& arrRecipients)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L325) **call_expression** `arrRecipients.GetCount()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L325) **init_declarator** `nNumRecipients = arrRecipients.GetCount()`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L326) **binary_expression** `i < nNumRecipients`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L326) **for_statement** `for (size_t i = 0; i < nNumRecipients; ++i, ++nRecipIndex)`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L326) **init_declarator** `i = 0`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L326) **update_expression** `++i`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L326) **update_expression** `++nRecipIndex`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L327) **binary_expression** `nRecipIndex + i`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L327) **call_expression** `InitRecipient(ulRecipClass, lpRecips[nRecipIndex + i], arrRecipients[i])`

### CMapiSession::Send — [L337–538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L337-L538)

`BOOL CMapiSession::Send(const CMapiMessage& rMessage, BOOL bShowMessageEditor, HWND hwndParent, BOOL bNewSession)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L339) **binary_expression** `! MapiInstalled() \|\| (bNewSession ? LoggedOn() : ! LoggedOn())`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L339) **call_expression** `LoggedOn()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L339) **call_expression** `MapiInstalled()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L339) **conditional_expression** `bNewSession ? LoggedOn() : ! LoggedOn()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L339) **if_statement** `if (! MapiInstalled() \|\| (bNewSession ? LoggedOn() : ! LoggedOn()))`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L339) **unary_expression** `! LoggedOn()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L339) **unary_expression** `! MapiInstalled()`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L340) **return_statement** `return FALSE;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L342) **call_expression** `rMessage.GetAttachments()`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L342) **init_declarator** `& arrAttachments = rMessage.GetAttachments()`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L343) **call_expression** `arrAttachments.GetCount()`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L343) **init_declarator** `nNumAttachments = arrAttachments.GetCount()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L344) **call_expression** `rMessage.GetAttachmentTitles()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L344) **init_declarator** `& arrAttachmentTitles = rMessage.GetAttachmentTitles()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L345) **call_expression** `arrAttachmentTitles.GetCount()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L345) **init_declarator** `nNumAttachmentTitles = arrAttachmentTitles.GetCount()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L346) **binary_expression** `nNumAttachmentTitles != 0`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L346) **binary_expression** `nNumAttachments != nNumAttachmentTitles`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L346) **binary_expression** `nNumAttachments != nNumAttachmentTitles && nNumAttachmentTitles != 0`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L346) **if_statement** `if (nNumAttachments != nNumAttachmentTitles && nNumAttachmentTitles != 0)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L347) **return_statement** `return FALSE;`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L350) **call_expression** `rMessage.GetTo()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L350) **init_declarator** `& arrTo = rMessage.GetTo()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L351) **call_expression** `rMessage.GetCC()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L351) **init_declarator** `& arrCC = rMessage.GetCC()`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L352) **call_expression** `rMessage.GetBCC()`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L352) **init_declarator** `& arrBCC = rMessage.GetBCC()`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L354) **call_expression** `ZeroMemory(&mapiMessage, sizeof(mapiMessage))`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L354) **sizeof_expression** `sizeof(mapiMessage)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L355) **binary_expression** `arrTo.GetCount() + arrCC.GetCount()`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L355) **binary_expression** `arrTo.GetCount() + arrCC.GetCount() + arrBCC.GetCount()`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L355) **call_expression** `arrBCC.GetCount()`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L355) **call_expression** `arrCC.GetCount()`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L355) **call_expression** `arrTo.GetCount()`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L355) **init_declarator** `nRecipCount = arrTo.GetCount() + arrCC.GetCount() + arrBCC.GetCount()`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L358) **binary_expression** `nRecipCount > 0`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L358) **if_statement** `if (nRecipCount > 0)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L360) **assignment_expression** `mapiMessage.nRecipCount = (ULONG)nRecipCount`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L360) **cast_expression** `(ULONG)nRecipCount`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L362) **assignment_expression** `mapiMessage.lpRecips = new MapiRecipDesc[nRecipCount]`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L362) **new_expression** `new MapiRecipDesc[nRecipCount]`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L363) **if_statement** `if (mapiMessage.lpRecips)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L365) **binary_expression** `sizeof(*mapiMessage.lpRecips) * nRecipCount`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L365) **call_expression** `ZeroMemory(mapiMessage.lpRecips, sizeof(*mapiMessage.lpRecips) * nRecipCount)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L365) **sizeof_expression** `sizeof(*mapiMessage.lpRecips)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L366) **assignment_expression** `nRecipIndex = 0`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L369) **call_expression** `InitRecipients(MAPI_TO, mapiMessage.lpRecips, nRecipIndex, arrTo)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L371) **call_expression** `InitRecipients(MAPI_CC, mapiMessage.lpRecips, nRecipIndex, arrCC)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L373) **call_expression** `InitRecipients(MAPI_BCC, mapiMessage.lpRecips, nRecipIndex, arrBCC)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L378) **call_expression** `rMessage.GetFrom()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L378) **init_declarator** `& strFrom = rMessage.GetFrom()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L379) **call_expression** `strFrom.IsEmpty()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L379) **if_statement** `if (! strFrom.IsEmpty())`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L379) **unary_expression** `! strFrom.IsEmpty()`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L382) **call_expression** `ZeroMemory(&recipOrigin, sizeof(recipOrigin))`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L382) **sizeof_expression** `sizeof(recipOrigin)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L383) **call_expression** `InitRecipient(MAPI_ORIG, recipOrigin, strFrom)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L384) **assignment_expression** `mapiMessage.lpOriginator = &recipOrigin`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L388) **if_statement** `if (nNumAttachments)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L390) **assignment_expression** `mapiMessage.nFileCount = (ULONG)nNumAttachments`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L390) **cast_expression** `(ULONG)nNumAttachments`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L391) **assignment_expression** `mapiMessage.lpFiles = new MapiFileDesc[nNumAttachments]`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L391) **new_expression** `new MapiFileDesc[nNumAttachments]`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L392) **if_statement** `if (mapiMessage.lpFiles)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L394) **binary_expression** `sizeof(*mapiMessage.lpFiles) * nNumAttachments`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L394) **call_expression** `ZeroMemory(mapiMessage.lpFiles, sizeof(*mapiMessage.lpFiles) * nNumAttachments)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L394) **sizeof_expression** `sizeof(*mapiMessage.lpFiles)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L395) **assignment_expression** `nFileIndex = 0`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L395) **binary_expression** `nFileIndex < nNumAttachments`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L395) **for_statement** `for (nFileIndex = 0; nFileIndex < nNumAttachments; ++nFileIndex)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L395) **update_expression** `++nFileIndex`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L397) **init_declarator** `& file = mapiMessage.lpFiles[nFileIndex]`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L398) **assignment_expression** `file.nPosition = MAXUINT`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L399) **init_declarator** `pszFileName = arrAttachments[nFileIndex]`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L401) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszFileName, -1, NULL, 0, NULL, NULL)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L401) **init_declarator** `nSize = WideCharToMultiByte(CP_ACP, 0, pszFileName, -1, NULL, 0, NULL, NULL)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L403) **binary_expression** `strlen(pszFileName) + 1`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L403) **call_expression** `strlen(pszFileName)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L403) **init_declarator** `nSize = strlen(pszFileName) + 1`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L405) **assignment_expression** `file.lpszPathName = new CHAR[nSize]`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L405) **new_expression** `new CHAR[nSize]`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L406) **if_statement** `if (file.lpszPathName)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L409) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszFileName, -1, file.lpszPathName, (int)nSize, NULL, NULL)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L409) **cast_expression** `(int)nSize`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L411) **call_expression** `strcpy_s(file.lpszPathName, nSize, pszFileName)`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L414) **if_statement** `if (nNumAttachmentTitles)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L416) **init_declarator** `pszTitle = arrAttachmentTitles[nFileIndex]`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L418) **assignment_expression** `nSize = WideCharToMultiByte(CP_ACP, 0, pszTitle, -1, NULL, 0, NULL, NULL)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L418) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszTitle, -1, NULL, 0, NULL, NULL)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L420) **assignment_expression** `nSize = strlen(pszTitle) + 1`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L420) **binary_expression** `strlen(pszTitle) + 1`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L420) **call_expression** `strlen(pszTitle)`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L422) **assignment_expression** `file.lpszFileName = new CHAR[nSize]`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L422) **new_expression** `new CHAR[nSize]`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L423) **if_statement** `if (file.lpszFileName)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L426) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszTitle, -1, file.lpszFileName, (int)nSize, NULL, NULL)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L426) **cast_expression** `(int)nSize`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L428) **call_expression** `strcpy_s(file.lpszFileName, nSize, pszTitle)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L433) **assignment_expression** `file.lpszFileName = NULL`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L438) **call_expression** `rMessage.GetSubject()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L438) **init_declarator** `& strSubject = rMessage.GetSubject()`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L439) **call_expression** `rMessage.GetBody()`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L439) **init_declarator** `& strBody = rMessage.GetBody()`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L441) **init_declarator** `pszSubject = strSubject`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L443) **if_statement** `if (pszSubject)`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L446) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszSubject, -1, NULL, 0, NULL, NULL)`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L446) **init_declarator** `nSubjectSize = WideCharToMultiByte(CP_ACP, 0, pszSubject, -1, NULL, 0, NULL, NULL)`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L448) **binary_expression** `strSubject.GetLength() + 1`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L448) **call_expression** `strSubject.GetLength()`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L448) **init_declarator** `nSubjectSize = strSubject.GetLength() + 1`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L450) **assignment_expression** `pszSubjectA = new CHAR[nSubjectSize]`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L450) **new_expression** `new CHAR[nSubjectSize]`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L451) **if_statement** `if (pszSubjectA)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L454) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszSubject, -1, pszSubjectA, (int)nSubjectSize, NULL, NULL)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L454) **cast_expression** `(int)nSubjectSize`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L458) **assignment_expression** `pszSubjectA = NULL`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L459) **assignment_expression** `mapiMessage.lpszSubject = pszSubjectA`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L461) **init_declarator** `pszBody = strBody`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L463) **if_statement** `if (pszBody)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L466) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszBody, -1, NULL, 0, NULL, NULL)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L466) **init_declarator** `nBodySize = WideCharToMultiByte(CP_ACP, 0, pszBody, -1, NULL, 0, NULL, NULL)`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L468) **binary_expression** `strBody.GetLength() + 1`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L468) **call_expression** `strBody.GetLength()`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L468) **init_declarator** `nBodySize = strBody.GetLength() + 1`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L470) **assignment_expression** `pszBodyA = new CHAR[nBodySize]`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L470) **new_expression** `new CHAR[nBodySize]`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L471) **if_statement** `if (pszBodyA)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L474) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszBody, -1, pszBodyA, (int)nBodySize, NULL, NULL)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L474) **cast_expression** `(int)nBodySize`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L478) **assignment_expression** `pszBodyA = NULL`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L479) **assignment_expression** `mapiMessage.lpszNoteText = pszBodyA`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L481) **assignment_expression** `mapiMessage.lpszSubject = (PSTR)(PCSTR)strSubject`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L481) **cast_expression** `(PCSTR)strSubject`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L481) **cast_expression** `(PSTR)(PCSTR)strSubject`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L482) **assignment_expression** `mapiMessage.lpszNoteText = (PSTR)(PCSTR)strBody`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L482) **cast_expression** `(PCSTR)strBody`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L482) **cast_expression** `(PSTR)(PCSTR)strBody`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L486) **init_declarator** `flags = 0`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L489) **if_statement** `if (bShowMessageEditor)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L491) **assignment_expression** `flags \|= MAPI_DIALOG`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L492) **if_statement** `if (! m_hSession)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L492) **unary_expression** `! m_hSession`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L494) **assignment_expression** `flags \|= MAPI_LOGON_UI`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L495) **if_statement** `if (bNewSession)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L496) **assignment_expression** `flags \|= MAPI_NEW_SESSION`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L501) **assignment_expression** `m_ulLastError = m_pfnMAPISendMail(m_hSession, (ULONG)hwndParent, &mapiMessage, flags, 0)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L501) **call_expression** `m_pfnMAPISendMail(m_hSession, (ULONG)hwndParent, &mapiMessage, flags, 0)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L501) **cast_expression** `(ULONG)hwndParent`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L502) **binary_expression** `m_ulLastError == SUCCESS_SUCCESS`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L502) **call_expression** `_ASSERTE(m_ulLastError == SUCCESS_SUCCESS)`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L505) **if_statement** `if (nNumAttachments)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L507) **assignment_expression** `nFileIndex = 0`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L507) **binary_expression** `nFileIndex < nNumAttachments`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L507) **for_statement** `for (nFileIndex = 0; nFileIndex < nNumAttachments; ++nFileIndex)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L507) **update_expression** `++nFileIndex`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L509) **init_declarator** `& file = mapiMessage.lpFiles[nFileIndex]`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L510) **delete_expression** `delete[] file.lpszPathName`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L511) **delete_expression** `delete[] file.lpszFileName`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L513) **delete_expression** `delete [] mapiMessage.lpFiles`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L517) **binary_expression** `nRecipCount > 0`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L517) **if_statement** `if (nRecipCount > 0)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L519) **assignment_expression** `nRecipIndex = 0`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L519) **binary_expression** `nRecipIndex < nRecipCount`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L519) **for_statement** `for (nRecipIndex = 0; nRecipIndex < nRecipCount; ++nRecipIndex)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L519) **update_expression** `++nRecipIndex`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L521) **delete_expression** `delete[] mapiMessage.lpRecips[nRecipIndex].lpszName`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L522) **delete_expression** `delete[] mapiMessage.lpRecips[nRecipIndex].lpszAddress`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L524) **delete_expression** `delete [] mapiMessage.lpRecips`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L525) **if_statement** `if (mapiMessage.lpOriginator)`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L527) **delete_expression** `delete[] mapiMessage.lpOriginator->lpszName`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L528) **delete_expression** `delete[] mapiMessage.lpOriginator->lpszAddress`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L533) **delete_expression** `delete[] pszSubjectA`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L534) **delete_expression** `delete[] pszBodyA`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L537) **binary_expression** `m_ulLastError == SUCCESS_SUCCESS`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L537) **return_statement** `return (m_ulLastError == SUCCESS_SUCCESS);`

## Call-name cross-reference candidates
- [`Deinitialise`](../../symbols/6f.md#sym-6fd133bb8ebc1e8dffbd2e21fe78116ba68aa991): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L36), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L61)
- [`FreeBuffer`](../../symbols/bc.md#sym-bca5861fe62de7f27a83caf4a642faf17f5206c4): [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L295)
- [`FreeLibrary`](../../symbols/20.md#sym-20a15e52ce2e5b5c2fa1db7944e7e06d1de4a24f): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L71)
- [`GetAttachmentTitles`](../../symbols/c3.md#sym-c35d47857dac2a33bc2011ec117b3cd9d82596e6): [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L344)
- [`GetAttachments`](../../symbols/7e.md#sym-7e2e538acb6d20370e6fcadbbf6cc1dfd3e43dc6): [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L342)
- [`GetBCC`](../../symbols/6c.md#sym-6cbf7bd313f0acea9215efc008a225f4561f25e4): [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L352)
- [`GetBody`](../../symbols/8d.md#sym-8d874a942a4034f6e232fcbd35340a5185f4bc32): [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L439)
- [`GetCC`](../../symbols/df.md#sym-dfe40989bc46a356a5a88f9488276713e8ba0ad4): [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L351)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L325), [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L343), [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L345), [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L355)
- [`GetFrom`](../../symbols/ba.md#sym-ba8540803b79e753be8d2fe8a0e97088a90e907d): [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L378)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L302), [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L448), [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L468)
- [`GetProcAddress`](../../symbols/13.md#sym-135f7104e9649101d99d1d6155b0d224f268bb75): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L49), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L51), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L52), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L53)
- [`GetProfileInt`](../../symbols/51.md#sym-512ed86fb5acf9a7a308f4ef9c0aec5cc71f5acb): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L43)
- [`GetSubject`](../../symbols/cc.md#sym-cce22397333e94a6b18a49a7415b1dbb8a7c3d22): [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L438)
- [`GetTo`](../../symbols/fd.md#sym-fdd9f225e27e57514178d8238853accb65b259bd): [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L350)
- [`InitRecipient`](../../symbols/b4.md#sym-b4a311d5fc365f495d235f5be9af8c7c248937c3): [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L327), [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L383)
- [`InitRecipients`](../../symbols/cd.md#sym-cd911acecfcb48c82df8ae6c00139b663ac6e33d): [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L369), [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L371), [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L373)
- [`Initialise`](../../symbols/15.md#sym-1504d9457538e58618c8bc24d4a7a89e07fc0c54): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L28)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L187), [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L379)
- [`LoadLibrary`](../../symbols/b1.md#sym-b11e122b16abfacf72fc0633b031995a622550f9): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L46)
- [`LoggedOn`](../../symbols/cd.md#sym-cd2a5a69995fe4fd7ea76860606c335d7976b91f): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L187), [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L339)
- [`Logoff`](../../symbols/61.md#sym-617a0df48ce7bcc76f0619c86c4e33c3b8c75989): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L34), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L85), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L105), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L148)
- [`MapiInstalled`](../../symbols/43.md#sym-438e0f13ac3c7ce84c003a75e3076ea26d174438): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L81), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L101), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L144), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L166), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L187), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L209), [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L339)
- [`Resolve`](../../symbols/ac.md#sym-ac7f958cc028becfb4b2bec9c474bd2d5e8b6095): [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L277)
- [`TrimSpacesA`](../../symbols/bd.md#sym-bdf7969fad09e1b7173393b1d4e4267f8dfeb94e): [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L249), [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L268)
- [`WideCharToMultiByte`](../../symbols/88.md#sym-885413bc05fae204efcbfac9fd1f886a3464b6c8): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L117), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L121), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L192), [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L236), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L244), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L255), [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L263), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L300), [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L308), [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L401), [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L409), [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L418), [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L426), [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L446), [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L454), [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L466), [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L474)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L27), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L72), [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L354), [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L365), [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L382), [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L394)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L89), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L133), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L157), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L173), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L199), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L214), [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L502)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L43), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L46), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L101), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L230), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L231), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L276)
- [`_tcschr`](../../symbols/06.md#sym-0614ea1ef1bbe99090dd10d9c2d553e739829347): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L230), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L231), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L276)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L117), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L121), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L192)
- [`m_pfnMAPIFreeBuffer`](../../symbols/22.md#sym-22027ab32ebc879426a3f7222ce9647e5d56c26a): [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L213)
- [`m_pfnMAPILogoff`](../../symbols/2f.md#sym-2f2c42f1a72e491197b94298ead0d71fdf2817b1): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L172)
- [`m_pfnMAPILogon`](../../symbols/3d.md#sym-3d6e2eed319aa843a44b05926b7dbbf7e5763d24): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L88), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L132), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L156)
- [`m_pfnMAPIResolveName`](../../symbols/20.md#sym-20fc02daf68ad79111c8cb90ef3f1422dad020f8): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L198)
- [`m_pfnMAPISendMail`](../../symbols/03.md#sym-035a7908f30184b038b568f3aebf480f6b71e4ff): [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L501)
- [`strcpy_s`](../../symbols/70.md#sym-70817a03fb76ec1269037961f5a81f4316ad2ef6): [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L247), [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L266), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L285), [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L292), [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L310), [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L411), [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L428)
- [`strlen`](../../symbols/6c.md#sym-6c19df52f4536474beeb594b4c186a34750bfbba): [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L282), [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L289), [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L403), [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L420)

## Lexical fallback (review macro or parser coverage)
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L118) `else`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L122) `else`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L271) `else`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L297) `else`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L432) `else`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L457) `else`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp#L477) `else`
