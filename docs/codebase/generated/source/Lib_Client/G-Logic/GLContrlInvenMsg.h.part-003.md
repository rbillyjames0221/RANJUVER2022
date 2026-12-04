# RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h — part 3

[Back to file index](GLContrlInvenMsg.h.md)

### SNET_INVEN_NPC_RECALL_FB — [L2227–2233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2227-L2233)

`SNET_INVEN_NPC_RECALL_FB () : emFB(EMREQ_NPC_RECALL_FB_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2230) **assignment_expression** `nmg.dwSize = sizeof(SNET_INVEN_NPC_RECALL_FB)`
- [L2230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2230) **sizeof_expression** `sizeof(SNET_INVEN_NPC_RECALL_FB)`
- [L2231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2231) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_NPC_RECALL_FB`
- [L2232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2232) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2232) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_INVEN_NPC_COMMISSION — [L2246–2256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2246-L2256)

`SNET_INVEN_NPC_COMMISSION () : nCHANNEL(0) , dwFieldID(0) , dwCharID(0) , dwUserID(0) , lnCommission(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2253) **assignment_expression** `nmg.dwSize = sizeof(SNET_INVEN_NPC_COMMISSION)`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2253) **sizeof_expression** `sizeof(SNET_INVEN_NPC_COMMISSION)`
- [L2254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2254) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_NPC_COMMISSION`
- [L2255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2255) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2255) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_INVEN_NPC_COMMISSION_FB — [L2269–2278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2269-L2278)

`SNET_INVEN_NPC_COMMISSION_FB () : emFB( EMREQ_NPC_COMMISSION_FAIL ) , dwCharID(0) , dwUserID(0) , lnCommission(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2275) **assignment_expression** `nmg.dwSize = sizeof(SNET_INVEN_NPC_COMMISSION_FB)`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2275) **sizeof_expression** `sizeof(SNET_INVEN_NPC_COMMISSION_FB)`
- [L2276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2276) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_NPC_COMMISSION_FB`
- [L2277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2277) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2277) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_INVEN_ITEM_MIX — [L2291–2298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2291-L2298)

`SNET_INVEN_ITEM_MIX() : dwKey( UINT_MAX ) , dwNpcID( UINT_MAX )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2295) **assignment_expression** `nmg.dwSize = sizeof( SNET_INVEN_ITEM_MIX )`
- [L2295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2295) **sizeof_expression** `sizeof( SNET_INVEN_ITEM_MIX )`
- [L2296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2296) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_ITEM_MIX`
- [L2297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2297) **binary_expression** `nmg.dwSize <= NET_DATA_BUFSIZE`
- [L2297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2297) **call_expression** `GASSERT( nmg.dwSize <= NET_DATA_BUFSIZE )`


### SNET_INVEN_ITEM_MIX_FB — [L2311–2319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2311-L2319)

`SNET_INVEN_ITEM_MIX_FB() : emFB( EMITEM_MIX_FB_FAIL ) , sNativeID(false) , wTurnNum( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2316) **assignment_expression** `nmg.dwSize = sizeof( SNET_INVEN_ITEM_MIX )`
- [L2316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2316) **sizeof_expression** `sizeof( SNET_INVEN_ITEM_MIX )`
- [L2317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2317) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_ITEM_MIX_FB`
- [L2318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2318) **binary_expression** `nmg.dwSize <= NET_DATA_BUFSIZE`
- [L2318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2318) **call_expression** `GASSERT( nmg.dwSize <= NET_DATA_BUFSIZE )`


### SNET_INVEN_CONSUME_FOOD — [L2330–2337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2330-L2337)

`SNET_INVEN_CONSUME_FOOD() : wPosX(0) , wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2334) **assignment_expression** `nmg.dwSize = sizeof( SNET_INVEN_CONSUME_FOOD )`
- [L2334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2334) **sizeof_expression** `sizeof( SNET_INVEN_CONSUME_FOOD )`
- [L2335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2335) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_CONSUME_FOOD`
- [L2336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2336) **binary_expression** `nmg.dwSize <= NET_DATA_BUFSIZE`
- [L2336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2336) **call_expression** `GASSERT( nmg.dwSize <= NET_DATA_BUFSIZE )`


### SNET_INVEN_CONSUME_FOOD_FB — [L2345–2351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2345-L2351)

`SNET_INVEN_CONSUME_FOOD_FB() : emFB( EMCONSUME_FOOD_FB_FAIL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2348) **assignment_expression** `nmg.dwSize = sizeof( SNET_INVEN_CONSUME_FOOD_FB )`
- [L2348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2348) **sizeof_expression** `sizeof( SNET_INVEN_CONSUME_FOOD_FB )`
- [L2349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2349) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_CONSUME_FOOD_FB`
- [L2350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2350) **binary_expression** `nmg.dwSize <= NET_DATA_BUFSIZE`
- [L2350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2350) **call_expression** `GASSERT( nmg.dwSize <= NET_DATA_BUFSIZE )`


### SNET_INVEN_UNLOCK_FOOD — [L2361–2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2361-L2368)

`SNET_INVEN_UNLOCK_FOOD() : wPosX(0) , wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2365) **assignment_expression** `nmg.dwSize = sizeof( SNET_INVEN_UNLOCK_FOOD )`
- [L2365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2365) **sizeof_expression** `sizeof( SNET_INVEN_UNLOCK_FOOD )`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2366) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_UNLOCK_FOOD`
- [L2367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2367) **binary_expression** `nmg.dwSize <= NET_DATA_BUFSIZE`
- [L2367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2367) **call_expression** `GASSERT( nmg.dwSize <= NET_DATA_BUFSIZE )`


### SNET_INVEN_UNLOCK_FOOD_FB — [L2376–2382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2376-L2382)

`SNET_INVEN_UNLOCK_FOOD_FB() : emFB( EMUNLOCK_FOOD_FB_FAIL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2379) **assignment_expression** `nmg.dwSize = sizeof( SNET_INVEN_UNLOCK_FOOD_FB )`
- [L2379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2379) **sizeof_expression** `sizeof( SNET_INVEN_UNLOCK_FOOD_FB )`
- [L2380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2380) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_UNLOCK_FOOD_FB`
- [L2381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2381) **binary_expression** `nmg.dwSize <= NET_DATA_BUFSIZE`
- [L2381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2381) **call_expression** `GASSERT( nmg.dwSize <= NET_DATA_BUFSIZE )`


### SNETPC_REQ_INVEN_TO_WEAR — [L2394–2402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2394-L2402)

`SNETPC_REQ_INVEN_TO_WEAR () : wPosX(0) , wPosY(0) , emSlot(SLOT_TSIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2399) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_INVEN_TO_WEAR)`
- [L2399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2399) **sizeof_expression** `sizeof(SNETPC_REQ_INVEN_TO_WEAR)`
- [L2400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2400) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_INVEN_TO_WEAR`
- [L2401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2401) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2401) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_WEAR_TO_INVEN — [L2411–2417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2411-L2417)

`SNETPC_REQ_WEAR_TO_INVEN () : emSlot(SLOT_TSIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2414) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_WEAR_TO_INVEN)`
- [L2414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2414) **sizeof_expression** `sizeof(SNETPC_REQ_WEAR_TO_INVEN)`
- [L2415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2415) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_WEAR_TO_INVEN`
- [L2416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2416) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2416) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_NPCSHOP_PURCHASE_MONEY — [L2429–2437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2429-L2437)

`SNETPC_REQ_NPCSHOP_PURCHASE_MONEY () : sidCrow(NATIVEID_NULL()) , sidItem(NATIVEID_NULL()) , wShopType(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2430) **call_expression** `NATIVEID_NULL()`
- [L2431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2431) **call_expression** `NATIVEID_NULL()`
- [L2434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2434) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_NPCSHOP_PURCHASE_MONEY)`
- [L2434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2434) **sizeof_expression** `sizeof(SNETPC_REQ_NPCSHOP_PURCHASE_MONEY)`
- [L2435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2435) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_NPCSHOP_PURCHASE_MONEY`
- [L2436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2436) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2436) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_NPCSHOP_PURCHASE_MONEY_FB — [L2446–2452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2446-L2452)

`SNETPC_REQ_NPCSHOP_PURCHASE_MONEY_FB() : emFB( EMNPCSHOP_PURCHASE_FB_PURCHASED )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2449) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_NPCSHOP_PURCHASE_MONEY_FB)`
- [L2449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2449) **sizeof_expression** `sizeof(SNETPC_REQ_NPCSHOP_PURCHASE_MONEY_FB)`
- [L2450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2450) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_NPCSHOP_PURCHASE_MONEY_FB`
- [L2451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2451) **binary_expression** `nmg.dwSize <= NET_DATA_BUFSIZE`
- [L2451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2451) **call_expression** `GASSERT( nmg.dwSize <= NET_DATA_BUFSIZE )`


### SNETPC_REQ_NPC_ITEM_EXCHANGE_TRADE — [L2464–2471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2464-L2471)

`SNETPC_REQ_NPC_ITEM_EXCHANGE_TRADE () : sid_NPC(NATIVEID_NULL()) , wTradeID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2465) **call_expression** `NATIVEID_NULL()`
- [L2468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2468) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_NPC_ITEM_EXCHANGE_TRADE)`
- [L2468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2468) **sizeof_expression** `sizeof(SNETPC_REQ_NPC_ITEM_EXCHANGE_TRADE)`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2469) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_NPC_ITEM_EXCHANGE_TRADE`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2470) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2470) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_NPC_ITEM_EXCHANGE_TRADE_FB — [L2480–2486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2480-L2486)

`SNETPC_REQ_NPC_ITEM_EXCHANGE_TRADE_FB() : emFB( EMNPC_ITEM_EXCHANGE_FB_OK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2483) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_NPC_ITEM_EXCHANGE_TRADE_FB)`
- [L2483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2483) **sizeof_expression** `sizeof(SNETPC_REQ_NPC_ITEM_EXCHANGE_TRADE_FB)`
- [L2484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2484) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_NPC_ITEM_EXCHANGE_TRADE_FB`
- [L2485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2485) **binary_expression** `nmg.dwSize <= NET_DATA_BUFSIZE`
- [L2485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2485) **call_expression** `GASSERT( nmg.dwSize <= NET_DATA_BUFSIZE )`


### SNETPC_REQ_ITEM_COMPOUND_START — [L2496–2502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2496-L2502)

`SNETPC_REQ_ITEM_COMPOUND_START () : dwProductID(UINT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2499) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_ITEM_COMPOUND_START)`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2499) **sizeof_expression** `sizeof(SNETPC_REQ_ITEM_COMPOUND_START)`
- [L2500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2500) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ITEM_COMPOUND_START`
- [L2501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2501) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2501) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_ITEM_COMPOUND_START_FB — [L2516–2526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2516-L2526)

`SNETPC_REQ_ITEM_COMPOUND_START_FB() : emFB( RAN_PRODUCT_FB_STARTED ) , bItemCompoundTask(FALSE) , dwItemCompoundTaskID(UINT_MAX) , fItemCompoundTaskTime(0.0f) , fItemCompoundTaskTimer(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2523) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_ITEM_COMPOUND_START_FB)`
- [L2523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2523) **sizeof_expression** `sizeof(SNETPC_REQ_ITEM_COMPOUND_START_FB)`
- [L2524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2524) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ITEM_COMPOUND_START_FB`
- [L2525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2525) **binary_expression** `nmg.dwSize <= NET_DATA_BUFSIZE`
- [L2525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2525) **call_expression** `GASSERT( nmg.dwSize <= NET_DATA_BUFSIZE )`


### SNETPC_REQ_ITEM_COMPOUND_PROCESS_FB — [L2535–2541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2535-L2541)

`SNETPC_REQ_ITEM_COMPOUND_PROCESS_FB() : emFB( RAN_PRODUCT_PROCESS_FB_OK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2538) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_ITEM_COMPOUND_PROCESS_FB)`
- [L2538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2538) **sizeof_expression** `sizeof(SNETPC_REQ_ITEM_COMPOUND_PROCESS_FB)`
- [L2539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2539) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ITEM_COMPOUND_PROCESS_FB`
- [L2540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2540) **binary_expression** `nmg.dwSize <= NET_DATA_BUFSIZE`
- [L2540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2540) **call_expression** `GASSERT( nmg.dwSize <= NET_DATA_BUFSIZE )`


### SNET_INVEN_RANDOM_OPTION_CHANGE — [L2552–2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2552-L2559)

`SNET_INVEN_RANDOM_OPTION_CHANGE () : wPosX(0) , wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2556) **assignment_expression** `nmg.dwSize = sizeof(SNET_INVEN_RANDOM_OPTION_CHANGE)`
- [L2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2556) **sizeof_expression** `sizeof(SNET_INVEN_RANDOM_OPTION_CHANGE)`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2557) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_RANDOM_OPTION_CHANGE`
- [L2558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2558) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2558) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_INVEN_RANDOM_OPTION_CHANGE_FB — [L2569–2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2569-L2575)

`SNET_INVEN_RANDOM_OPTION_CHANGE_FB () : emFB(EM_RANDOM_OPTION_CHANGE_DONE_CHANGE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2572) **assignment_expression** `nmg.dwSize = sizeof(SNET_INVEN_RANDOM_OPTION_CHANGE_FB)`
- [L2572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2572) **sizeof_expression** `sizeof(SNET_INVEN_RANDOM_OPTION_CHANGE_FB)`
- [L2573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2573) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_RANDOM_OPTION_CHANGE_FB`
- [L2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2574) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2574) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_INVEN_NONDROP_CARD — [L2587–2594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2587-L2594)

`SNET_INVEN_NONDROP_CARD () : wPosX(0) , wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2591) **assignment_expression** `nmg.dwSize = sizeof(SNET_INVEN_NONDROP_CARD)`
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2591) **sizeof_expression** `sizeof(SNET_INVEN_NONDROP_CARD)`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2592) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_NONDROP_CARD`
- [L2593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2593) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2593) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_INVEN_NONDROP_CARD_FB — [L2604–2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2604-L2610)

`SNET_INVEN_NONDROP_CARD_FB () : emFB(EM_NONDROP_CARD_DONE_CHANGE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2607) **assignment_expression** `nmg.dwSize = sizeof(SNET_INVEN_NONDROP_CARD_FB)`
- [L2607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2607) **sizeof_expression** `sizeof(SNET_INVEN_NONDROP_CARD_FB)`
- [L2608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2608) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_NONDROP_CARD_FB`
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2609) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2609) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_REGIONAL_CHAT_PAY — [L2620–2626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2620-L2626)

`SNET_REGIONAL_CHAT_PAY () : dwCost(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2623) **assignment_expression** `nmg.dwSize = sizeof(SNET_REGIONAL_CHAT_PAY)`
- [L2623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2623) **sizeof_expression** `sizeof(SNET_REGIONAL_CHAT_PAY)`
- [L2624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2624) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REGIONAL_CHAT_PAY`
- [L2625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2625) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2625) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_INVEN_GMITEM — [L2638–2646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2638-L2646)

`SNET_INVEN_GMITEM () : wNum(0) , wPass(0) , bDrop(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2643) **assignment_expression** `nmg.dwSize = sizeof(SNET_INVEN_GMITEM)`
- [L2643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2643) **sizeof_expression** `sizeof(SNET_INVEN_GMITEM)`
- [L2644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2644) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_GMITEM`
- [L2645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2645) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2645) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_INVEN_GMITEM_FB — [L2655–2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2655-L2661)

`SNET_INVEN_GMITEM_FB () : emFB(EMREQ_GMITEM_FB_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2658) **assignment_expression** `nmg.dwSize = sizeof(SNET_INVEN_GMITEM_FB)`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2658) **sizeof_expression** `sizeof(SNET_INVEN_GMITEM_FB)`
- [L2659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2659) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_GMITEM_FB`
- [L2660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2660) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2660) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


## Global, member initializer and inline expression evidence
- [L1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1768) **binary_expression** `USR_ID_LENGTH+1`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1785) **binary_expression** `PURKEY_LENGTH+1`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1804) **binary_expression** `PURKEY_LENGTH+1`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1855) **binary_expression** `PURKEY_LENGTH+1`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1859) **binary_expression** `PURKEY_LENGTH+1`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1859) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1859) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+sizeof(SNATIVEID)`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1859) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+sizeof(SNATIVEID)+sizeof(char)*(PURKEY_LENGTH+1)`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1859) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+sizeof(SNATIVEID)+sizeof(char)*(PURKEY_LENGTH+1)+sizeof(DWORD)`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1859) **binary_expression** `sizeof(char)*(PURKEY_LENGTH+1)`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1859) **sizeof_expression** `sizeof(DWORD)`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1859) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1859) **sizeof_expression** `sizeof(SNATIVEID)`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1859) **sizeof_expression** `sizeof(char)`
- [L1860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1860) **binary_expression** `NET_DATA_BUFSIZE-EMMSG_SIZE`


## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L241), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L258), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L275), [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L292), [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L307), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L325), [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L343), [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L361), [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L382), [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L400), [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L420), [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L435), [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L450), [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L469), [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L485), [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L498), [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L516), [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L525), [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L543), [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L562), [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L583), [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L605), [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L622), [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L643), [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L660), [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L669), [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L683), [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L703), [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L720), [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L738), [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L752), [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L768), [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L794), [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L810), [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1032), [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1054), [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1076), [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1093), [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1113), [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1134), [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1156), [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1179), [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1196), [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1213), [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1228), [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1252), [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1270), [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1284), [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1296), [L1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1318), [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1335), [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1350), [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1367), [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1382), [L1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1399), [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1414), [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1431), [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1451), [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1466), [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1484), [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1499), [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1519), [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1541), [L1558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1558), [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1575), [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1592), [L1611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1611), [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1631), [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1646), [L1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1663), [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1682), [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1694), [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1711), [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1731), [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1775), [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1794), [L1811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1811), [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1830), [L1845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1845), [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1869), [L1887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1887), [L1902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1902), [L1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1926), [L1941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1941), [L1961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1961), [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1978), [L1992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1992), [L2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2008), [L2037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2037), [L2051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2051), [L2069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2069), [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2087), [L2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2105), [L2123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2123), [L2146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2146), [L2160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2160), [L2184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2184), [L2198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2198), [L2217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2217), [L2232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2232), [L2255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2255), [L2277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2277), [L2297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2297), [L2318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2318), [L2336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2336), [L2350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2350), [L2367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2367), [L2381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2381), [L2401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2401), [L2416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2416), [L2436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2436), [L2451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2451), [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2470), [L2485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2485), [L2501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2501), [L2525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2525), [L2540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2540), [L2558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2558), [L2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2574), [L2593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2593), [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2609), [L2625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2625), [L2645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2645), [L2660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2660)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L916), [L1742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1742), [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1756), [L2430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2430), [L2431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2431), [L2465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L2465)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1776), [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1795), [L1813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1813), [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L1870)


## Lexical fallback (review macro or parser coverage)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L8) `EMREQ_GMITEM_FB_PASS = 0,`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L9) `EMREQ_GMITEM_FB_NOTITEM = 1,`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L10) `EMREQ_GMITEM_FB_MAX = 2,`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L11) `EMREQ_GMITEM_FB_FAIL = 3,`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L12) `EMREQ_GMITEM_FB_INFAIL = 4,`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L13) `EMREQ_GMITEM_FB_OK = 5,`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L18) `EMREQ_BOXOPEN_FB_FAIL = 0,`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L19) `EMREQ_BOXOPEN_FB_OK = 1,`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L20) `EMREQ_BOXOPEN_FB_NOITEM = 2,`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L21) `EMREQ_BOXOPEN_FB_NOBOX = 3,`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L22) `EMREQ_BOXOPEN_FB_EMPTY = 4,`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L23) `EMREQ_BOXOPEN_FB_NOTINVEN = 5,`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L29) `EMREQ_DISGUISE_FB_FAIL = 0,`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L30) `EMREQ_DISGUISE_FB_OK = 1,`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L31) `EMREQ_DISGUISE_FB_NOITEM = 2,`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L33) `EMREQ_DISGUISE_FB_NOTSUIT = 4,`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L34) `EMREQ_DISGUISE_FB_DEFSUIT = 5,`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L35) `EMREQ_DISGUISE_FB_ALREADY = 6,`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L40) `EMREQ_CLEANSER_FB_FAIL = 0,`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L41) `EMREQ_CLEANSER_FB_OK = 1,`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L42) `EMREQ_CLEANSER_FB_NOITEM = 2,`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L44) `EMREQ_CLEANSER_FB_NONEED = 4,`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L49) `EMREQ_RESET_SKST_FB_FAIL = 0,`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L50) `EMREQ_RESET_SKST_FB_OK = 1,`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L51) `EMREQ_RESET_SKST_FB_NOITEM = 2,`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L52) `EMREQ_RESET_SKST_FB_NOINVEN = 3,`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L57) `EMREQ_CHARCARD_FB_FAIL = 0,`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L58) `EMREQ_CHARCARD_FB_OK = 1,`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L59) `EMREQ_CHARCARD_FB_NOITEM = 2,`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L64) `EMREQ_STORAGECARD_FB_FAIL = 0,`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L65) `EMREQ_STORAGECARD_FB_OK = 1,`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L66) `EMREQ_STORAGECARD_FB_NOITEM = 2,`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L67) `EMREQ_STORAGECARD_FB_INVNUM = 3,`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L72) `EMREQ_INVENLINE_FB_FAIL = 0,`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L73) `EMREQ_INVENLINE_FB_OK = 1,`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L74) `EMREQ_INVENLINE_FB_NOITEM = 2,`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L75) `EMREQ_INVENLINE_FB_MAXLINE = 3,`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L80) `EMREQ_STORAGEOPEN_FB_FAIL = 0,`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L81) `EMREQ_STORAGEOPEN_FB_OK = 1,`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L82) `EMREQ_STORAGEOPEN_FB_NOITEM = 2,`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L87) `EMREQ_REMODELOPEN_FB_FAIL = 0,`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L88) `EMREQ_REMODELOPEN_FB_OK = 1,`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L89) `EMREQ_REMODELOPEN_FB_NOITEM = 2,`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L94) `EMREQ_GARBAGEOPEN_FB_FAIL = 0,`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L95) `EMREQ_GARBAGEOPEN_FB_OK = 1,`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L96) `EMREQ_GARBAGEOPEN_FB_NOITEM = 2,`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L101) `EMGARBAGE_RESULT_FB_FAIL = 0,`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L102) `EMGARBAGE_RESULT_FB_OK = 1,`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L103) `EMGARBAGE_RESULT_FB_NOITEM = 2,`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L104) `EMGARBAGE_RESULT_FB_ITEMTYPE = 3,`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L109) `EMREQ_PREMIUMSET_FB_FAIL = 0,`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L110) `EMREQ_PREMIUMSET_FB_OK = 1,`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L111) `EMREQ_PREMIUMSET_FB_NOITEM = 2,`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L113) `EMREQ_PREMIUMSET_FB_NOTINVEN = 3,`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L118) `EMREQ_CHARGEDITEM_FROMDB_FB_END = 0,`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L119) `EMREQ_CHARGEDITEM_FROMDB_FB_OK = 1,`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L124) `EMCHARGED_ITEM_GET_FB_FAIL = 0,`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L125) `EMCHARGED_ITEM_GET_FB_OK = 1,`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L126) `EMCHARGED_ITEM_GET_FB_NOITEM = 2,`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L127) `EMCHARGED_ITEM_GET_FB_NOINVEN = 3,`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L132) `EMINVEN_RANDOMBOXOPEN_FB_FAIL = 0,`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L133) `EMINVEN_RANDOMBOXOPEN_FB_OK = 1,`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L134) `EMINVEN_RANDOMBOXOPEN_FB_EMPTY = 2,`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L137) `EMINVEN_RANDOMBOXOPEN_FB_MISS = 5,`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L142) `EMINVEN_DISJUNCTION_FB_FAIL = 0,`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L143) `EMINVEN_DISJUNCTION_FB_OK = 1,`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L144) `EMINVEN_DISJUNCTION_FB_BADITEM = 2,`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L145) `EMINVEN_DISJUNCTION_FB_NOINVEN = 3,`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L146) `EMINVEN_DISJUNCTION_FB_NONEED = 4,`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L151) `EMREBUILD_RESULT_FAIL = 0,`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L152) `EMREBUILD_RESULT_OPEN = 1,`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L153) `EMREBUILD_RESULT_SUCCESS = 2,`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L154) `EMREBUILD_RESULT_DESTROY = 3,`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L155) `EMREBUILD_RESULT_MONEY = 4,`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L156) `EMREBUILD_RESULT_CLOSE = 5`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L161) `EMREQ_NPC_RECALL_FB_FAIL = 0,`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L162) `EMREQ_NPC_RECALL_FB_OK = 1,`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L163) `EMREQ_NPC_RECALL_FB_NOITEM = 2,`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L164) `EMREQ_NPC_RECALL_FB_NPC = 3,`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L165) `EMREQ_NPC_RECALL_FB_POS = 4,`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L170) `EMREQ_NPC_COMMISSION_FAIL = 0,`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L171) `EMREQ_NPC_COMMISSION_CHAR = 1,`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L172) `EMREQ_NPC_COMMISSION_DB = 2,`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L177) `EMITEM_MIX_FB_FAIL = 0,`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L178) `EMITEM_MIX_FB_OK = 1,`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L179) `EMITEM_MIX_FB_ERROR = 2,`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L180) `EMITEM_MIX_FB_NOMIX = 3,`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L181) `EMITEM_MIX_FB_NOMIXNUM = 4,`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L182) `EMITEM_MIX_FB_NOITEM = 5,`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L183) `EMITEM_MIX_FB_NOMONEY = 6,`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L184) `EMITEM_MIX_FB_NOINVEN = 7,`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L185) `EMITEM_MIX_FB_NONPC = 8,`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L191) `EMCONSUME_FOOD_FB_FAIL = 0,`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L192) `EMCONSUME_FOOD_FB_OK = 1,`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L193) `EMCONSUME_FOOD_FB_NOITEM = 2,`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L194) `EMCONSUME_FOOD_FB_NOSLOT = 3,`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L195) `EMCONSUME_FOOD_FB_NONAREA = 4,`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L196) `EMCONSUME_FOOD_FB_COOLTIME = 5,`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L197) `EMCONSUME_FOOD_FB_NONDATA = 6,`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L203) `EMUNLOCK_FOOD_FB_FAIL = 0,`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L204) `EMUNLOCK_FOOD_FB_OK = 1,`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L205) `EMUNLOCK_FOOD_FB_NOITEM = 2,`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L206) `EMUNLOCK_FOOD_FB_UNLOCKED = 3,`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L212) `EMNPCSHOP_PURCHASE_FB_PURCHASED = 0,`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L213) `EMNPCSHOP_PURCHASE_FB_INVALID_ITEM = 1,`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L214) `EMNPCSHOP_PURCHASE_FB_INVALID_CROW = 2,`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L215) `EMNPCSHOP_PURCHASE_FB_INVALID_SHOPITEM = 3,`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L216) `EMNPCSHOP_PURCHASE_FB_INVALID_SHOPTYPE = 4,`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L217) `EMNPCSHOP_PURCHASE_FB_NOT_MONEY = 5,`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h#L218) `EMNPCSHOP_PURCHASE_FB_NOT_INVEN_SPACE = 6,`
