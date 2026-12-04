# RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h — part 2

[Back to file index](GLContrlServerMsg.h.md)

### SNETSERVER_CTRL_WEATHER — [L107–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L107-L114)

`SNETSERVER_CTRL_WEATHER () : bActive(true), dwWeather(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L111) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L111) **sizeof_expression** `sizeof(*this)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L112) **assignment_expression** `nmg.nType = NET_MSG_SERVER_CTRL_WEATHER`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L113) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L113) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETSERVER_CTRL_WEATHER2 — [L126–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L126-L135)

`SNETSERVER_CTRL_WEATHER2 () : dwWeather(0), map_mID(0), map_sID(0), dwApplyTime(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L132) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L132) **sizeof_expression** `sizeof(*this)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L133) **assignment_expression** `nmg.nType = NET_MSG_SERVER_CTRL_WEATHER2`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L134) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L134) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETSERVER_CTRL_TIME — [L144–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L144-L150)

`SNETSERVER_CTRL_TIME () : dwTime(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L147) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L147) **sizeof_expression** `sizeof(*this)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L148) **assignment_expression** `nmg.nType = NET_MSG_SERVER_CTRL_TIME`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L149) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L149) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETSERVER_CTRL_MONTH — [L159–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L159-L165)

`SNETSERVER_CTRL_MONTH () : dwMonth(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L162) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L162) **sizeof_expression** `sizeof(*this)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L163) **assignment_expression** `nmg.nType = NET_MSG_SERVER_CTRL_MONTH`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L164) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L164) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETSERVER_CTRL_GENITEMHOLD — [L174–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L174-L180)

`SNETSERVER_CTRL_GENITEMHOLD () : bHold(true)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L177) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L177) **sizeof_expression** `sizeof(*this)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L178) **assignment_expression** `nmg.nType = NET_MSG_SERVER_CTRL_GENITEMHOLD`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L179) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L179) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOVE2GATE — [L189–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L189-L195)

`SNET_GM_MOVE2GATE () : dwGATE(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L192) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L192) **sizeof_expression** `sizeof(*this)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L193) **assignment_expression** `nmg.nType = NET_MSG_GM_MOVE2GATE`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L194) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L194) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOVE2GATE_FLD — [L204–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L204-L211)

`SNET_GM_MOVE2GATE_FLD () : dwGATE(0), dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L208) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L208) **sizeof_expression** `sizeof(*this)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L209) **assignment_expression** `nmg.nType = NET_MSG_GM_MOVE2GATE_FLD`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L210) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L210) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOVE2GATE_FB — [L220–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L220-L226)

`SNET_GM_MOVE2GATE_FB () : vPOS(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L223) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L223) **sizeof_expression** `sizeof(*this)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L224) **assignment_expression** `nmg.nType = NET_MSG_GM_MOVE2GATE_FB`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L225) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L225) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOVE2MAPPOS — [L238–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L238-L246)

`SNET_GM_MOVE2MAPPOS () : nidMAP(false), dwPOSX(0), dwPOSY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L243) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L243) **sizeof_expression** `sizeof(*this)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L244) **assignment_expression** `nmg.nType = NET_MSG_GM_MOVE2MAPPOS`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L245) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L245) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOVE2MAPPOS_FLD — [L258–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L258-L267)

`SNET_GM_MOVE2MAPPOS_FLD () : nidMAP(false), dwGaeaID(0), dwPOSX(0), dwPOSY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L264) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L264) **sizeof_expression** `sizeof(*this)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L265) **assignment_expression** `nmg.nType = NET_MSG_GM_MOVE2MAPPOS_FLD`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L266) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L266) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_BLOCK_DETECTED — [L280–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L280-L289)

`SNET_BLOCK_DETECTED () : dwDETECTED(0), dwCHARID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L284) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L284) **sizeof_expression** `sizeof(*this)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L285) **assignment_expression** `nmg.nType = NET_MSG_BLOCK_DETECTED`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L286) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L286) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L288) **assignment_expression** `szINFO[0] = "<string>"`


### SNET_GM_SHOWMETHEMONEY — [L298–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L298-L304)

`SNET_GM_SHOWMETHEMONEY () : llMoney(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L301) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L301) **sizeof_expression** `sizeof(*this)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L302) **assignment_expression** `nmg.nType = NET_MSG_GM_SHOWMETHEMONEY`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L303) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L303) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_SHOWMETHEMONEY_FLD — [L314–321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L314-L321)

`SNET_GM_SHOWMETHEMONEY_FLD () : dwGaeaID(0), llMoney(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L318) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L318) **sizeof_expression** `sizeof(*this)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L319) **assignment_expression** `nmg.nType = NET_MSG_GM_SHOWMETHEMONEY_FLD`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L320) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L320) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_KICK_USER — [L336–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L336-L349)

`SNET_GM_KICK_USER () : bName(FALSE), bGaeaID(FALSE), bReason(FALSE), dwID(0), dwCHARID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L344) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L344) **sizeof_expression** `sizeof(*this)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L345) **assignment_expression** `nmg.nType = NET_MSG_GM_KICK_USER`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L346) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L346) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L348) **binary_expression** `sizeof(char) * CHAR_SZNAME`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L348) **call_expression** `memset(szNAME, 0, sizeof(char) * CHAR_SZNAME)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L348) **sizeof_expression** `sizeof(char)`


### SNET_GM_KICK_USER_PROC — [L356–361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L356-L361)

`SNET_GM_KICK_USER_PROC ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L358) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L358) **sizeof_expression** `sizeof(*this)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L359) **assignment_expression** `nmg.nType = NET_MSG_GM_KICK_USER_PROC`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L360) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L360) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_KICK_USER_PROC_FLD — [L370–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L370-L376)

`SNET_GM_KICK_USER_PROC_FLD () : dwID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L373) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L373) **sizeof_expression** `sizeof(*this)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L374) **assignment_expression** `nmg.nType = NET_MSG_GM_KICK_USER_PROC_FLD`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L375) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L375) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_LIMIT_EVENT_BEGIN — [L392–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L392-L404)

`SNET_GM_LIMIT_EVENT_BEGIN () : start_Lv(0), end_Lv(0), play_Time(0), buster_Time(0), expGain_Rate(0.0f), itemGain_Rate(0.0f), dwEventMinute(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L401) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L401) **sizeof_expression** `sizeof(*this)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L402) **assignment_expression** `nmg.nType = NET_MSG_GM_LIMIT_EVENT_BEGIN`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L403) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L403) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_LIMIT_EVENT_END — [L411–416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L411-L416)

`SNET_GM_LIMIT_EVENT_END ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L413) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L413) **sizeof_expression** `sizeof(*this)`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L414) **assignment_expression** `nmg.nType = NET_MSG_GM_LIMIT_EVENT_END`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L415) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L415) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_LIMIT_EVENT_RESTART — [L424–430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L424-L430)

`SNET_GM_LIMIT_EVENT_RESTART() : restartTime(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L427) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L427) **sizeof_expression** `sizeof(*this)`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L428) **assignment_expression** `nmg.nType = NET_MSG_GM_LIMIT_EVENT_RESTART`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L429) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L429) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_LIMIT_EVENT_BEGIN_FB — [L445–456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L445-L456)

`SNET_GM_LIMIT_EVENT_BEGIN_FB () : start_Lv(0), end_Lv(0), play_Time(0), buster_Time(0), expGain_Rate(0.0f), itemGain_Rate(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L453) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L453) **sizeof_expression** `sizeof(*this)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L454) **assignment_expression** `nmg.nType = NET_MSG_GM_LIMIT_EVENT_BEGIN_FB`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L455) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L455) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_LIMIT_EVENT_END_FB — [L463–468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L463-L468)

`SNET_GM_LIMIT_EVENT_END_FB ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L465) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L465) **sizeof_expression** `sizeof(*this)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L466) **assignment_expression** `nmg.nType = NET_MSG_GM_LIMIT_EVENT_END_FB`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L467) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L467) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_LIMIT_EVENT_APPLY_START — [L476–482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L476-L482)

`SNET_GM_LIMIT_EVENT_APPLY_START() : loginTime( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L479) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L479) **sizeof_expression** `sizeof(*this)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L480) **assignment_expression** `nmg.nType = NET_MSG_GM_LIMIT_EVENT_APPLY_START`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L481) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L481) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_LIMIT_EVENT_APPLY_END — [L490–496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L490-L496)

`SNET_GM_LIMIT_EVENT_APPLY_END() : loginTime( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L493) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L493) **sizeof_expression** `sizeof(*this)`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L494) **assignment_expression** `nmg.nType = NET_MSG_GM_LIMIT_EVENT_APPLY_END`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L495) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L495) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_LIMIT_EVENT_TIME_REQ — [L504–510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L504-L510)

`SNET_GM_LIMIT_EVENT_TIME_REQ() : dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L507) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L507) **sizeof_expression** `sizeof(*this)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L508) **assignment_expression** `nmg.nType = NET_MSG_GM_LIMIT_EVENT_TIME_REQ`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L509) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L509) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_LIMIT_EVENT_TIME_RESET — [L520–527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L520-L527)

`SNET_GM_LIMIT_EVENT_TIME_RESET() : dwGaeaID(0), loginTime(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L524) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L524) **sizeof_expression** `sizeof(*this)`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L525) **assignment_expression** `nmg.nType = NET_MSG_GM_LIMIT_EVENT_TIME_RESET`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L526) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L526) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_LIMIT_EVENT_TIME_REQ_FB — [L543–554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L543-L554)

`SNET_GM_LIMIT_EVENT_TIME_REQ_FB() : bEventStart(FALSE), loginTime(0), play_Time(0), buster_Time(0), start_Lv(0), end_Lv(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L551) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L551) **sizeof_expression** `sizeof(*this)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L552) **assignment_expression** `nmg.nType = NET_MSG_GM_LIMIT_EVENT_TIME_REQ_FB`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L553) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L553) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_EX — [L563–570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L563-L570)

`SNET_GM_EVENT_EX () : emType(EMGM_EVENT_NONE) , wValue(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L567) **assignment_expression** `nmg.dwSize = sizeof(SNET_GM_EVENT_EX)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L567) **sizeof_expression** `sizeof(SNET_GM_EVENT_EX)`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L568) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_EX`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L569) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L569) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_EX_END — [L578–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L578-L584)

`SNET_GM_EVENT_EX_END () : emType(EMGM_EVENT_NONE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L581) **assignment_expression** `nmg.dwSize = sizeof(SNET_GM_EVENT_EX_END)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L581) **sizeof_expression** `sizeof(SNET_GM_EVENT_EX_END)`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L582) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_EX_END`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L583) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L583) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_EXP — [L595–602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L595-L602)

`SNET_GM_EVENT_EXP () : fRATE(0) , dwCHARID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L599) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L599) **sizeof_expression** `sizeof(*this)`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L600) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_EXP`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L601) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L601) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_EXP_FB — [L611–618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L611-L618)

`SNET_GM_EVENT_EXP_FB () : fRATE(0) , bFAIL(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L615) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L615) **sizeof_expression** `sizeof(*this)`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L616) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_EXP_FB`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L617) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L617) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_EXP_END — [L626–632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L626-L632)

`SNET_GM_EVENT_EXP_END () : dwCHARID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L629) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L629) **sizeof_expression** `sizeof(*this)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L630) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_EXP_END`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L631) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L631) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_EXP_END_FB — [L640–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L640-L646)

`SNET_GM_EVENT_EXP_END_FB () : fRATE(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L643) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L643) **sizeof_expression** `sizeof(*this)`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L644) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_EXP_END_FB`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L645) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L645) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_ITEM_GEN — [L655–662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L655-L662)

`SNET_GM_EVENT_ITEM_GEN () : fRATE(1) , dwCHARID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L659) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L659) **sizeof_expression** `sizeof(*this)`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L660) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_ITEM_GEN`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L661) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L661) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_ITEM_GEN_FB — [L671–678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L671-L678)

`SNET_GM_EVENT_ITEM_GEN_FB () : fRATE(1) , bFAIL(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L675) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L675) **sizeof_expression** `sizeof(*this)`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L676) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_ITEM_GEN_FB`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L677) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L677) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_ITEM_GEN_END — [L686–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L686-L692)

`SNET_GM_EVENT_ITEM_GEN_END () : dwCHARID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L689) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L689) **sizeof_expression** `sizeof(*this)`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L690) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_ITEM_GEN_END`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L691) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L691) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_ITEM_GEN_END_FB — [L700–706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L700-L706)

`SNET_GM_EVENT_ITEM_GEN_END_FB () : fRATE(1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L703) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L703) **sizeof_expression** `sizeof(*this)`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L704) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_ITEM_GEN_END_FB`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L705) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L705) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_MONEY_GEN — [L716–723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L716-L723)

`SNET_GM_EVENT_MONEY_GEN () : fRATE(1) , dwCHARID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L720) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L720) **sizeof_expression** `sizeof(*this)`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L721) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_MONEY_GEN`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L722) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L722) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_MONEY_GEN_FB — [L732–739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L732-L739)

`SNET_GM_EVENT_MONEY_GEN_FB () : fRATE(1) , bFAIL(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L736) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L736) **sizeof_expression** `sizeof(*this)`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L737) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_MONEY_GEN_FB`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L738) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L738) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_MONEY_GEN_END — [L747–753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L747-L753)

`SNET_GM_EVENT_MONEY_GEN_END () : dwCHARID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L750) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L750) **sizeof_expression** `sizeof(*this)`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L751) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_MONEY_GEN_END`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L752) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L752) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_EVENT_MONEY_GEN_END_FB — [L761–767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L761-L767)

`SNET_GM_EVENT_MONEY_GEN_END_FB () : fRATE(1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L764) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L764) **sizeof_expression** `sizeof(*this)`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L765) **assignment_expression** `nmg.nType = NET_MSG_GM_EVENT_MONEY_GEN_END_FB`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L766) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L766) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_SERVER_GENERALCHAT — [L780–790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L780-L790)

`SNET_SERVER_GENERALCHAT () : dwLENGTH(0), bNotify(FALSE), iColor(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L785) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L785) **sizeof_expression** `sizeof(*this)`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L786) **assignment_expression** `nmg.nType = NET_MSG_SERVER_GENERALCHAT`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L787) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L787) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L789) **binary_expression** `sizeof(char) * EMMAX_TEXT`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L789) **call_expression** `memset(szTEXT, 0, sizeof(char) * EMMAX_TEXT)`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L789) **sizeof_expression** `sizeof(char)`


### SETTEXT — [L792–802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L792-L802)

`void SETTEXT ( const char *szTemp )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L794) **if_statement** `if( !szTemp )`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L794) **return_statement** `return;`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L794) **unary_expression** `!szTemp`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L796) **assignment_expression** `dwLENGTH = (DWORD) ( strlen(szTemp)+1 )`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L796) **binary_expression** `strlen(szTemp)+1`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L796) **call_expression** `(DWORD) ( strlen(szTemp)+1 )`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L796) **call_expression** `strlen(szTemp)`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L797) **binary_expression** `dwLENGTH > EMMAX_TEXT`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L797) **if_statement** `if( dwLENGTH > EMMAX_TEXT )`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L797) **return_statement** `return;`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L799) **call_expression** `StringCbCopy ( szTEXT, dwLENGTH, szTemp )`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L801) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+sizeof(char)*dwLENGTH+sizeof(BOOL)+sizeof(int)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L801) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L801) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+sizeof(char)*dwLENGTH`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L801) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+sizeof(char)*dwLENGTH+sizeof(BOOL)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L801) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+sizeof(char)*dwLENGTH+sizeof(BOOL)+sizeof(int)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L801) **binary_expression** `sizeof(char)*dwLENGTH`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L801) **sizeof_expression** `sizeof(BOOL)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L801) **sizeof_expression** `sizeof(DWORD)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L801) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L801) **sizeof_expression** `sizeof(char)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L801) **sizeof_expression** `sizeof(int)`


### SNET_CYBERCAFECLASS_UPDATE — [L810–816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L810-L816)

`SNET_CYBERCAFECLASS_UPDATE() : dwCyberCafeClass(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L813) **assignment_expression** `nmg.dwSize = sizeof(SNET_CYBERCAFECLASS_UPDATE)`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L813) **sizeof_expression** `sizeof(SNET_CYBERCAFECLASS_UPDATE)`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L814) **assignment_expression** `nmg.nType = NET_MSG_CYBERCAFECLASS_UPDATE`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L815) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L815) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_SERVER_PLAYERKILLING_MODE — [L826–832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L826-L832)

`SNET_SERVER_PLAYERKILLING_MODE () : bMODE(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L829) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L829) **sizeof_expression** `sizeof(*this)`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L830) **assignment_expression** `nmg.nType = NET_MSG_SERVER_PLAYERKILLING_MODE`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L831) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L831) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_PRINT_CROWLIST — [L841–847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L841-L847)

`SNET_GM_PRINT_CROWLIST () : dwFindMob( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L844) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L844) **sizeof_expression** `sizeof(*this)`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L845) **assignment_expression** `nmg.nType = NET_MSG_GM_PRINT_CROWLIST`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L846) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L846) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_PRINT_CROWLIST_FLD — [L856–863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L856-L863)

`SNET_GM_PRINT_CROWLIST_FLD () : dwGaeaID(0), dwFindMob( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L860) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L860) **sizeof_expression** `sizeof(*this)`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L861) **assignment_expression** `nmg.nType = NET_MSG_GM_PRINT_CROWLIST_FLD`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L862) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L862) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_PRINT_CROWLIST_FB — [L876–884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L876-L884)

`SNET_GM_PRINT_CROWLIST_FB () : mID(0) , sID(0) , wNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L881) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L881) **sizeof_expression** `sizeof(*this)`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L882) **assignment_expression** `nmg.nType = NET_MSG_GM_PRINT_CROWLIST_FB`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L883) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L883) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_WHERE_NPC — [L892–898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L892-L898)

`SNET_GM_WHERE_NPC () : nidNPC(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L895) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L895) **sizeof_expression** `sizeof(*this)`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L896) **assignment_expression** `nmg.nType = NET_MSG_GM_WHERE_NPC`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L897) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L897) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_WHERE_NPC_FLD — [L907–914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L907-L914)

`SNET_GM_WHERE_NPC_FLD () : nidNPC(false), dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L911) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L911) **sizeof_expression** `sizeof(*this)`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L912) **assignment_expression** `nmg.nType = NET_MSG_GM_WHERE_NPC_FLD`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L913) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L913) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_WHERE_NPC_FB — [L923–930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L923-L930)

`SNET_GM_WHERE_NPC_FB () : nPosX(0) , nPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L927) **assignment_expression** `nmg.dwSize = sizeof(SNET_GM_WHERE_NPC_FB)`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L927) **sizeof_expression** `sizeof(SNET_GM_WHERE_NPC_FB)`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L928) **assignment_expression** `nmg.nType = NET_MSG_GM_WHERE_NPC_FB`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L929) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L929) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_WHERE_PC_MAP — [L938–944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L938-L944)

`SNET_GM_WHERE_PC_MAP () : dwCHARID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L941) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L941) **sizeof_expression** `sizeof(*this)`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L942) **assignment_expression** `nmg.nType = NET_MSG_GM_WHERE_PC_MAP`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L943) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L943) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_WHERE_PC_MAP_FB — [L953–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L953-L960)

`SNET_GM_WHERE_PC_MAP_FB () : dwChannel(0), nidMAP(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L957) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L957) **sizeof_expression** `sizeof(*this)`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L958) **assignment_expression** `nmg.nType = NET_MSG_GM_WHERE_PC_MAP_FB`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L959) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L959) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_WHERE_PC_POS — [L968–974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L968-L974)

`SNET_GM_WHERE_PC_POS () : dwCHARID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L971) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L971) **sizeof_expression** `sizeof(*this)`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L972) **assignment_expression** `nmg.nType = NET_MSG_GM_WHERE_PC_POS`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L973) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L973) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_WHERE_PC_POS_FB — [L984–992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L984-L992)

`SNET_GM_WHERE_PC_POS_FB () : bFOUND(false), nPosX(0), nPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L989) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L989) **sizeof_expression** `sizeof(*this)`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L990) **assignment_expression** `nmg.nType = NET_MSG_GM_WHERE_PC_POS_FB`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L991) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L991) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_BIGHEAD — [L1000–1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1000-L1006)

`SNET_GM_BIGHEAD () : bBIGHEAD(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1003) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1003) **sizeof_expression** `sizeof(*this)`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1004) **assignment_expression** `nmg.nType = NET_MSG_GM_BIGHEAD`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1005) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1005) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_BIGHEAD_BRD — [L1014–1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1014-L1020)

`SNET_GM_BIGHEAD_BRD () : bBIGHEAD(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1017) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1017) **sizeof_expression** `sizeof(*this)`
- [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1018) **assignment_expression** `nmg.nType = NET_MSG_GM_BIGHEAD_BRD`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1019) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1019) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_BIGHAND — [L1028–1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1028-L1034)

`SNET_GM_BIGHAND () : bBIGHAND(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1031) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1031) **sizeof_expression** `sizeof(*this)`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1032) **assignment_expression** `nmg.nType = NET_MSG_GM_BIGHAND`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1033) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1033) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_BIGHAND_BRD — [L1042–1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1042-L1048)

`SNET_GM_BIGHAND_BRD () : bBIGHAND(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1045) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1045) **sizeof_expression** `sizeof(*this)`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1046) **assignment_expression** `nmg.nType = NET_MSG_GM_BIGHAND_BRD`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1047) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1047) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_FREEPK — [L1056–1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1056-L1062)

`SNET_GM_FREEPK () : dwPKTIME(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1059) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1059) **sizeof_expression** `sizeof(*this)`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1060) **assignment_expression** `nmg.nType = NET_MSG_GM_FREEPK`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1061) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1061) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_FREEPK_BRD — [L1071–1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1071-L1078)

`SNET_GM_FREEPK_BRD () : dwPKTIME(0), bSTATEUPDATE(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1075) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1075) **sizeof_expression** `sizeof(*this)`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1076) **assignment_expression** `nmg.nType = NET_MSG_GM_FREEPK_BRD`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1077) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1077) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_VIEWALLPLAYER — [L1085–1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1085-L1089)

`SNET_GM_VIEWALLPLAYER ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1087) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1087) **sizeof_expression** `sizeof(*this)`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1088) **assignment_expression** `nmg.nType = NET_MSG_GM_VIEWALLPLAYER`


### SNET_GM_SHOP_INFO_REQ — [L1098–1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1098-L1104)

`SNET_GM_SHOP_INFO_REQ () : sSearchItemID(NATIVEID_NULL()) , bBasicInfo(TRUE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1099) **call_expression** `NATIVEID_NULL()`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1102) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1102) **sizeof_expression** `sizeof(*this)`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1103) **assignment_expression** `nmg.nType = NET_MSG_GM_SHOP_INFO_REQ`


### SNET_GM_SHOP_INFO_FB — [L1117–1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1117-L1124)

`SNET_GM_SHOP_INFO_FB () : bBasicInfo(TRUE) , bSTATE(MIDDLE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1121) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1121) **sizeof_expression** `sizeof(*this)`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1122) **assignment_expression** `nmg.nType = NET_MSG_GM_SHOP_INFO_FB`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1123) **binary_expression** `sizeof(char) * (MAX_CHAR_LENGTH)`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1123) **call_expression** `memset(szBasicInfo, 0, sizeof(char) * (MAX_CHAR_LENGTH))`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1123) **sizeof_expression** `sizeof(char)`


### SNET_GM_VIEWWORKEVENT — [L1132–1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1132-L1136)

`SNET_GM_VIEWWORKEVENT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1134) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1134) **sizeof_expression** `sizeof(*this)`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1135) **assignment_expression** `nmg.nType = NET_MSG_GM_VIEWWORKEVENT`


### SNET_GM_VIEWWORKEVENT_FB — [L1144–1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1144-L1149)

`SNET_GM_VIEWWORKEVENT_FB ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1146) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1146) **sizeof_expression** `sizeof(*this)`
- [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1147) **assignment_expression** `nmg.nType = NET_MSG_GM_VIEWWORKEVENT_FB`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1148) **binary_expression** `sizeof(CHAR) * 256`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1148) **call_expression** `memset(szWorkEventInfo, 0, sizeof(CHAR) * 256)`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1148) **sizeof_expression** `sizeof(CHAR)`


### SNET_GM_VIEWALLPLAYER_FLD_REQ — [L1157–1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1157-L1162)

`SNET_GM_VIEWALLPLAYER_FLD_REQ () : dwID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1160) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1160) **sizeof_expression** `sizeof(*this)`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1161) **assignment_expression** `nmg.nType = NET_MSG_GM_VIEWALLPLAYER_FLD_REQ`


### SNET_GM_VIEWALLPLAYER_FLD_FB — [L1173–1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1173-L1180)

`SNET_GM_VIEWALLPLAYER_FLD_FB () : dwCHARID(0), dwPlayerNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1177) **assignment_expression** `nmg.dwSize = sizeof(SNET_GM_VIEWALLPLAYER_FLD_FB)`
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1177) **sizeof_expression** `sizeof(SNET_GM_VIEWALLPLAYER_FLD_FB)`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1178) **assignment_expression** `nmg.nType = NET_MSG_GM_VIEWALLPLAYER_FLD_FB`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1179) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1179) **call_expression** `memset(szCHARNAME, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1179) **sizeof_expression** `sizeof(char)`


### SNET_GM_WARNING_MSG — [L1189–1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1189-L1196)

`SNET_GM_WARNING_MSG () : dwGaeaID(0), bOn(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1193) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1193) **sizeof_expression** `sizeof(*this)`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1194) **assignment_expression** `nmg.nType = NET_MSG_GM_WARNING_MSG`
- [L1195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1195) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1195) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_WARNING_MSG_FLD — [L1206–1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1206-L1213)

`SNET_GM_WARNING_MSG_FLD () : dwGaeaID(0), bOn(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1210) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1210) **sizeof_expression** `sizeof(*this)`
- [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1211) **assignment_expression** `nmg.nType = NET_MSG_GM_WARNING_MSG_FLD`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1212) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1212) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_WARNING_MSG_BRD — [L1222–1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1222-L1228)

`SNET_GM_WARNING_MSG_BRD () : bOn(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1225) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1225) **sizeof_expression** `sizeof(*this)`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1226) **assignment_expression** `nmg.nType = NET_MSG_GM_WARNING_MSG_BRD`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1227) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1227) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_COUNTDOWN_MSG_BRD — [L1237–1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1237-L1243)

`SNET_GM_COUNTDOWN_MSG_BRD () : nCount(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1240) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1240) **sizeof_expression** `sizeof(*this)`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1241) **assignment_expression** `nmg.nType = NET_MSG_GM_COUNTDOWN_MSG_BRD`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1242) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1242) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOB_GEN — [L1256–1266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1256-L1266)

`SNET_GM_MOB_GEN () : wMainID(0), wSubID(0), wPosX(0), wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1263) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1263) **sizeof_expression** `sizeof(*this)`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1264) **assignment_expression** `nmg.nType = NET_MSG_GM_MOB_GEN`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1265) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1265) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOB_GEN_FLD — [L1280–1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1280-L1291)

`SNET_GM_MOB_GEN_FLD () : dwGaeaID(0), wMainID(0), wSubID(0), wPosX(0), wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1288) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1288) **sizeof_expression** `sizeof(*this)`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1289) **assignment_expression** `nmg.nType = NET_MSG_GM_MOB_GEN_FLD`
- [L1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1290) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1290) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOB_GEN_EX — [L1308–1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1308-L1322)

`SNET_GM_MOB_GEN_EX () : wMobMID(0), wMobSID(0), wMapMID(0), wMapSID(0), wPosX(0), wPosY(0), wRange(0), wNum(0), bThisChannel(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1319) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1319) **sizeof_expression** `sizeof(*this)`
- [L1320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1320) **assignment_expression** `nmg.nType = NET_MSG_GM_MOB_GEN_EX`
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1321) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1321) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOB_GEN_EX_FLD — [L1340–1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1340-L1354)

`SNET_GM_MOB_GEN_EX_FLD () : wMobMID(0), wMobSID(0), wMapMID(0), wMapSID(0), wPosX(0), wPosY(0), wRange(0), wNum(0), dwGaeaID(-1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1351) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1351) **sizeof_expression** `sizeof(*this)`
- [L1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1352) **assignment_expression** `nmg.nType = NET_MSG_GM_MOB_GEN_EX_FLD`
- [L1353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1353) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1353) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOB_DEL_EX — [L1367–1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1367-L1377)

`SNET_GM_MOB_DEL_EX () : wMobMID(0), wMobSID(0), wMapMID(0), wMapSID(0), bThisChannel(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1374) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1374) **sizeof_expression** `sizeof(*this)`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1375) **assignment_expression** `nmg.nType = NET_MSG_GM_MOB_DEL_EX`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1376) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1376) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOB_DEL_EX_FLD — [L1389–1398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1389-L1398)

`SNET_GM_MOB_DEL_EX_FLD () : wMobMID(0), wMobSID(0), wMapMID(0), wMapSID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1395) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1395) **sizeof_expression** `sizeof(*this)`
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1396) **assignment_expression** `nmg.nType = NET_MSG_GM_MOB_DEL_EX_FLD`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1397) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1397) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOB_DEL — [L1407–1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1407-L1414)

`SNET_GM_MOB_DEL () : sMobID( false ), bMaterial(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1411) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1411) **sizeof_expression** `sizeof(*this)`
- [L1412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1412) **assignment_expression** `nmg.nType = NET_MSG_GM_MOB_DEL`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1413) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1413) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOB_DEL_FLD — [L1425–1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1425-L1433)

`SNET_GM_MOB_DEL_FLD () : dwGaeaID(0), sMobID( false ), bMaterial(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1430) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1430) **sizeof_expression** `sizeof(*this)`
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1431) **assignment_expression** `nmg.nType = NET_MSG_GM_MOB_DEL_FLD`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1432) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1432) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOB_LEV — [L1447–1454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1447-L1454)

`SNET_GM_MOB_LEV () : wMAP_MID(USHRT_MAX), wMAP_SID(USHRT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1451) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1451) **sizeof_expression** `sizeof(*this)`
- [L1452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1452) **assignment_expression** `nmg.nType = NET_MSG_GM_MOB_LEVEL`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1453) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1453) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_MOB_LEV_CLEAR — [L1464–1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1464-L1471)

`SNET_GM_MOB_LEV_CLEAR () : wMAP_MID(USHRT_MAX), wMAP_SID(USHRT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1468) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1468) **sizeof_expression** `sizeof(*this)`
- [L1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1469) **assignment_expression** `nmg.nType = NET_MSG_GM_MOB_LEVEL_CLEAR`
- [L1470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1470) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1470) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_CHAT_BLOCK_UACCOUNT — [L1481–1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1481-L1488)

`SNET_GM_CHAT_BLOCK_UACCOUNT () : dwBLOCK_MINUTE(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1484) **assignment_expression** `nmg.dwSize = sizeof(SNET_GM_CHAT_BLOCK_UACCOUNT)`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1484) **sizeof_expression** `sizeof(SNET_GM_CHAT_BLOCK_UACCOUNT)`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1485) **assignment_expression** `nmg.nType = NET_MSG_GM_CHAT_BLOCK_UACCOUNT`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1486) **binary_expression** `USR_ID_LENGTH+1`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1486) **binary_expression** `sizeof(char) * (USR_ID_LENGTH+1)`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1486) **call_expression** `memset(szUACCOUNT, 0, sizeof(char) * (USR_ID_LENGTH+1))`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1486) **sizeof_expression** `sizeof(char)`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1487) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1487) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_CHAT_BLOCK_CHARNAME — [L1498–1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1498-L1505)

`SNET_GM_CHAT_BLOCK_CHARNAME () : dwBLOCK_MINUTE(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1501) **assignment_expression** `nmg.dwSize = sizeof(SNET_GM_CHAT_BLOCK_CHARNAME)`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1501) **sizeof_expression** `sizeof(SNET_GM_CHAT_BLOCK_CHARNAME)`
- [L1502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1502) **assignment_expression** `nmg.nType = NET_MSG_GM_CHAT_BLOCK_CHARNAME`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1503) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1503) **call_expression** `memset(szCHARNAME, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1503) **sizeof_expression** `sizeof(char)`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1504) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1504) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_CHAT_BLOCK_CHARID — [L1515–1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1515-L1522)

`SNET_GM_CHAT_BLOCK_CHARID () : dwCHARID(0), dwBLOCK_MINUTE(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1519) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1519) **sizeof_expression** `sizeof(*this)`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1520) **assignment_expression** `nmg.nType = NET_MSG_GM_CHAT_BLOCK_CHARID`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1521) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1521) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_CHAT_BLOCK_FB — [L1534–1543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1534-L1543)

`SNET_GM_CHAT_BLOCK_FB () : bBLOCK(false) , dwBLOCK_MINUTE(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1538) **assignment_expression** `nmg.dwSize = sizeof(SNET_GM_CHAT_BLOCK_FB)`
- [L1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1538) **sizeof_expression** `sizeof(SNET_GM_CHAT_BLOCK_FB)`
- [L1539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1539) **assignment_expression** `nmg.nType = NET_MSG_GM_CHAT_BLOCK_FB`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1540) **binary_expression** `USR_ID_LENGTH+1`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1540) **binary_expression** `sizeof(char) * (USR_ID_LENGTH+1)`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1540) **call_expression** `memset(szUACCOUNT, 0, sizeof(char) * (USR_ID_LENGTH+1))`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1540) **sizeof_expression** `sizeof(char)`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1541) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1541) **call_expression** `memset(szCHARNAME, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1541) **sizeof_expression** `sizeof(char)`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1542) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1542) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_CHAT_BLOCK_FLD — [L1553–1560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1553-L1560)

`SNET_GM_CHAT_BLOCK_FLD () : dwCHARID(0), dwBLOCK_MINUTE(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1557) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1557) **sizeof_expression** `sizeof(*this)`
- [L1558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1558) **assignment_expression** `nmg.nType = NET_MSG_GM_CHAT_BLOCK_FLD`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1559) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1559) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_USER_CHAR_INFO_4NAME — [L1568–1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1568-L1574)

`SNET_USER_CHAR_INFO_4NAME ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1570) **assignment_expression** `nmg.dwSize = sizeof(SNET_USER_CHAR_INFO_4NAME)`
- [L1570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1570) **sizeof_expression** `sizeof(SNET_USER_CHAR_INFO_4NAME)`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1571) **assignment_expression** `nmg.nType = NET_MSG_USER_CHAR_INFO_4NAME`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1572) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1572) **call_expression** `memset(szCHARNAME, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1572) **sizeof_expression** `sizeof(char)`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1573) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1573) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_CHAR_INFO_4NAME — [L1582–1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1582-L1588)

`SNET_GM_CHAR_INFO_4NAME ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1584) **assignment_expression** `nmg.dwSize = sizeof(SNET_GM_CHAR_INFO_4NAME)`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1584) **sizeof_expression** `sizeof(SNET_GM_CHAR_INFO_4NAME)`
- [L1585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1585) **assignment_expression** `nmg.nType = NET_MSG_GM_CHAR_INFO_4NAME`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1586) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1586) **call_expression** `memset(szCHARNAME, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1586) **sizeof_expression** `sizeof(char)`
- [L1587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1587) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1587) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_CHAR_INFO_4CHARID — [L1596–1602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1596-L1602)

`SNET_GM_CHAR_INFO_4CHARID () : dwCHARID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1599) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1599) **sizeof_expression** `sizeof(*this)`
- [L1600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1600) **assignment_expression** `nmg.nType = NET_MSG_GM_CHAR_INFO_4CHARID`
- [L1601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1601) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1601) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_USER_CHAR_INFO_FLD — [L1611–1618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1611-L1618)

`SNET_USER_CHAR_INFO_FLD () : dwCLIENTID_FB(0), dwCHARID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1615) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1615) **sizeof_expression** `sizeof(*this)`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1616) **assignment_expression** `nmg.nType = NET_MSG_USER_CHAR_INFO_FLD`
- [L1617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1617) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1617) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_CHAR_INFO_FLD — [L1627–1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1627-L1634)

`SNET_GM_CHAR_INFO_FLD () : dwCLIENTID_FB(0), dwCHARID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1631) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1631) **sizeof_expression** `sizeof(*this)`
- [L1632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1632) **assignment_expression** `nmg.nType = NET_MSG_GM_CHAR_INFO_FLD`
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1633) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1633) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_USER_CHAR_INFO_AGT_FB — [L1643–1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1643-L1649)

`SNET_USER_CHAR_INFO_AGT_FB ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1645) **assignment_expression** `nmg.dwSize = sizeof(SNET_USER_CHAR_INFO_AGT_FB)`
- [L1645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1645) **sizeof_expression** `sizeof(SNET_USER_CHAR_INFO_AGT_FB)`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1646) **assignment_expression** `nmg.nType = NET_MSG_USER_CHAR_INFO_AGT_FB`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1647) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1647) **call_expression** `memset(szCHARNAME, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1647) **sizeof_expression** `sizeof(char)`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1648) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1648) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_CHAR_INFO_AGT_FB — [L1663–1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1663-L1674)

`SNET_GM_CHAR_INFO_AGT_FB () : dwCHARID(0) , dwSERVER(0) , dwCHANNEL(0) , dwGAEAID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1669) **assignment_expression** `nmg.dwSize = sizeof(SNET_GM_CHAR_INFO_AGT_FB)`
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1669) **sizeof_expression** `sizeof(SNET_GM_CHAR_INFO_AGT_FB)`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1670) **assignment_expression** `nmg.nType = NET_MSG_GM_CHAR_INFO_AGT_FB`
- [L1671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1671) **binary_expression** `USR_ID_LENGTH+1`
- [L1671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1671) **binary_expression** `sizeof(char) * (USR_ID_LENGTH+1)`
- [L1671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1671) **call_expression** `memset(szUACCOUNT, 0, sizeof(char) * (USR_ID_LENGTH+1))`
- [L1671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1671) **sizeof_expression** `sizeof(char)`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1672) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1672) **call_expression** `memset(szCHARNAME, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1672) **sizeof_expression** `sizeof(char)`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1673) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1673) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_USER_CHAR_INFO_FLD_FB — [L1686–1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1686-L1693)

`SNET_USER_CHAR_INFO_FLD_FB () : dwCLIENTID_FB(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1689) **assignment_expression** `nmg.dwSize = sizeof(SNET_USER_CHAR_INFO_FLD_FB)`
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1689) **sizeof_expression** `sizeof(SNET_USER_CHAR_INFO_FLD_FB)`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1690) **assignment_expression** `nmg.nType = NET_MSG_USER_CHAR_INFO_FLD_FB`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1691) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1691) **call_expression** `memset(szCLUB, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1691) **sizeof_expression** `sizeof(char)`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1692) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1692) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_CHAR_INFO_FLD_FB — [L1717–1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1717-L1729)

`SNET_GM_CHAR_INFO_FLD_FB () : dwCLIENTID_FB(0) , dwCHARID(0) , wPOSX(0) , wPOSY(0) , wLEVEL(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1725) **assignment_expression** `nmg.dwSize = sizeof(SNET_GM_CHAR_INFO_FLD_FB)`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1725) **sizeof_expression** `sizeof(SNET_GM_CHAR_INFO_FLD_FB)`
- [L1726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1726) **assignment_expression** `nmg.nType = NET_MSG_GM_CHAR_INFO_FLD_FB`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1727) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1727) **call_expression** `memset(szCLUB, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1727) **sizeof_expression** `sizeof(char)`
- [L1728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1728) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1728) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_LEVEL_EVENT_END_FLD — [L1741–1749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1741-L1749)

`SNET_LEVEL_EVENT_END_FLD () : dwMapID(0) , dwGateID(0) , dwHallMapID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1746) **assignment_expression** `nmg.dwSize = sizeof(SNET_LEVEL_EVENT_END_FLD)`
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1746) **sizeof_expression** `sizeof(SNET_LEVEL_EVENT_END_FLD)`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1747) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_LEVEL_EVENT_END_FLD`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1748) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1748) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_LEVEL_EVENT_WARNING_FLD — [L1759–1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1759-L1766)

`SNET_LEVEL_EVENT_WARNING_FLD () : dwMapID(0) , bOn(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1763) **assignment_expression** `nmg.dwSize = sizeof(SNET_LEVEL_EVENT_WARNING_FLD)`
- [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1763) **sizeof_expression** `sizeof(SNET_LEVEL_EVENT_WARNING_FLD)`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1764) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_LEVEL_EVENT_WARNING_FLD`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1765) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1765) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_LEVEL_EVENT_COUNTDOWN_FLD — [L1776–1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1776-L1783)

`SNET_LEVEL_EVENT_COUNTDOWN_FLD () : dwMapID(0) , nCount(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1780) **assignment_expression** `nmg.dwSize = sizeof(SNET_LEVEL_EVENT_COUNTDOWN_FLD)`
- [L1780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1780) **sizeof_expression** `sizeof(SNET_LEVEL_EVENT_COUNTDOWN_FLD)`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1781) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_LEVEL_EVENT_COUNTDOWN_FLD`
- [L1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1782) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1782) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_EMPTYMSG — [L1791–1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1791-L1796)

`SNET_EMPTYMSG() : dwPass(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1794) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1794) **sizeof_expression** `sizeof(*this)`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1795) **assignment_expression** `nmg.nType = NET_MSG_EMPTYMSG`


### SNET_DROPCHAR_TOFIELD — [L1804–1810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1804-L1810)

`SNET_DROPCHAR_TOFIELD () : dwCHARID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1807) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1807) **sizeof_expression** `sizeof(*this)`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1808) **assignment_expression** `nmg.nType = NET_MSG_DROPCHAR_TOFIELD`
- [L1809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1809) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1809) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_DROPCHAR_TOCLIENT — [L1816–1821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1816-L1821)

`SNET_DROPCHAR_TOCLIENT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1818) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1818) **sizeof_expression** `sizeof(*this)`
- [L1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1819) **assignment_expression** `nmg.nType = NET_MSG_DROPCHAR_TOCLIENT`
- [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1820) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1820) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_DROPCHAR_TOCHEATER — [L1828–1834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1828-L1834)

`SNET_DROPCHAR_TOCHEATER (): nCheatType(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1831) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1831) **sizeof_expression** `sizeof(*this)`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1832) **assignment_expression** `nmg.nType = NET_MSG_DROPCHAR_TOCHEATER`
- [L1833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1833) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1833) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_PK_RANK_HISTORY_UPDATE — [L1842–1847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1842-L1847)

`SNET_PK_RANK_HISTORY_UPDATE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1844) **assignment_expression** `nmg.dwSize = sizeof(SNET_PK_RANK_HISTORY_UPDATE)`
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1844) **sizeof_expression** `sizeof(SNET_PK_RANK_HISTORY_UPDATE)`
- [L1845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1845) **assignment_expression** `nmg.nType = NET_MSG_PK_RANK_HISTORY_UPDATE`
- [L1846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1846) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1846) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_SET_PRIVATE_MARKET — [L1856–1862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1856-L1862)

`SNET_GM_SET_PRIVATE_MARKET () : bEnable(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1859) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1859) **sizeof_expression** `sizeof(*this)`
- [L1860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1860) **assignment_expression** `nmg.nType = NET_MSG_GM_SET_PRIVATE_MARKET`
- [L1861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1861) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1861) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_SET_PRIVATE_MARKET_BRD — [L1871–1877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1871-L1877)

`SNET_GM_SET_PRIVATE_MARKET_BRD () : bEnable(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1874) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1874) **sizeof_expression** `sizeof(*this)`
- [L1875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1875) **assignment_expression** `nmg.nType = NET_MSG_GM_SET_PRIVATE_MARKET_BRD`
- [L1876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1876) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1876) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_SET_MEGAPHONE — [L1886–1892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1886-L1892)

`SNET_GM_SET_MEGAPHONE () : bEnable(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1889) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1889) **sizeof_expression** `sizeof(*this)`
- [L1890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1890) **assignment_expression** `nmg.nType = NET_MSG_GM_SET_MEGAPHONE`
- [L1891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1891) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1891) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_GM_SET_MEGAPHONE_BRD — [L1901–1907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1901-L1907)

`SNET_GM_SET_MEGAPHONE_BRD () : bEnable(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1904) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1904) **sizeof_expression** `sizeof(*this)`
- [L1905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1905) **assignment_expression** `nmg.nType = NET_MSG_GM_SET_MEGAPHONE_BRD`
- [L1906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1906) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1906) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_ALLIANCE_BATTLE_BEGIN — [L1916–1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1916-L1923)

`SNET_ALLIANCE_BATTLE_BEGIN ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1918) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1918) **sizeof_expression** `sizeof(*this)`
- [L1919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1919) **assignment_expression** `nmg.nType = NET_MSG_ALLIANCE_BATTLE_BEGIN`
- [L1920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1920) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1920) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1921) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1921) **call_expression** `memset(szParty1, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1921) **sizeof_expression** `sizeof(char)`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1922) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1922) **call_expression** `memset(szParty2, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1922) **sizeof_expression** `sizeof(char)`


### SNET_ALLIANCE_BATTLE_BEGIN_REFUSE — [L1933–1940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1933-L1940)

`SNET_ALLIANCE_BATTLE_BEGIN_REFUSE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1935) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1935) **sizeof_expression** `sizeof(*this)`
- [L1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1936) **assignment_expression** `nmg.nType = NET_MSG_ALLIANCE_BATTLE_BEGIN_REFUSE`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1937) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1937) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1938) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1938) **call_expression** `memset(szParty1, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1938) **sizeof_expression** `sizeof(char)`
- [L1939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1939) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1939) **call_expression** `memset(szParty2, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1939) **sizeof_expression** `sizeof(char)`


### SNET_ALLIANCE_BATTLE_OVER_ARMISTICE — [L1950–1957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1950-L1957)

`SNET_ALLIANCE_BATTLE_OVER_ARMISTICE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1952) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1952) **sizeof_expression** `sizeof(*this)`
- [L1953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1953) **assignment_expression** `nmg.nType = NET_MSG_ALLIANCE_BATTLE_OVER_ARMISTICE`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1954) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1954) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1955) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1955) **call_expression** `memset(szParty1, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1955) **sizeof_expression** `sizeof(char)`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1956) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1956) **call_expression** `memset(szParty2, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1956) **sizeof_expression** `sizeof(char)`


### SNET_ALLIANCE_BATTLE_OVER_ARMISTICE_RESULT — [L1967–1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1967-L1973)

`SNET_ALLIANCE_BATTLE_OVER_ARMISTICE_RESULT () : dwRes1(0) , dwRes2(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1971) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1971) **sizeof_expression** `sizeof(*this)`
- [L1972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1972) **assignment_expression** `nmg.nType = NET_MSG_ALLIANCE_BATTLE_OVER_ARMISTICE_RESULT`


### SNET_ALLIANCE_BATTLE_OVER_DRAW — [L1983–1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1983-L1990)

`SNET_ALLIANCE_BATTLE_OVER_DRAW ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1985) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1985) **sizeof_expression** `sizeof(*this)`
- [L1986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1986) **assignment_expression** `nmg.nType = NET_MSG_ALLIANCE_BATTLE_OVER_DRAW`
- [L1987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1987) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1987) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L1988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1988) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1988) **call_expression** `memset(szParty1, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1988) **sizeof_expression** `sizeof(char)`
- [L1989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1989) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L1989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1989) **call_expression** `memset(szParty2, 0, sizeof(char) * (CHAR_SZNAME))`
- [L1989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L1989) **sizeof_expression** `sizeof(char)`


### SNET_ALLIANCE_BATTLE_OVER_SUBMISSION — [L2000–2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2000-L2007)

`SNET_ALLIANCE_BATTLE_OVER_SUBMISSION ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2002) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L2002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2002) **sizeof_expression** `sizeof(*this)`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2003) **assignment_expression** `nmg.nType = NET_MSG_ALLIANCE_BATTLE_OVER_SUBMISSION`
- [L2004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2004) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2004) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2005) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2005) **call_expression** `memset(szParty1, 0, sizeof(char) * (CHAR_SZNAME))`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2005) **sizeof_expression** `sizeof(char)`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2006) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2006) **call_expression** `memset(szParty2, 0, sizeof(char) * (CHAR_SZNAME))`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2006) **sizeof_expression** `sizeof(char)`


### SNET_ALLIANCE_BATTLE_OVER_WIN — [L2017–2024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2017-L2024)

`SNET_ALLIANCE_BATTLE_OVER_WIN ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2019) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L2019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2019) **sizeof_expression** `sizeof(*this)`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2020) **assignment_expression** `nmg.nType = NET_MSG_ALLIANCE_BATTLE_OVER_WIN`
- [L2021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2021) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L2021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h#L2021) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
