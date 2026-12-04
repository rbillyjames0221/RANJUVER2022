# RanSource/Lib_Network/s_CClientAgentNProtect.cpp

Source: [RanSource/Lib_Network/s_CClientAgentNProtect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp)

- Encoding: `cp949`; lines: 148
- Parsed function definitions: 10; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L16) `s_CClientAgent.h` — relative-exact: [RanSource/Lib_Network/s_CClientAgent.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L17) `s_CConsoleMessage.h` — relative-exact: [RanSource/Lib_Network/s_CConsoleMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.h)

## Function list
- [L20–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L20-L30) `bool CClientAgent::nProtectSetAuthQuery(DWORD dwClient)` → [`nProtectSetAuthQuery`](../../symbols/e4.md#sym-e4bed36211a52291a377b501a8bae5fbf80ce521)
- [L33–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L33-L43) `GG_AUTH_DATA CClientAgent::nProtectGetAuthAnswer( DWORD dwClient )` → [`nProtectGetAuthAnswer`](../../symbols/38.md#sym-3835b06c0fb624ba337f81dd9f51d61d19a94df5)
- [L46–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L46-L56) `GG_AUTH_DATA CClientAgent::nProtectGetAuthQuery(DWORD dwClient)` → [`nProtectGetAuthQuery`](../../symbols/d4.md#sym-d4d62d189afbd50982a6aff3e686e68656b88ce7)
- [L59–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L59-L69) `void CClientAgent::nProtectSetAuthAnswer(DWORD dwClient, GG_AUTH_DATA& ggad)` → [`nProtectSetAuthAnswer`](../../symbols/dc.md#sym-dc5ed56a76a05d7a0f85fa6852cb6b0fb5a0ba83)
- [L72–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L72-L82) `DWORD CClientAgent::nProtectCheckAuthAnswer(DWORD dwClient)` → [`nProtectCheckAuthAnswer`](../../symbols/7c.md#sym-7ce9188fc265c3fb88a991212caf8926f5cd87ba)
- [L85–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L85-L95) `void CClientAgent::nProtectResetAuth(DWORD dwClient)` → [`nProtectResetAuth`](../../symbols/8d.md#sym-8d0d2ca528340b2fd9e074120191918497f5af1f)
- [L98–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L98-L108) `void CClientAgent::nProtectFirstCheck(DWORD dwClient, bool bState)` → [`nProtectFirstCheck`](../../symbols/c8.md#sym-c8fc758d2598f689eb6861462d3f120d1cb00803)
- [L111–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L111-L121) `bool CClientAgent::nProtectIsFirstCheck(DWORD dwClient)` → [`nProtectIsFirstCheck`](../../symbols/13.md#sym-13a955af9567a43807d8336e37bbec61c855b790)
- [L125–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L125-L135) `bool CClientAgent::nProtectFirstAuthPass( DWORD dwClient )` → [`nProtectFirstAuthPass`](../../symbols/cf.md#sym-cf3294f98cb8ca71b3d4d0bd73b0b6a1e44643a4)
- [L138–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L138-L148) `void CClientAgent::nProtectSetFirstAuthPass( DWORD dwClient, bool bState )` → [`nProtectSetFirstAuthPass`](../../symbols/95.md#sym-95b734a9632dcd1c548eaa9ae504c1cc3c5df4fa)

### CClientAgent::nProtectSetAuthQuery — [L20–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L20-L30)

`bool CClientAgent::nProtectSetAuthQuery(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L22) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L22) **cast_expression** `(DWORD) m_nMaxClient`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L22) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L24) **binary_expression** `dwClient-m_nMaxClient`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L24) **call_expression** `m_pClient[dwClient-m_nMaxClient].nProtectSetAuthQuery()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L24) **return_statement** `return m_pClient[dwClient-m_nMaxClient].nProtectSetAuthQuery();`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L28) **call_expression** `m_pClient[dwClient].nProtectSetAuthQuery()`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L28) **return_statement** `return m_pClient[dwClient].nProtectSetAuthQuery();`

### CClientAgent::nProtectGetAuthAnswer — [L33–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L33-L43)

`GG_AUTH_DATA CClientAgent::nProtectGetAuthAnswer( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L35) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L35) **cast_expression** `(DWORD) m_nMaxClient`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L35) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L37) **binary_expression** `dwClient-m_nMaxClient`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L37) **call_expression** `m_pClient[dwClient-m_nMaxClient].nProtectGetAuthAnswer()`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L37) **return_statement** `return m_pClient[dwClient-m_nMaxClient].nProtectGetAuthAnswer();`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L41) **call_expression** `m_pClient[dwClient].nProtectGetAuthAnswer()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L41) **return_statement** `return m_pClient[dwClient].nProtectGetAuthAnswer();`

### CClientAgent::nProtectGetAuthQuery — [L46–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L46-L56)

`GG_AUTH_DATA CClientAgent::nProtectGetAuthQuery(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L48) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L48) **cast_expression** `(DWORD) m_nMaxClient`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L48) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L50) **binary_expression** `dwClient-m_nMaxClient`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L50) **call_expression** `m_pClient[dwClient-m_nMaxClient].nProtectGetAuthQuery()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L50) **return_statement** `return m_pClient[dwClient-m_nMaxClient].nProtectGetAuthQuery();`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L54) **call_expression** `m_pClient[dwClient].nProtectGetAuthQuery()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L54) **return_statement** `return m_pClient[dwClient].nProtectGetAuthQuery();`

### CClientAgent::nProtectSetAuthAnswer — [L59–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L59-L69)

`void CClientAgent::nProtectSetAuthAnswer(DWORD dwClient, GG_AUTH_DATA& ggad)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L61) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L61) **cast_expression** `(DWORD) m_nMaxClient`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L61) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L63) **binary_expression** `dwClient-m_nMaxClient`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L63) **call_expression** `m_pClient[dwClient-m_nMaxClient].nProtectSetAuthAnswer(ggad)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L67) **call_expression** `m_pClient[dwClient].nProtectSetAuthAnswer(ggad)`

### CClientAgent::nProtectCheckAuthAnswer — [L72–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L72-L82)

`DWORD CClientAgent::nProtectCheckAuthAnswer(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L74) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L74) **cast_expression** `(DWORD) m_nMaxClient`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L74) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L76) **binary_expression** `dwClient-m_nMaxClient`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L76) **call_expression** `m_pClient[dwClient-m_nMaxClient].nProtectCheckAuthAnswer()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L76) **return_statement** `return m_pClient[dwClient-m_nMaxClient].nProtectCheckAuthAnswer();`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L80) **call_expression** `m_pClient[dwClient].nProtectCheckAuthAnswer()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L80) **return_statement** `return m_pClient[dwClient].nProtectCheckAuthAnswer();`

### CClientAgent::nProtectResetAuth — [L85–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L85-L95)

`void CClientAgent::nProtectResetAuth(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L87) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L87) **cast_expression** `(DWORD) m_nMaxClient`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L87) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L89) **binary_expression** `dwClient-m_nMaxClient`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L89) **call_expression** `m_pClient[dwClient-m_nMaxClient].nProtectResetAuth()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L93) **call_expression** `m_pClient[dwClient].nProtectResetAuth()`

### CClientAgent::nProtectFirstCheck — [L98–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L98-L108)

`void CClientAgent::nProtectFirstCheck(DWORD dwClient, bool bState)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L100) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L100) **cast_expression** `(DWORD) m_nMaxClient`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L100) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L102) **binary_expression** `dwClient-m_nMaxClient`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L102) **call_expression** `m_pClient[dwClient-m_nMaxClient].nProtectSetFirstCheck(bState)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L106) **call_expression** `m_pClient[dwClient].nProtectSetFirstCheck(bState)`

### CClientAgent::nProtectIsFirstCheck — [L111–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L111-L121)

`bool CClientAgent::nProtectIsFirstCheck(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L113) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L113) **cast_expression** `(DWORD) m_nMaxClient`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L113) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L115) **binary_expression** `dwClient-m_nMaxClient`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L115) **call_expression** `m_pClient[dwClient-m_nMaxClient].nProtectIsFirstCheck()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L115) **return_statement** `return m_pClient[dwClient-m_nMaxClient].nProtectIsFirstCheck();`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L119) **call_expression** `m_pClient[dwClient].nProtectIsFirstCheck()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L119) **return_statement** `return m_pClient[dwClient].nProtectIsFirstCheck();`

### CClientAgent::nProtectFirstAuthPass — [L125–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L125-L135)

`bool CClientAgent::nProtectFirstAuthPass( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L127) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L127) **cast_expression** `(DWORD) m_nMaxClient`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L127) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L129) **binary_expression** `dwClient-m_nMaxClient`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L129) **call_expression** `m_pClient[dwClient-m_nMaxClient].nProtectFirstAuthPass()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L129) **return_statement** `return m_pClient[dwClient-m_nMaxClient].nProtectFirstAuthPass();`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L133) **call_expression** `m_pClient[dwClient].nProtectFirstAuthPass()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L133) **return_statement** `return m_pClient[dwClient].nProtectFirstAuthPass();`

### CClientAgent::nProtectSetFirstAuthPass — [L138–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L138-L148)

`void CClientAgent::nProtectSetFirstAuthPass( DWORD dwClient, bool bState )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L140) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L140) **cast_expression** `(DWORD) m_nMaxClient`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L140) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L142) **binary_expression** `dwClient-m_nMaxClient`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L142) **call_expression** `m_pClient[dwClient-m_nMaxClient].nProtectSetFirstAuthPass(bState)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L146) **call_expression** `m_pClient[dwClient].nProtectSetFirstAuthPass(bState)`

## Call-name cross-reference candidates
- [`nProtectCheckAuthAnswer`](../../symbols/7c.md#sym-7ce9188fc265c3fb88a991212caf8926f5cd87ba): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L76), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L80)
- [`nProtectFirstAuthPass`](../../symbols/cf.md#sym-cf3294f98cb8ca71b3d4d0bd73b0b6a1e44643a4): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L129), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L133)
- [`nProtectGetAuthAnswer`](../../symbols/38.md#sym-3835b06c0fb624ba337f81dd9f51d61d19a94df5): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L37), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L41)
- [`nProtectGetAuthQuery`](../../symbols/d4.md#sym-d4d62d189afbd50982a6aff3e686e68656b88ce7): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L50), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L54)
- [`nProtectIsFirstCheck`](../../symbols/13.md#sym-13a955af9567a43807d8336e37bbec61c855b790): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L115), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L119)
- [`nProtectResetAuth`](../../symbols/8d.md#sym-8d0d2ca528340b2fd9e074120191918497f5af1f): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L89), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L93)
- [`nProtectSetAuthAnswer`](../../symbols/dc.md#sym-dc5ed56a76a05d7a0f85fa6852cb6b0fb5a0ba83): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L63), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L67)
- [`nProtectSetAuthQuery`](../../symbols/e4.md#sym-e4bed36211a52291a377b501a8bae5fbf80ce521): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L24), [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L28)
- [`nProtectSetFirstAuthPass`](../../symbols/95.md#sym-95b734a9632dcd1c548eaa9ae504c1cc3c5df4fa): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L142), [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L146)
- [`nProtectSetFirstCheck`](../../symbols/4b.md#sym-4bb83aa63d995a45907882ce6d1852dfebaff10b): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L102), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L106)

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L26) `else`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L39) `else`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L52) `else`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L65) `else`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L78) `else`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L91) `else`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L104) `else`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L117) `else`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L131) `else`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp#L144) `else`
