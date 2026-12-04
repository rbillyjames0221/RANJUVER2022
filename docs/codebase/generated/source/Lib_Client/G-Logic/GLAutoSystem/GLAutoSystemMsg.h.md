# RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h)

- Encoding: `utf-8-sig`; lines: 91
- Parsed function definitions: 2; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L7) `GLAutoSystem.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystem.h)

## Types, fields, declarations, enumerators and macros
- [L10–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L10-L15) **enum_specifier** `EMTYPE`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L12) **enumerator** `AUTOSYSTEM_TYPE_NONE = 0`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L13) **enumerator** `AUTOSYSTEM_TYPE_POTION = 1`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L14) **enumerator** `AUTOSYSTEM_TYPE_FOLLOW = 2`
- [L17–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L17-L26) **enum_specifier** `EMREQ`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L19) **enumerator** `EMREQ_NONE = 0`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L20) **enumerator** `EMREQ_POTION_DELAY = 1`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L21) **enumerator** `EMREQ_FOLLOW = 2`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L22) **enumerator** `EMREQ_FOLLOW_UPDATE = 3`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L23) **enumerator** `EMREQ_FOLLOW_START = 4`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L24) **enumerator** `EMREQ_FOLLOW_STOP = 5`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L25) **enumerator** `EMREQ_FOLLOW_STOP_NO_USER = 6`
- [L32–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L32-L64) **struct_specifier** `SNETPC_REQ_AUTOSYSTEM`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L34) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L35) **field_declaration** `EMTYPE emTYPE;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L36) **field_declaration** `EMREQ emREQ;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L38) **field_declaration** `BOOL bPotionActive;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L39) **field_declaration** `int nPotionTab;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L40) **field_declaration** `int nHPSet;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L41) **field_declaration** `int nMPSet;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L42) **field_declaration** `int nSPSet;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L43) **field_declaration** `float fAutoPotDelay;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L45) **field_declaration** `SAUTO_FOLLOW sAutoFollow;`
- [L66–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L66-L88) **struct_specifier** `SNETPC_REQ_AUTOSYSTEM_FB`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L68) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L69) **field_declaration** `EMTYPE emTYPE;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L70) **field_declaration** `EMREQ emREQ;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L72) **field_declaration** `float fAutoPotDelay;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L74) **field_declaration** `SAUTO_FOLLOW sAutoFollow;`

## Function list
- [L47–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L47-L63) `SNETPC_REQ_AUTOSYSTEM() : emTYPE(AUTOSYSTEM_TYPE_NONE) , emREQ(EMREQ_NONE) , bPotionActive(FALSE) , nPotionTab(-1) , nHPSet(-1) , nMPSet(-1) , nSPSet(-1) , fAutoPotDelay(0.0f)` → [`SNETPC_REQ_AUTOSYSTEM`](../../../../symbols/59.md#sym-5903349379ee92f55801dd1906516c9f11b01800)
- [L76–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L76-L87) `SNETPC_REQ_AUTOSYSTEM_FB() : emTYPE(AUTOSYSTEM_TYPE_NONE) , emREQ(EMREQ_NONE) , fAutoPotDelay(0.0f)` → [`SNETPC_REQ_AUTOSYSTEM_FB`](../../../../symbols/92.md#sym-92d85fe422d6c6ce6b96ed2c1b83448a35a3ae11)

### SNETPC_REQ_AUTOSYSTEM — [L47–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L47-L63)

`SNETPC_REQ_AUTOSYSTEM() : emTYPE(AUTOSYSTEM_TYPE_NONE) , emREQ(EMREQ_NONE) , bPotionActive(FALSE) , nPotionTab(-1) , nHPSet(-1) , nMPSet(-1) , nSPSet(-1) , fAutoPotDelay(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L58) **call_expression** `sAutoFollow.RESET()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L60) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L60) **sizeof_expression** `sizeof(*this)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L61) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_AUTOSYSTEM`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L62) **binary_expression** `nmg.dwSize <= NET_DATA_BUFSIZE`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L62) **call_expression** `GASSERT(nmg.dwSize <= NET_DATA_BUFSIZE)`

### SNETPC_REQ_AUTOSYSTEM_FB — [L76–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L76-L87)

`SNETPC_REQ_AUTOSYSTEM_FB() : emTYPE(AUTOSYSTEM_TYPE_NONE) , emREQ(EMREQ_NONE) , fAutoPotDelay(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L82) **call_expression** `sAutoFollow.RESET()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L84) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L84) **sizeof_expression** `sizeof(*this)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L85) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_AUTOSYSTEM_FB`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L86) **binary_expression** `nmg.dwSize <= NET_DATA_BUFSIZE`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L86) **call_expression** `GASSERT(nmg.dwSize <= NET_DATA_BUFSIZE)`

## Call-name cross-reference candidates
- [`GASSERT`](../../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L62), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L86)
- [`RESET`](../../../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L58), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L82)

## Lexical fallback (review macro or parser coverage)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L12) `AUTOSYSTEM_TYPE_NONE = 0,`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L13) `AUTOSYSTEM_TYPE_POTION = 1,`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L14) `AUTOSYSTEM_TYPE_FOLLOW = 2`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L19) `EMREQ_NONE = 0,`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L20) `EMREQ_POTION_DELAY = 1,`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L21) `EMREQ_FOLLOW = 2,`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L22) `EMREQ_FOLLOW_UPDATE = 3,`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L23) `EMREQ_FOLLOW_START = 4,`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L24) `EMREQ_FOLLOW_STOP = 5,`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L25) `EMREQ_FOLLOW_STOP_NO_USER = 6`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L52) `, nPotionTab(-1)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L53) `, nHPSet(-1)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L54) `, nMPSet(-1)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoSystem/GLAutoSystemMsg.h#L55) `, nSPSet(-1)`
