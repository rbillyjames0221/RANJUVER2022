# RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h)

- Encoding: `cp949`; lines: 208
- Parsed function definitions: 10; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)

## Types, fields, declarations, enumerators and macros
- [L5–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L5-L14) **enum_specifier** `EMQUEST_START_FB`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L7) **enumerator** `EMQUEST_START_FB_OK = 0`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L8) **enumerator** `EMQUEST_START_FB_FAIL = 1`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L9) **enumerator** `EMQUEST_START_FB_ALREADY = 2`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L10) **enumerator** `EMQUEST_START_FB_DONAGAIN = 3`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L11) **enumerator** `EMQUEST_START_FB_DONREPEAT = 4`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L12) **enumerator** `EMQUEST_START_FB_CONDITION = 5`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L13) **enumerator** `EMQUEST_START_FB_NEEDMONEY = 6`
- [L21–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L21-L33) **struct_specifier** `SNETPC_REQ_REGEN_GATE`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L23) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L24) **field_declaration** `DWORD dwNpcID;`
- [L36–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L36-L53) **struct_specifier** `SNETPC_REQ_REGEN_GATE_FB`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L38) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L39) **field_declaration** `EMREGEN_GATE_FB emFB;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L41) **field_declaration** `SNATIVEID sMapID;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L42) **field_declaration** `DWORD dwGateID;`
- [L56–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L56-L71) **struct_specifier** `SNETPC_REQ_CURE`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L58) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L60) **field_declaration** `DWORD dwGlobalID;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L61) **field_declaration** `DWORD dwNpcID;`
- [L74–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L74-L90) **struct_specifier** `SNETPC_REQ_CURE_FB`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L76) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L78) **field_declaration** `EMREGEN_CURE_FB emFB;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L79) **field_declaration** `DWORD dwCUREFLAG;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L80) **field_declaration** `GLPADATA sHP;`
- [L93–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L93-L106) **struct_specifier** `SNETPC_REQ_CHARRESET`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L95) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L97) **field_declaration** `DWORD dwNpcID;`
- [L109–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L109-L126) **struct_specifier** `SNETPC_REQ_CHARRESET_FB`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L111) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L113) **field_declaration** `EMREGEN_CHARRESET_FB emFB;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L114) **field_declaration** `DWORD dwSTATS_P;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L115) **field_declaration** `DWORD dwSKILL_P;`
- [L129–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L129-L152) **struct_specifier** `SNETPC_REQ_NPC_ITEM_TRADE`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L131) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L133) **field_declaration** `DWORD dwNpcID;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L134) **field_declaration** `DWORD dwA_NID[5];`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L135) **field_declaration** `DWORD dwB_NID;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L136) **field_declaration** `DWORD dwGlobalID;`
- [L155–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L155-L168) **struct_specifier** `SNETPC_REQ_NPC_ITEM_TRADE_FB`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L157) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L159) **field_declaration** `EMNPC_ITEM_TRADE_FB emFB;`
- [L171–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L171-L188) **struct_specifier** `SNETPC_REQ_QUEST_START`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L173) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L175) **field_declaration** `DWORD dwNpcID;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L176) **field_declaration** `DWORD dwTalkID;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L177) **field_declaration** `DWORD dwQuestID;`
- [L191–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L191-L204) **struct_specifier** `SNETPC_REQ_QUEST_START_FB`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L193) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L195) **field_declaration** `EMQUEST_START_FB emFB;`

## Function list
- [L26–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L26-L32) `SNETPC_REQ_REGEN_GATE () : dwNpcID(0)` → [`SNETPC_REQ_REGEN_GATE`](../../../symbols/8d.md#sym-8dfa63f3ea9a602caf149b2d08f7abda25d08264)
- [L44–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L44-L52) `SNETPC_REQ_REGEN_GATE_FB () : emFB(EMREGEN_GATE_FAIL) , sMapID(0,0) , dwGateID(0)` → [`SNETPC_REQ_REGEN_GATE_FB`](../../../symbols/4e.md#sym-4e356ab85dd0153a86714b27fd295d057affff98)
- [L63–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L63-L70) `SNETPC_REQ_CURE () : dwNpcID(0) , dwGlobalID(0)` → [`SNETPC_REQ_CURE`](../../../symbols/02.md#sym-021abe3e4876c4d2c849dc23943245aaf4ac01fc)
- [L82–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L82-L89) `SNETPC_REQ_CURE_FB () : emFB(EMREGEN_CURE_FAIL) , dwCUREFLAG(NULL)` → [`SNETPC_REQ_CURE_FB`](../../../symbols/d4.md#sym-d4edc9d18a6c9d4b33fb95945795d76bb7d2987b)
- [L99–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L99-L105) `SNETPC_REQ_CHARRESET () : dwNpcID(0)` → [`SNETPC_REQ_CHARRESET`](../../../symbols/f1.md#sym-f1c768a1a8794b96b941d50d7666df99d29d9f5e)
- [L117–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L117-L125) `SNETPC_REQ_CHARRESET_FB () : emFB(EMREGEN_CHARRESET_FAIL) , dwSTATS_P(0) , dwSKILL_P(0)` → [`SNETPC_REQ_CHARRESET_FB`](../../../symbols/fe.md#sym-fe5768513baf0e922bfe73daee0f31048aeb7f30)
- [L138–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L138-L151) `SNETPC_REQ_NPC_ITEM_TRADE () : dwNpcID(0) , dwB_NID(0) , dwGlobalID(0)` → [`SNETPC_REQ_NPC_ITEM_TRADE`](../../../symbols/7c.md#sym-7c2c6792460dc30288b6ed095b1941077aeba0a2)
- [L161–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L161-L167) `SNETPC_REQ_NPC_ITEM_TRADE_FB () : emFB(EMNPC_ITEM_TRADE_FAIL)` → [`SNETPC_REQ_NPC_ITEM_TRADE_FB`](../../../symbols/14.md#sym-146255d12871ab0c43768d31a8bdd93773abb932)
- [L179–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L179-L187) `SNETPC_REQ_QUEST_START () : dwNpcID(0) , dwTalkID(0) , dwQuestID(0)` → [`SNETPC_REQ_QUEST_START`](../../../symbols/4a.md#sym-4aa83d9a9425ff782da10c2f1a27b5b7fd74e6b1)
- [L197–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L197-L203) `SNETPC_REQ_QUEST_START_FB () : emFB(EMQUEST_START_FB_OK)` → [`SNETPC_REQ_QUEST_START_FB`](../../../symbols/36.md#sym-36aa53d4d248f87d3bfb4d68b1ad590fcea7778d)

### SNETPC_REQ_REGEN_GATE — [L26–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L26-L32)

`SNETPC_REQ_REGEN_GATE () : dwNpcID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L29) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_REGEN_GATE)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L29) **sizeof_expression** `sizeof(SNETPC_REQ_REGEN_GATE)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L30) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REGEN_GATE`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L31) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L31) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_REGEN_GATE_FB — [L44–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L44-L52)

`SNETPC_REQ_REGEN_GATE_FB () : emFB(EMREGEN_GATE_FAIL) , sMapID(0,0) , dwGateID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L49) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_REGEN_GATE_FB)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L49) **sizeof_expression** `sizeof(SNETPC_REQ_REGEN_GATE_FB)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L50) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REGEN_GATE_FB`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L51) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L51) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_CURE — [L63–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L63-L70)

`SNETPC_REQ_CURE () : dwNpcID(0) , dwGlobalID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L67) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_CURE)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L67) **sizeof_expression** `sizeof(SNETPC_REQ_CURE)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L68) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CURE`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L69) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L69) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_CURE_FB — [L82–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L82-L89)

`SNETPC_REQ_CURE_FB () : emFB(EMREGEN_CURE_FAIL) , dwCUREFLAG(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L86) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_CURE_FB)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L86) **sizeof_expression** `sizeof(SNETPC_REQ_CURE_FB)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L87) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CURE_FB`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L88) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L88) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_CHARRESET — [L99–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L99-L105)

`SNETPC_REQ_CHARRESET () : dwNpcID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L102) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_CHARRESET)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L102) **sizeof_expression** `sizeof(SNETPC_REQ_CHARRESET)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L103) **assignment_expression** `nmg.nType = (EMNET_MSG)NET_MSG_GCTRL_CHARRESET`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L103) **cast_expression** `(EMNET_MSG)NET_MSG_GCTRL_CHARRESET`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L104) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L104) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_CHARRESET_FB — [L117–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L117-L125)

`SNETPC_REQ_CHARRESET_FB () : emFB(EMREGEN_CHARRESET_FAIL) , dwSTATS_P(0) , dwSKILL_P(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L122) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_CHARRESET_FB)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L122) **sizeof_expression** `sizeof(SNETPC_REQ_CHARRESET_FB)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L123) **assignment_expression** `nmg.nType = (EMNET_MSG)NET_MSG_GCTRL_CHARRESET_FB`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L123) **cast_expression** `(EMNET_MSG)NET_MSG_GCTRL_CHARRESET_FB`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L124) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L124) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_NPC_ITEM_TRADE — [L138–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L138-L151)

`SNETPC_REQ_NPC_ITEM_TRADE () : dwNpcID(0) , dwB_NID(0) , dwGlobalID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L143) **assignment_expression** `dwA_NID[0] = FALSE`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L144) **assignment_expression** `dwA_NID[1] = FALSE`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L145) **assignment_expression** `dwA_NID[2] = FALSE`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L146) **assignment_expression** `dwA_NID[3] = FALSE`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L147) **assignment_expression** `dwA_NID[4] = FALSE`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L148) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_NPC_ITEM_TRADE)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L148) **sizeof_expression** `sizeof(SNETPC_REQ_NPC_ITEM_TRADE)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L149) **assignment_expression** `nmg.nType = (EMNET_MSG)NET_MSG_GCTRL_NPC_ITEM_TRADE`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L149) **cast_expression** `(EMNET_MSG)NET_MSG_GCTRL_NPC_ITEM_TRADE`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L150) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L150) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_NPC_ITEM_TRADE_FB — [L161–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L161-L167)

`SNETPC_REQ_NPC_ITEM_TRADE_FB () : emFB(EMNPC_ITEM_TRADE_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L164) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_NPC_ITEM_TRADE_FB)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L164) **sizeof_expression** `sizeof(SNETPC_REQ_NPC_ITEM_TRADE_FB)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L165) **assignment_expression** `nmg.nType = (EMNET_MSG)NET_MSG_GCTRL_NPC_ITEM_TRADE_FB`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L165) **cast_expression** `(EMNET_MSG)NET_MSG_GCTRL_NPC_ITEM_TRADE_FB`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L166) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L166) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_QUEST_START — [L179–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L179-L187)

`SNETPC_REQ_QUEST_START () : dwNpcID(0) , dwTalkID(0) , dwQuestID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L184) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_QUEST_START)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L184) **sizeof_expression** `sizeof(SNETPC_REQ_QUEST_START)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L185) **assignment_expression** `nmg.nType = (EMNET_MSG)NET_MSG_GCTRL_REQ_QUEST_START`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L185) **cast_expression** `(EMNET_MSG)NET_MSG_GCTRL_REQ_QUEST_START`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L186) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L186) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_QUEST_START_FB — [L197–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L197-L203)

`SNETPC_REQ_QUEST_START_FB () : emFB(EMQUEST_START_FB_OK)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L200) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_QUEST_START_FB)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L200) **sizeof_expression** `sizeof(SNETPC_REQ_QUEST_START_FB)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L201) **assignment_expression** `nmg.nType = (EMNET_MSG)NET_MSG_GCTRL_REQ_QUEST_START_FB`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L201) **cast_expression** `(EMNET_MSG)NET_MSG_GCTRL_REQ_QUEST_START_FB`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L202) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L202) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L31), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L51), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L69), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L88), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L104), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L124), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L150), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L166), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L186), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L202)

## Lexical fallback (review macro or parser coverage)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L7) `EMQUEST_START_FB_OK = 0,`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L8) `EMQUEST_START_FB_FAIL = 1,`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L9) `EMQUEST_START_FB_ALREADY = 2,`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L10) `EMQUEST_START_FB_DONAGAIN = 3,`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L11) `EMQUEST_START_FB_DONREPEAT = 4,`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L12) `EMQUEST_START_FB_CONDITION = 5,`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h#L13) `EMQUEST_START_FB_NEEDMONEY = 6,`
