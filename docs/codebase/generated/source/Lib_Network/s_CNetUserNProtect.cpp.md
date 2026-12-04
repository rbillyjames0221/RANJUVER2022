# RanSource/Lib_Network/s_CNetUserNProtect.cpp

Source: [RanSource/Lib_Network/s_CNetUserNProtect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp)

- Encoding: `cp949`; lines: 104
- Parsed function definitions: 10; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L16) `s_CNetUser.h` — relative-exact: [RanSource/Lib_Network/s_CNetUser.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L17) `s_CConsoleMessage.h` — relative-exact: [RanSource/Lib_Network/s_CConsoleMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L18) `GLGaeaServer.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLGaeaServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L19) `s_COdbcManager.h` — relative-exact: [RanSource/Lib_Network/s_COdbcManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcManager.h)

## Types, fields, declarations, enumerators and macros
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L22-L23) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L21) `#ifdef _DEBUG`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L22) `#define new DEBUG_NEW`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L23) `#endif`

## Function list
- [L26–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L26-L36) `bool CNetUser::nProtectSetAuthQuery()` → [`nProtectSetAuthQuery`](../../symbols/e4.md#sym-e4bed36211a52291a377b501a8bae5fbf80ce521)
- [L39–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L39-L42) `GG_AUTH_DATA CNetUser::nProtectGetAuthQuery()` → [`nProtectGetAuthQuery`](../../symbols/d4.md#sym-d4d62d189afbd50982a6aff3e686e68656b88ce7)
- [L45–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L45-L48) `GG_AUTH_DATA CNetUser::nProtectGetAuthAnswer()` → [`nProtectGetAuthAnswer`](../../symbols/38.md#sym-3835b06c0fb624ba337f81dd9f51d61d19a94df5)
- [L51–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L51-L54) `void CNetUser::nProtectSetAuthAnswer(GG_AUTH_DATA& ggad)` → [`nProtectSetAuthAnswer`](../../symbols/dc.md#sym-dc5ed56a76a05d7a0f85fa6852cb6b0fb5a0ba83)
- [L57–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L57-L77) `DWORD CNetUser::nProtectCheckAuthAnswer()` → [`nProtectCheckAuthAnswer`](../../symbols/7c.md#sym-7ce9188fc265c3fb88a991212caf8926f5cd87ba)
- [L79–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L79-L82) `void CNetUser::nProtectResetAuth()` → [`nProtectResetAuth`](../../symbols/8d.md#sym-8d0d2ca528340b2fd9e074120191918497f5af1f)
- [L85–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L85-L88) `bool CNetUser::nProtectIsFirstCheck()` → [`nProtectIsFirstCheck`](../../symbols/13.md#sym-13a955af9567a43807d8336e37bbec61c855b790)
- [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L91-L94) `void CNetUser::nProtectSetFirstCheck(bool bState)` → [`nProtectSetFirstCheck`](../../symbols/4b.md#sym-4bb83aa63d995a45907882ce6d1852dfebaff10b)
- [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L96-L99) `bool CNetUser::nProtectFirstAuthPass()` → [`nProtectFirstAuthPass`](../../symbols/cf.md#sym-cf3294f98cb8ca71b3d4d0bd73b0b6a1e44643a4)
- [L101–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L101-L104) `void CNetUser::nProtectSetFirstAuthPass(bool bState)` → [`nProtectSetFirstAuthPass`](../../symbols/95.md#sym-95b734a9632dcd1c548eaa9ae504c1cc3c5df4fa)

### CNetUser::nProtectSetAuthQuery — [L26–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L26-L36)

`bool CNetUser::nProtectSetAuthQuery()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L28) **binary_expression** `m_csa.GetAuthQuery() == 0`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L28) **call_expression** `m_csa.GetAuthQuery()`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L28) **if_statement** `if (m_csa.GetAuthQuery() == 0)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L30) **return_statement** `return true;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L34) **return_statement** `return false;`

### CNetUser::nProtectGetAuthQuery — [L39–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L39-L42)

`GG_AUTH_DATA CNetUser::nProtectGetAuthQuery()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L41) **return_statement** `return m_csa.m_AuthQuery;`

### CNetUser::nProtectGetAuthAnswer — [L45–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L45-L48)

`GG_AUTH_DATA CNetUser::nProtectGetAuthAnswer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L47) **return_statement** `return m_csa.m_AuthAnswer;`

### CNetUser::nProtectSetAuthAnswer — [L51–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L51-L54)

`void CNetUser::nProtectSetAuthAnswer(GG_AUTH_DATA& ggad)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L53) **assignment_expression** `m_csa.m_AuthAnswer = ggad`

### CNetUser::nProtectCheckAuthAnswer — [L57–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L57-L77)

`DWORD CNetUser::nProtectCheckAuthAnswer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L60) **binary_expression** `m_bNProtectAuth == true`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L60) **if_statement** `if (m_bNProtectAuth == true)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L62) **assignment_expression** `m_bNProtectAuth = false`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L63) **return_statement** `return 0;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L67) **call_expression** `m_csa.CheckAuthAnswer()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L67) **init_declarator** `dwResult = m_csa.CheckAuthAnswer()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L68) **binary_expression** `dwResult == 0`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L68) **if_statement** `if (dwResult == 0) // 인증성공`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L70) **return_statement** `return 0;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L74) **return_statement** `return dwResult;`

### CNetUser::nProtectResetAuth — [L79–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L79-L82)

`void CNetUser::nProtectResetAuth()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L81) **assignment_expression** `m_bNProtectAuth = false`

### CNetUser::nProtectIsFirstCheck — [L85–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L85-L88)

`bool CNetUser::nProtectIsFirstCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L87) **return_statement** `return m_bNProtectFirstCheck;`

### CNetUser::nProtectSetFirstCheck — [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L91-L94)

`void CNetUser::nProtectSetFirstCheck(bool bState)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L93) **assignment_expression** `m_bNProtectFirstCheck = bState`

### CNetUser::nProtectFirstAuthPass — [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L96-L99)

`bool CNetUser::nProtectFirstAuthPass()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L98) **return_statement** `return m_bNProtectFirstAuthPass;`

### CNetUser::nProtectSetFirstAuthPass — [L101–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L101-L104)

`void CNetUser::nProtectSetFirstAuthPass(bool bState)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L103) **assignment_expression** `m_bNProtectFirstAuthPass = bState`

## Call-name cross-reference candidates
- [`CheckAuthAnswer`](../../symbols/88.md#sym-8879df75936bddeff68f52fc017220e0fd50e75f): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L67)
- [`GetAuthQuery`](../../symbols/53.md#sym-5310d1c8ae350a4d899afb42ee62389232fcfbdb): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L28)

## Lexical fallback (review macro or parser coverage)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L32) `else`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L65) `else`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp#L72) `else`
