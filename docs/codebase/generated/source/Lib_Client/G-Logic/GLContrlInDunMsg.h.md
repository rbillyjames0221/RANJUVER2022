# RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h)

- Encoding: `cp949`; lines: 109
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)

## Types, fields, declarations, enumerators and macros
- [L5–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L5-L17) **enum_specifier** `EMCHAR_CREATE_INSTANT_MAP_FB`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L7) **enumerator** `EMCHAR_CREATE_INSTANT_MAP_OK = 0`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L8) **enumerator** `EMCHAR_CREATE_INSTANT_MAP_FAIL = 1`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L9) **enumerator** `EMCHAR_CREATE_INSTANT_MAP_FAIL_CREATE = 2`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L10) **enumerator** `EMCHAR_CREATE_INSTANT_MAP_FAIL_MAPID = 3`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L11) **enumerator** `EMCHAR_CREATE_INSTANT_MAP_FAIL_GATEID = 4`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L12) **enumerator** `EMCHAR_CREATE_INSTANT_MAP_FAIL_TARMAPID = 5`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L13) **enumerator** `EMCHAR_CREATE_INSTANT_MAP_FAIL_CONDITION = 6`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L14) **enumerator** `EMCHAR_CREATE_INSTANT_MAP_FAIL_FIELDSVR = 7`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L15) **enumerator** `EMCHAR_CREATE_INSTANT_MAP_FAIL_NOT = 8`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L16) **enumerator** `EMCHAR_CREATE_INSTANT_MAP_FAIL_CREATEMAX = 9`
- [L25–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L25-L44) **struct_specifier** `SNETREQ_CREATE_INSTANT_MAP_REQ`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L27) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L28) **field_declaration** `DWORD dwGateID;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L29) **field_declaration** `DWORD dwGaeaID;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L30) **field_declaration** `bool bCreate;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L31) **field_declaration** `SNATIVEID sInstantMapID;`
- [L47–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L47-L67) **struct_specifier** `SNETREQ_CREATE_INSTANT_MAP_FLD`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L49) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L50) **field_declaration** `DWORD dwGateID;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L51) **field_declaration** `DWORD dwGaeaID;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L52) **field_declaration** `SNATIVEID sInstantMapID;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L53) **field_declaration** `SNATIVEID sBaseMapID;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L54) **field_declaration** `bool bCreate;`
- [L69–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L69-L89) **struct_specifier** `SNETREQ_CREATE_INSTANT_MAP_FB`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L71) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L73) **field_declaration** `EMCHAR_CREATE_INSTANT_MAP_FB emFB;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L75) **field_declaration** `SNATIVEID sBaseMapID;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L76) **field_declaration** `SNATIVEID sInstantMapID;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L77) **field_declaration** `D3DXVECTOR3 vPos;`
- [L91–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L91-L103) **struct_specifier** `SNETREQ_CREATE_INSTANT_MAP_DEL`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L93) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L94) **field_declaration** `SNATIVEID sInstantMapID;`

## Function list
- [L34–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L34-L43) `SNETREQ_CREATE_INSTANT_MAP_REQ () : dwGateID(0) , dwGaeaID(0) , sInstantMapID(NATIVEID_NULL()) , bCreate(TRUE)` → [`SNETREQ_CREATE_INSTANT_MAP_REQ`](../../../symbols/f8.md#sym-f8f5d0f5e9495dd21c9e77fcd820176cc3fc772b)
- [L56–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L56-L66) `SNETREQ_CREATE_INSTANT_MAP_FLD () : dwGateID(0) , dwGaeaID(0) , sInstantMapID(NATIVEID_NULL()) , sBaseMapID(NATIVEID_NULL()) , bCreate(FALSE)` → [`SNETREQ_CREATE_INSTANT_MAP_FLD`](../../../symbols/f0.md#sym-f02a614cebbaec47b21ed2bcb795a60b736f3e1b)
- [L79–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L79-L88) `SNETREQ_CREATE_INSTANT_MAP_FB () : emFB(EMCHAR_CREATE_INSTANT_MAP_OK) , sInstantMapID(NATIVEID_NULL()) , sBaseMapID(NATIVEID_NULL()) , vPos(0,0,0)` → [`SNETREQ_CREATE_INSTANT_MAP_FB`](../../../symbols/ed.md#sym-ed05c53348d0be9f398c9718c5a5dc55dc0c0e84)
- [L96–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L96-L102) `SNETREQ_CREATE_INSTANT_MAP_DEL () : sInstantMapID(NATIVEID_NULL())` → [`SNETREQ_CREATE_INSTANT_MAP_DEL`](../../../symbols/e1.md#sym-e18b9ab6dfdbf1a51a94aa1df0c80a4ab3547890)

### SNETREQ_CREATE_INSTANT_MAP_REQ — [L34–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L34-L43)

`SNETREQ_CREATE_INSTANT_MAP_REQ () : dwGateID(0) , dwGaeaID(0) , sInstantMapID(NATIVEID_NULL()) , bCreate(TRUE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L37) **call_expression** `NATIVEID_NULL()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L40) **assignment_expression** `nmg.dwSize = sizeof(SNETREQ_CREATE_INSTANT_MAP_REQ)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L40) **sizeof_expression** `sizeof(SNETREQ_CREATE_INSTANT_MAP_REQ)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L41) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CREATE_INSTANT_MAP_REQ`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L42) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L42) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETREQ_CREATE_INSTANT_MAP_FLD — [L56–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L56-L66)

`SNETREQ_CREATE_INSTANT_MAP_FLD () : dwGateID(0) , dwGaeaID(0) , sInstantMapID(NATIVEID_NULL()) , sBaseMapID(NATIVEID_NULL()) , bCreate(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L59) **call_expression** `NATIVEID_NULL()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L60) **call_expression** `NATIVEID_NULL()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L63) **assignment_expression** `nmg.dwSize = sizeof(SNETREQ_CREATE_INSTANT_MAP_FLD)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L63) **sizeof_expression** `sizeof(SNETREQ_CREATE_INSTANT_MAP_FLD)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L64) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CREATE_INSTANT_MAP_FLD`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L65) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L65) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETREQ_CREATE_INSTANT_MAP_FB — [L79–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L79-L88)

`SNETREQ_CREATE_INSTANT_MAP_FB () : emFB(EMCHAR_CREATE_INSTANT_MAP_OK) , sInstantMapID(NATIVEID_NULL()) , sBaseMapID(NATIVEID_NULL()) , vPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L81) **call_expression** `NATIVEID_NULL()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L82) **call_expression** `NATIVEID_NULL()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L85) **assignment_expression** `nmg.dwSize = sizeof(SNETREQ_CREATE_INSTANT_MAP_FB)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L85) **sizeof_expression** `sizeof(SNETREQ_CREATE_INSTANT_MAP_FB)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L86) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CREATE_INSTANT_MAP_FB`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L87) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L87) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETREQ_CREATE_INSTANT_MAP_DEL — [L96–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L96-L102)

`SNETREQ_CREATE_INSTANT_MAP_DEL () : sInstantMapID(NATIVEID_NULL())`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L97) **call_expression** `NATIVEID_NULL()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L99) **assignment_expression** `nmg.dwSize = sizeof(SNETREQ_CREATE_INSTANT_MAP_DEL)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L99) **sizeof_expression** `sizeof(SNETREQ_CREATE_INSTANT_MAP_DEL)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L100) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CREATE_INSTANT_MAP_DEL`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L101) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L101) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L42), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L65), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L87), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L101)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L37), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L59), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L60), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L81), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L82), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L97)

## Lexical fallback (review macro or parser coverage)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L7) `EMCHAR_CREATE_INSTANT_MAP_OK = 0,`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L8) `EMCHAR_CREATE_INSTANT_MAP_FAIL = 1,`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L9) `EMCHAR_CREATE_INSTANT_MAP_FAIL_CREATE = 2,`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L10) `EMCHAR_CREATE_INSTANT_MAP_FAIL_MAPID = 3,`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L11) `EMCHAR_CREATE_INSTANT_MAP_FAIL_GATEID = 4,`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L12) `EMCHAR_CREATE_INSTANT_MAP_FAIL_TARMAPID = 5,`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L13) `EMCHAR_CREATE_INSTANT_MAP_FAIL_CONDITION = 6,`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L14) `EMCHAR_CREATE_INSTANT_MAP_FAIL_FIELDSVR = 7,`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L15) `EMCHAR_CREATE_INSTANT_MAP_FAIL_NOT = 8,`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h#L16) `EMCHAR_CREATE_INSTANT_MAP_FAIL_CREATEMAX = 9,`
