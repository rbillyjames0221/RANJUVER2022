# RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp — part 5

[Back to file index](GLAgentServerMsg.cpp.md)

- [L3951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3951) **assignment_expression** `NetMsgField.fRATE = pNetMsg->fRATE`
- [L3952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3952) **assignment_expression** `NetMsgField.dwCHARID = pMyChar->m_dwCharID`
- [L3953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3953) **call_expression** `SENDTOALLCHANNEL ( &NetMsgField )`
- [L3955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3955) **assignment_expression** `m_WorkEvent.bWorkEvent[2] = TRUE`
- [L3956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3956) **assignment_expression** `m_WorkEvent.money_Event = *pNetMsg`
- [L3958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3958) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmEventMoneyGenEnd — [L3961–3977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3961-L3977)

`BOOL GLAgentServer::MsgGmEventMoneyGenEnd ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3963) **call_expression** `GetChar ( dwGaeaID )`
- [L3963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3963) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3964) **if_statement** `if ( !pMyChar )`
- [L3964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3964) **return_statement** `return FALSE;`
- [L3964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3964) **unary_expression** `!pMyChar`
- [L3965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3965) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L3965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3965) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L3965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3965) **return_statement** `return FALSE;`
- [L3967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3967) **cast_expression** `(GLMSG::SNET_GM_EVENT_MONEY_GEN_END *)nmg`
- [L3967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3967) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_EVENT_MONEY_GEN_END *)nmg`
- [L3968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3968) **binary_expression** `pNetMsg->dwCHARID != pMyChar->m_dwCharID`
- [L3968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3968) **if_statement** `if ( pNetMsg->dwCHARID != pMyChar->m_dwCharID )`
- [L3968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3968) **return_statement** `return FALSE;`
- [L3971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3971) **assignment_expression** `NetMsgField.dwCHARID = pMyChar->m_dwCharID`
- [L3972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3972) **call_expression** `SENDTOALLCHANNEL ( &NetMsgField )`
- [L3974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3974) **assignment_expression** `m_WorkEvent.bWorkEvent[2] = FALSE`
- [L3976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3976) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmBigHead — [L3979–3998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3979-L3998)

`BOOL GLAgentServer::MsgGmBigHead ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3981) **call_expression** `GetChar ( dwGaeaID )`
- [L3981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3981) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3982) **if_statement** `if ( !pMyChar )`
- [L3982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3982) **return_statement** `return FALSE;`
- [L3982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3982) **unary_expression** `!pMyChar`
- [L3983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3983) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM2`
- [L3983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3983) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM2 )`
- [L3983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3983) **return_statement** `return FALSE;`
- [L3985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3985) **cast_expression** `(GLMSG::SNET_GM_BIGHEAD*) nmg`
- [L3985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3985) **init_declarator** `* pNetMsg = (GLMSG::SNET_GM_BIGHEAD*) nmg`
- [L3989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3989) **call_expression** `SENDTOALLCHANNEL ( nmg )`
- [L3994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3994) **assignment_expression** `NetMsgBrd.bBIGHEAD = pNetMsg->bBIGHEAD`
- [L3995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3995) **call_expression** `SENDTOALLCLIENT ( &NetMsgBrd )`
- [L3997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3997) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmBigHand — [L4000–4019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4000-L4019)

`BOOL GLAgentServer::MsgGmBigHand ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4002) **call_expression** `GetChar ( dwGaeaID )`
- [L4002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4002) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4003) **if_statement** `if ( !pMyChar )`
- [L4003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4003) **return_statement** `return FALSE;`
- [L4003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4003) **unary_expression** `!pMyChar`
- [L4004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4004) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM2`
- [L4004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4004) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM2 )`
- [L4004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4004) **return_statement** `return FALSE;`
- [L4006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4006) **cast_expression** `(GLMSG::SNET_GM_BIGHAND*) nmg`
- [L4006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4006) **init_declarator** `* pNetMsg = (GLMSG::SNET_GM_BIGHAND*) nmg`
- [L4010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4010) **call_expression** `SENDTOALLCHANNEL ( nmg )`
- [L4015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4015) **assignment_expression** `NetMsgBrd.bBIGHAND = pNetMsg->bBIGHAND`
- [L4016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4016) **call_expression** `SENDTOALLCLIENT ( &NetMsgBrd )`
- [L4018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4018) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmFreePK — [L4021–4038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4021-L4038)

`BOOL GLAgentServer::MsgGmFreePK ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4023) **call_expression** `GetChar ( dwGaeaID )`
- [L4023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4023) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4024) **if_statement** `if ( !pMyChar )`
- [L4024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4024) **return_statement** `return FALSE;`
- [L4024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4024) **unary_expression** `!pMyChar`
- [L4025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4025) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM2`
- [L4025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4025) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM2 )`
- [L4025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4025) **return_statement** `return FALSE;`
- [L4027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4027) **cast_expression** `( GLMSG::SNET_GM_FREEPK*) nmg`
- [L4027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4027) **init_declarator** `* pNetMsg = ( GLMSG::SNET_GM_FREEPK*) nmg`
- [L4029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4029) **call_expression** `m_cFreePK.StartFREEPKMODE ( pNetMsg->dwPKTIME )`
- [L4031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4031) **call_expression** `SENDTOALLCHANNEL ( nmg )`
- [L4034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4034) **assignment_expression** `NetMsgBrd.dwPKTIME = pNetMsg->dwPKTIME`
- [L4035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4035) **call_expression** `SENDTOALLCLIENT ( &NetMsgBrd )`
- [L4037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4037) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmSetPrivateMarket — [L4041–4058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4041-L4058)

`BOOL GLAgentServer::MsgGmSetPrivateMarket ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4043) **call_expression** `GetChar ( dwGaeaID )`
- [L4043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4043) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4044) **if_statement** `if ( !pMyChar )`
- [L4044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4044) **return_statement** `return FALSE;`
- [L4044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4044) **unary_expression** `!pMyChar`
- [L4045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4045) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L4045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4045) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L4045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4045) **return_statement** `return FALSE;`
- [L4047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4047) **cast_expression** `( GLMSG::SNET_GM_SET_PRIVATE_MARKET*) nmg`
- [L4047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4047) **init_declarator** `* pNetMsg = ( GLMSG::SNET_GM_SET_PRIVATE_MARKET*) nmg`
- [L4049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4049) **call_expression** `m_pConsoleMsg->Write ( LOG_TEXT_CONSOLE, "<string>", pNetMsg->bEnable? "<string>":"<string>" )`
- [L4049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4049) **conditional_expression** `pNetMsg->bEnable? "<string>":"<string>"`
- [L4051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4051) **call_expression** `SENDTOALLCHANNEL ( nmg )`
- [L4054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4054) **assignment_expression** `NetMsgBrd.bEnable = pNetMsg->bEnable`
- [L4055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4055) **call_expression** `SENDTOALLCLIENT ( &NetMsgBrd )`
- [L4057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4057) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmSetMegaPhone — [L4061–4078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4061-L4078)

`BOOL GLAgentServer::MsgGmSetMegaPhone ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4063) **call_expression** `GetChar ( dwGaeaID )`
- [L4063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4063) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4064) **if_statement** `if ( !pMyChar )`
- [L4064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4064) **return_statement** `return FALSE;`
- [L4064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4064) **unary_expression** `!pMyChar`
- [L4065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4065) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L4065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4065) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L4065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4065) **return_statement** `return FALSE;`
- [L4067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4067) **cast_expression** `( GLMSG::SNET_GM_SET_MEGAPHONE*) nmg`
- [L4067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4067) **init_declarator** `* pNetMsg = ( GLMSG::SNET_GM_SET_MEGAPHONE*) nmg`
- [L4069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4069) **call_expression** `m_pConsoleMsg->Write ( LOG_TEXT_CONSOLE, "<string>", pNetMsg->bEnable? "<string>":"<string>" )`
- [L4069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4069) **conditional_expression** `pNetMsg->bEnable? "<string>":"<string>"`
- [L4071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4071) **call_expression** `SENDTOALLCHANNEL ( nmg )`
- [L4074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4074) **assignment_expression** `NetMsgBrd.bEnable = pNetMsg->bEnable`
- [L4075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4075) **call_expression** `SENDTOALLCLIENT ( &NetMsgBrd )`
- [L4077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4077) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmViewAllPlayer — [L4081–4094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4081-L4094)

`BOOL GLAgentServer::MsgGmViewAllPlayer ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4083) **call_expression** `GetChar ( dwGaeaID )`
- [L4083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4083) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4084) **if_statement** `if ( !pMyChar )`
- [L4084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4084) **return_statement** `return FALSE;`
- [L4084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4084) **unary_expression** `!pMyChar`
- [L4085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4085) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L4085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4085) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L4085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4085) **return_statement** `return FALSE;`
- [L4088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4088) **assignment_expression** `NetMsgFld.dwID = dwGaeaID`
- [L4091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4091) **call_expression** `SENDTOFIELD ( pMyChar->m_dwClientID, &NetMsgFld )`
- [L4093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4093) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmGenChar — [L4099–4152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4099-L4152)

`BOOL GLAgentServer::MsgGmGenChar ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4101) **call_expression** `GetChar ( dwGaeaID )`
- [L4101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4101) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4102) **if_statement** `if ( !pMyChar )`
- [L4102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4102) **return_statement** `return FALSE;`
- [L4102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4102) **unary_expression** `!pMyChar`
- [L4103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4103) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L4103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4103) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L4103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4103) **return_statement** `return FALSE;`
- [L4105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4105) **cast_expression** `(GLMSG::SNETPC_GM_GENCHAR*) nmg`
- [L4105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4105) **init_declarator** `* pNetMsg = (GLMSG::SNETPC_GM_GENCHAR*) nmg`
- [L4110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4110) **binary_expression** `pNetMsg->dwCHARID != 0`
- [L4110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4110) **if_statement** `if ( pNetMsg->dwCHARID != 0 )`
- [L4112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4112) **assignment_expression** `pGenCHAR = GetCharID ( pNetMsg->dwCHARID )`
- [L4112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4112) **call_expression** `GetCharID ( pNetMsg->dwCHARID )`
- [L4116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4116) **assignment_expression** `pGenCHAR = GetChar ( pNetMsg->szNAME )`
- [L4116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4116) **call_expression** `GetChar ( pNetMsg->szNAME )`
- [L4119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4119) **if_statement** `if ( !pGenCHAR )`
- [L4119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4119) **unary_expression** `!pGenCHAR`
- [L4121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4121) **assignment_expression** `NetMsgFB.emFB = EMGM_MOVE2CHAR_FB_FAIL`
- [L4122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4122) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4123) **return_statement** `return FALSE;`
- [L4126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4126) **binary_expression** `pGenCHAR->m_dwCurFieldSvr==FIELDSERVER_MAX`
- [L4126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4126) **if_statement** `if ( pGenCHAR->m_dwCurFieldSvr==FIELDSERVER_MAX )`
- [L4128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4128) **assignment_expression** `NetMsgFB.emFB = EMGM_MOVE2CHAR_FB_TO_CONDITION`
- [L4129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4129) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4130) **return_statement** `return FALSE;`
- [L4133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4133) **binary_expression** `pGenCHAR->m_nChannel!=pMyChar->m_nChannel`
- [L4133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4133) **if_statement** `if ( pGenCHAR->m_nChannel!=pMyChar->m_nChannel )`
- [L4135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4135) **assignment_expression** `NetMsgFB.emFB = EMGM_MOVE2CHAR_FB_CHANNEL`
- [L4136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4136) **assignment_expression** `NetMsgFB.nChannel = pGenCHAR->m_nChannel`
- [L4137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4137) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4138) **return_statement** `return FALSE;`
- [L4143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4143) **assignment_expression** `NetMsgCK.dwCOMMAND_CHARID = pGenCHAR->m_dwCharID`
- [L4144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4144) **assignment_expression** `NetMsgCK.dwTO_CHARID = pMyChar->m_dwCharID`
- [L4145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4145) **call_expression** `SENDTOFIELDSVR ( pMyChar->m_nChannel, pMyChar->m_dwCurFieldSvr, &NetMsgCK )`
- [L4147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4147) **assignment_expression** `NetMsgFB.emFB = EMGM_MOVE2CHAR_FB_OK`
- [L4149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4149) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4151) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmPrintCrowList — [L4155–4169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4155-L4169)

`BOOL GLAgentServer::MsgGmPrintCrowList ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4157) **call_expression** `GetChar ( dwGaeaID )`
- [L4157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4157) **init_declarator** `pCHAR = GetChar ( dwGaeaID )`
- [L4158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4158) **if_statement** `if ( !pCHAR )`
- [L4158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4158) **return_statement** `return FALSE;`
- [L4158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4158) **unary_expression** `!pCHAR`
- [L4159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4159) **binary_expression** `pCHAR->m_dwUserLvl < USER_GM3`
- [L4159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4159) **if_statement** `if ( pCHAR->m_dwUserLvl < USER_GM3 )`
- [L4159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4159) **return_statement** `return FALSE;`
- [L4161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4161) **cast_expression** `(GLMSG::SNET_GM_PRINT_CROWLIST*) nmg`
- [L4161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4161) **init_declarator** `* pNetMsg = (GLMSG::SNET_GM_PRINT_CROWLIST*) nmg`
- [L4164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4164) **assignment_expression** `NetMsgFld.dwFindMob = pNetMsg->dwFindMob`
- [L4165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4165) **assignment_expression** `NetMsgFld.dwGaeaID = dwGaeaID`
- [L4166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4166) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L4168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4168) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmGenMob — [L4171–4190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4171-L4190)

`BOOL GLAgentServer::MsgGmGenMob ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4173) **call_expression** `GetChar ( dwGaeaID )`
- [L4173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4173) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4174) **if_statement** `if ( !pMyChar )`
- [L4174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4174) **return_statement** `return FALSE;`
- [L4174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4174) **unary_expression** `!pMyChar`
- [L4175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4175) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L4175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4175) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L4175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4175) **return_statement** `return FALSE;`
- [L4177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4177) **cast_expression** `(GLMSG::SNET_GM_MOB_GEN*) nmg`
- [L4177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4177) **init_declarator** `* pNetMsg = (GLMSG::SNET_GM_MOB_GEN*) nmg`
- [L4181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4181) **assignment_expression** `NetMsgFld.dwGaeaID = dwGaeaID`
- [L4182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4182) **assignment_expression** `NetMsgFld.wMainID = pNetMsg->wMainID`
- [L4183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4183) **assignment_expression** `NetMsgFld.wSubID = pNetMsg->wSubID`
- [L4184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4184) **assignment_expression** `NetMsgFld.wPosX = pNetMsg->wPosX`
- [L4185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4185) **assignment_expression** `NetMsgFld.wPosY = pNetMsg->wPosY`
- [L4187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4187) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L4189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4189) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmGenMobEx — [L4192–4220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4192-L4220)

`BOOL GLAgentServer::MsgGmGenMobEx ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4194) **call_expression** `GetChar ( dwGaeaID )`
- [L4194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4194) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4195) **if_statement** `if ( !pMyChar )`
- [L4195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4195) **return_statement** `return FALSE;`
- [L4195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4195) **unary_expression** `!pMyChar`
- [L4196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4196) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L4196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4196) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L4196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4196) **return_statement** `return FALSE;`
- [L4198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4198) **cast_expression** `(GLMSG::SNET_GM_MOB_GEN_EX*) nmg`
- [L4198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4198) **init_declarator** `* pNetMsg = (GLMSG::SNET_GM_MOB_GEN_EX*) nmg`
- [L4200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4200) **init_declarator** `sMapID(pNetMsg->wMapMID,pNetMsg->wMapSID)`
- [L4201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4201) **call_expression** `m_sMapList.GetMapList ()`
- [L4201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4201) **init_declarator** `MapsList = m_sMapList.GetMapList ()`
- [L4202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4202) **call_expression** `MapsList.find ( sMapID.dwID )`
- [L4202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4202) **init_declarator** `iter = MapsList.find ( sMapID.dwID )`
- [L4203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4203) **binary_expression** `iter==MapsList.end()`
- [L4203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4203) **call_expression** `MapsList.end()`
- [L4203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4203) **if_statement** `if ( iter==MapsList.end() )`
- [L4203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4203) **return_statement** `return FALSE;`
- [L4206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4206) **assignment_expression** `NetMsgFld.wMobMID = pNetMsg->wMobMID`
- [L4207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4207) **assignment_expression** `NetMsgFld.wMobSID = pNetMsg->wMobSID`
- [L4208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4208) **assignment_expression** `NetMsgFld.wMapMID = pNetMsg->wMapMID`
- [L4209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4209) **assignment_expression** `NetMsgFld.wMapSID = pNetMsg->wMapSID`
- [L4210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4210) **assignment_expression** `NetMsgFld.wPosX = pNetMsg->wPosX`
- [L4211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4211) **assignment_expression** `NetMsgFld.wPosY = pNetMsg->wPosY`
- [L4212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4212) **assignment_expression** `NetMsgFld.wRange = pNetMsg->wRange`
- [L4213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4213) **assignment_expression** `NetMsgFld.wNum = pNetMsg->wNum`
- [L4214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4214) **assignment_expression** `NetMsgFld.dwGaeaID = dwGaeaID`
- [L4216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4216) **call_expression** `SENDTOCHANNEL ( &NetMsgFld, pMyChar->m_nChannel )`
- [L4216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4216) **if_statement** `if ( pNetMsg->bThisChannel )`
- [L4217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4217) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L4219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4219) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmDelMobEx — [L4222–4245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4222-L4245)

`BOOL GLAgentServer::MsgGmDelMobEx ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4224) **call_expression** `GetChar ( dwGaeaID )`
- [L4224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4224) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4225) **if_statement** `if ( !pMyChar )`
- [L4225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4225) **return_statement** `return FALSE;`
- [L4225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4225) **unary_expression** `!pMyChar`
- [L4226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4226) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L4226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4226) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L4226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4226) **return_statement** `return FALSE;`
- [L4228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4228) **cast_expression** `(GLMSG::SNET_GM_MOB_DEL_EX*) nmg`
- [L4228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4228) **init_declarator** `* pNetMsg = (GLMSG::SNET_GM_MOB_DEL_EX*) nmg`
- [L4230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4230) **init_declarator** `sMapID(pNetMsg->wMapMID,pNetMsg->wMapSID)`
- [L4231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4231) **call_expression** `m_sMapList.GetMapList ()`
- [L4231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4231) **init_declarator** `MapsList = m_sMapList.GetMapList ()`
- [L4232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4232) **call_expression** `MapsList.find ( sMapID.dwID )`
- [L4232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4232) **init_declarator** `iter = MapsList.find ( sMapID.dwID )`
- [L4233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4233) **binary_expression** `iter==MapsList.end()`
- [L4233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4233) **call_expression** `MapsList.end()`
- [L4233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4233) **if_statement** `if ( iter==MapsList.end() )`
- [L4233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4233) **return_statement** `return FALSE;`
- [L4236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4236) **assignment_expression** `NetMsgFld.wMobMID = pNetMsg->wMobMID`
- [L4237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4237) **assignment_expression** `NetMsgFld.wMobSID = pNetMsg->wMobSID`
- [L4238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4238) **assignment_expression** `NetMsgFld.wMapMID = pNetMsg->wMapMID`
- [L4239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4239) **assignment_expression** `NetMsgFld.wMapSID = pNetMsg->wMapSID`
- [L4241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4241) **call_expression** `SENDTOCHANNEL ( &NetMsgFld, pMyChar->m_nChannel )`
- [L4241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4241) **if_statement** `if ( pNetMsg->bThisChannel )`
- [L4242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4242) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L4244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4244) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmDelMob — [L4247–4263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4247-L4263)

`BOOL GLAgentServer::MsgGmDelMob( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4249) **call_expression** `GetChar ( dwGaeaID )`
- [L4249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4249) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4250) **if_statement** `if ( !pMyChar )`
- [L4250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4250) **return_statement** `return FALSE;`
- [L4250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4250) **unary_expression** `!pMyChar`
- [L4251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4251) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L4251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4251) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L4251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4251) **return_statement** `return FALSE;`
- [L4253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4253) **cast_expression** `(GLMSG::SNET_GM_MOB_DEL*) nmg`
- [L4253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4253) **init_declarator** `* pNetMsg = (GLMSG::SNET_GM_MOB_DEL*) nmg`
- [L4256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4256) **assignment_expression** `NetMsgFld.dwGaeaID = dwGaeaID`
- [L4257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4257) **assignment_expression** `NetMsgFld.sMobID = pNetMsg->sMobID`
- [L4258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4258) **assignment_expression** `NetMsgFld.bMaterial = pNetMsg->bMaterial`
- [L4260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4260) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L4262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4262) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmMobLevel — [L4265–4274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4265-L4274)

`BOOL GLAgentServer::MsgGmMobLevel ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4267) **call_expression** `GetChar ( dwGaeaID )`
- [L4267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4267) **init_declarator** `pCHAR = GetChar ( dwGaeaID )`
- [L4268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4268) **if_statement** `if ( !pCHAR )`
- [L4268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4268) **return_statement** `return FALSE;`
- [L4268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4268) **unary_expression** `!pCHAR`
- [L4269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4269) **binary_expression** `pCHAR->m_dwUserLvl < USER_GM1`
- [L4269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4269) **if_statement** `if ( pCHAR->m_dwUserLvl < USER_GM1 )`
- [L4269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4269) **return_statement** `return FALSE;`
- [L4271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4271) **call_expression** `SENDTOALLCHANNEL ( nmg )`
- [L4273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4273) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmMobLevelClear — [L4276–4285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4276-L4285)

`BOOL GLAgentServer::MsgGmMobLevelClear ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4278) **call_expression** `GetChar ( dwGaeaID )`
- [L4278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4278) **init_declarator** `pCHAR = GetChar ( dwGaeaID )`
- [L4279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4279) **if_statement** `if ( !pCHAR )`
- [L4279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4279) **return_statement** `return FALSE;`
- [L4279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4279) **unary_expression** `!pCHAR`
- [L4280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4280) **binary_expression** `pCHAR->m_dwUserLvl < USER_GM1`
- [L4280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4280) **if_statement** `if ( pCHAR->m_dwUserLvl < USER_GM1 )`
- [L4280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4280) **return_statement** `return FALSE;`
- [L4282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4282) **call_expression** `SENDTOALLCHANNEL ( nmg )`
- [L4284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4284) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmWhereNPC — [L4287–4302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4287-L4302)

`BOOL GLAgentServer::MsgGmWhereNPC ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4289) **call_expression** `GetChar ( dwGaeaID )`
- [L4289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4289) **init_declarator** `pCHAR = GetChar ( dwGaeaID )`
- [L4290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4290) **if_statement** `if ( !pCHAR )`
- [L4290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4290) **return_statement** `return FALSE;`
- [L4290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4290) **unary_expression** `!pCHAR`
- [L4291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4291) **binary_expression** `pCHAR->m_dwUserLvl < USER_GM3`
- [L4291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4291) **if_statement** `if ( pCHAR->m_dwUserLvl < USER_GM3 )`
- [L4291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4291) **return_statement** `return FALSE;`
- [L4293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4293) **cast_expression** `(GLMSG::SNET_GM_WHERE_NPC*) nmg`
- [L4293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4293) **init_declarator** `* pNetMsg = (GLMSG::SNET_GM_WHERE_NPC*) nmg`
- [L4297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4297) **assignment_expression** `NetMsgFld.nidNPC = pNetMsg->nidNPC`
- [L4298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4298) **assignment_expression** `NetMsgFld.dwGaeaID = dwGaeaID`
- [L4299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4299) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L4301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4301) **return_statement** `return TRUE;`


### GLAgentServer::Msg2FriendAG — [L4308–4333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4308-L4333)

`BOOL GLAgentServer::Msg2FriendAG ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4310) **cast_expression** `(GLMSG::SNETPC_2_FRIEND_AG *) nmg`
- [L4310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4310) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_2_FRIEND_AG *) nmg`
- [L4313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4313) **call_expression** `GetCharID ( pNetMsg->dwCOMMAND_CHARID )`
- [L4313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4313) **init_declarator** `pCHAR = GetCharID ( pNetMsg->dwCOMMAND_CHARID )`
- [L4314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4314) **if_statement** `if ( !pCHAR )`
- [L4314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4314) **return_statement** `return FALSE;`
- [L4314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4314) **unary_expression** `!pCHAR`
- [L4316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4316) **binary_expression** `pNetMsg->emFB==EM2FRIEND_FB_OK`
- [L4316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4316) **if_statement** `if ( pNetMsg->emFB==EM2FRIEND_FB_OK )`
- [L4319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4319) **assignment_expression** `NetMsgFld.sFriendMapID = pNetMsg->sFriendMapID`
- [L4320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4320) **assignment_expression** `NetMsgFld.vFriendPos = pNetMsg->vFriendPos`
- [L4321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4321) **assignment_expression** `NetMsgFld.wItemPosX = pNetMsg->wItemPosX`
- [L4322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4322) **assignment_expression** `NetMsgFld.wItemPosY = pNetMsg->wItemPosY`
- [L4323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4323) **call_expression** `SENDTOFIELD ( pCHAR->m_dwClientID, &NetMsgFld )`
- [L4328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4328) **assignment_expression** `NetMsgFB.emFB = pNetMsg->emFB`
- [L4329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4329) **call_expression** `SENDTOCLIENT ( pCHAR->m_dwClientID, &NetMsgFB )`
- [L4332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4332) **return_statement** `return TRUE;`


### GLAgentServer::Msg2FriendReq — [L4338–4427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4338-L4427)

`BOOL GLAgentServer::Msg2FriendReq ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4340) **cast_expression** `(GLMSG::SNETPC_2_FRIEND_REQ*) nmg`
- [L4340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4340) **init_declarator** `* pNetMsg = (GLMSG::SNETPC_2_FRIEND_REQ*) nmg`
- [L4343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4343) **call_expression** `GetChar ( dwGaeaID )`
- [L4343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4343) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4344) **if_statement** `if ( !pMyChar )`
- [L4344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4344) **return_statement** `return FALSE;`
- [L4344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4344) **unary_expression** `!pMyChar`
- [L4346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4346) **call_expression** `pMyChar->m_mapFriend.find ( pNetMsg->szFRIEND_NAME )`
- [L4346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4346) **init_declarator** `pos = pMyChar->m_mapFriend.find ( pNetMsg->szFRIEND_NAME )`
- [L4347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4347) **binary_expression** `pos==pMyChar->m_mapFriend.end()`
- [L4347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4347) **call_expression** `pMyChar->m_mapFriend.end()`
- [L4347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4347) **if_statement** `if ( pos==pMyChar->m_mapFriend.end() )`
- [L4349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4349) **assignment_expression** `NetMsgFB.emFB = EM2FRIEND_FB_FAIL`
- [L4350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4350) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4351) **return_statement** `return FALSE;`
- [L4356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4356) **init_declarator** `&sFRIEND = (*pos).second`
- [L4359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4359) **if_statement** `if ( !sFRIEND.bONLINE ) // if ( !pFRIEND->bONLINE )`
- [L4359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4359) **unary_expression** `!sFRIEND.bONLINE`
- [L4362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4362) **assignment_expression** `NetMsgFB.emFB = EM2FRIEND_FB_FRIEND_CONDITION`
- [L4363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4363) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4364) **return_statement** `return FALSE;`
- [L4368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4368) **call_expression** `GetCharID ( sFRIEND.nCharID )`
- [L4368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4368) **init_declarator** `pCHAR_FRIEND = GetCharID ( sFRIEND.nCharID )`
- [L4369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4369) **if_statement** `if ( !pCHAR_FRIEND )`
- [L4369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4369) **unary_expression** `!pCHAR_FRIEND`
- [L4371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4371) **assignment_expression** `NetMsgFB.emFB = EM2FRIEND_FB_FRIEND_CONDITION`
- [L4372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4372) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4373) **return_statement** `return FALSE;`
- [L4378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4378) **assignment_expression** `pos = pCHAR_FRIEND->m_mapFriend.find( pMyChar->m_szName )`
- [L4378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4378) **call_expression** `pCHAR_FRIEND->m_mapFriend.find( pMyChar->m_szName )`
- [L4379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4379) **binary_expression** `pos==pCHAR_FRIEND->m_mapFriend.end()`
- [L4379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4379) **call_expression** `pCHAR_FRIEND->m_mapFriend.end()`
- [L4379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4379) **if_statement** `if ( pos==pCHAR_FRIEND->m_mapFriend.end() )`
- [L4381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4381) **assignment_expression** `NetMsgFB.emFB = EM2FRIEND_FB_FAIL`
- [L4382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4382) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4383) **return_statement** `return FALSE;`
- [L4386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4386) **init_declarator** `&sFRIEND2 = (*pos).second`
- [L4389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4389) **call_expression** `sFRIEND2.IsBLOCK()`
- [L4389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4389) **if_statement** `if( sFRIEND2.IsBLOCK() )`
- [L4391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4391) **assignment_expression** `NetMsgFB.emFB = EM2FRIEND_FB_FRIEND_BLOCK`
- [L4392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4392) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4393) **return_statement** `return FALSE;`
- [L4396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4396) **call_expression** `sFRIEND2.IsOFF()`
- [L4396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4396) **if_statement** `if( sFRIEND2.IsOFF() )`
- [L4398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4398) **assignment_expression** `NetMsgFB.emFB = EM2FRIEND_FB_FRIEND_OFF`
- [L4399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4399) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4400) **return_statement** `return FALSE;`
- [L4403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4403) **binary_expression** `pCHAR_FRIEND->m_dwCurFieldSvr==FIELDSERVER_MAX`
- [L4403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4403) **if_statement** `if ( pCHAR_FRIEND->m_dwCurFieldSvr==FIELDSERVER_MAX )`
- [L4405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4405) **assignment_expression** `NetMsgFB.emFB = EM2FRIEND_FB_FRIEND_CONDITION`
- [L4406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4406) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4407) **return_statement** `return FALSE;`
- [L4410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4410) **binary_expression** `pCHAR_FRIEND->m_nChannel!=pMyChar->m_nChannel`
- [L4410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4410) **if_statement** `if ( pCHAR_FRIEND->m_nChannel!=pMyChar->m_nChannel )`
- [L4412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4412) **assignment_expression** `NetMsgFB.emFB = EM2FRIEND_FB_FRIEND_CHANNEL`
- [L4413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4413) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4414) **return_statement** `return FALSE;`
- [L4419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4419) **assignment_expression** `NetMsgCK.dwCOMMAND_CHARID = pMyChar->m_dwCharID`
- [L4420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4420) **assignment_expression** `NetMsgCK.dwFRIEND_CHARID = pCHAR_FRIEND->m_dwCharID`
- [L4421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4421) **assignment_expression** `NetMsgCK.wItemPosX = pNetMsg->wItemPosX`
- [L4422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4422) **assignment_expression** `NetMsgCK.wItemPosY = pNetMsg->wItemPosY`
- [L4423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4423) **call_expression** `SENDTOFIELDSVR ( pCHAR_FRIEND->m_nChannel, pCHAR_FRIEND->m_dwCurFieldSvr, &NetMsgCK )`
- [L4426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4426) **return_statement** `return TRUE;`


### GLAgentServer::MsgGetWhisperMsg — [L4435–4480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4435-L4480)

`BOOL GLAgentServer::MsgGetWhisperMsg( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4437) **cast_expression** `(GLMSG::SNETPC_GM_GETWHISPERMSG*) nmg`
- [L4437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4437) **init_declarator** `* pNetMsg = (GLMSG::SNETPC_GM_GETWHISPERMSG*) nmg`
- [L4439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4439) **call_expression** `GetChar( dwGaeaID )`
- [L4439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4439) **init_declarator** `pMyChar = GetChar( dwGaeaID )`
- [L4440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4440) **if_statement** `if( !pMyChar )`
- [L4440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4440) **return_statement** `return FALSE;`
- [L4440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4440) **unary_expression** `!pMyChar`
- [L4442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4442) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L4442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4442) **if_statement** `if( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L4444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4444) **return_statement** `return FALSE;`
- [L4448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4448) **binary_expression** `strlen( pNetMsg->szNAME ) != 0`
- [L4448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4448) **call_expression** `strlen( pNetMsg->szNAME )`
- [L4448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4448) **if_statement** `if( strlen( pNetMsg->szNAME ) != 0 )`
- [L4451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4451) **assignment_expression** `pTo_CHAR = GetChar( pNetMsg->szNAME )`
- [L4451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4451) **call_expression** `GetChar( pNetMsg->szNAME )`
- [L4452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4452) **if_statement** `if( pTo_CHAR )`
- [L4455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4455) **init_declarator** `bAdd = TRUE`
- [L4456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4456) **assignment_expression** `i = 0`
- [L4456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4456) **binary_expression** `i < pTo_CHAR->m_vecGetWhisperList.size()`
- [L4456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4456) **call_expression** `pTo_CHAR->m_vecGetWhisperList.size()`
- [L4456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4456) **for_statement** `for( i = 0; i < pTo_CHAR->m_vecGetWhisperList.size(); i++ )`
- [L4456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4456) **update_expression** `i++`
- [L4458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4458) **binary_expression** `dwClientID == pTo_CHAR->m_vecGetWhisperList[i].dwClientID`
- [L4458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4458) **if_statement** `if( dwClientID == pTo_CHAR->m_vecGetWhisperList[i].dwClientID && dwGaeaID == pTo_CHAR->m_vecGetWhisperList[i].dwGaeaID )`
- [L4458–4459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4458-L4459) **binary_expression** `dwClientID == pTo_CHAR->m_vecGetWhisperList[i].dwClientID && dwGaeaID == pTo_CHAR->m_vecGetWhisperList[i].dwGaeaID`
- [L4459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4459) **binary_expression** `dwGaeaID == pTo_CHAR->m_vecGetWhisperList[i].dwGaeaID`
- [L4461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4461) **assignment_expression** `bAdd = FALSE`
- [L4461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4461) **break_statement** `break;`
- [L4464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4464) **if_statement** `if( bAdd )`
- [L4467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4467) **assignment_expression** `WhisperList.dwClientID = dwClientID`
- [L4468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4468) **assignment_expression** `WhisperList.dwGaeaID = dwGaeaID`
- [L4469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4469) **call_expression** `pTo_CHAR->m_vecGetWhisperList.push_back( WhisperList )`
- [L4471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4471) **assignment_expression** `pMyChar->m_GmWhisperList.dwGaeaID = pTo_CHAR->m_dwGaeaID`
- [L4472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4472) **assignment_expression** `pMyChar->m_GmWhisperList.dwClientID = pTo_CHAR->m_dwClientID`
- [L4473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4473) **assignment_expression** `pMyChar->m_bViewWhisperMSG = TRUE`
- [L4477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4477) **assignment_expression** `pMyChar->m_bViewWhisperMSG = FALSE`
- [L4479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4479) **return_statement** `return TRUE;`


### GLAgentServer::MsgMove2Char — [L4485–4540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4485-L4540)

`BOOL GLAgentServer::MsgMove2Char ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4487) **cast_expression** `(GLMSG::SNETPC_GM_MOVE2CHAR*) nmg`
- [L4487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4487) **init_declarator** `* pNetMsg = (GLMSG::SNETPC_GM_MOVE2CHAR*) nmg`
- [L4490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4490) **call_expression** `GetChar ( dwGaeaID )`
- [L4490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4490) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4491) **if_statement** `if ( !pMyChar )`
- [L4491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4491) **return_statement** `return FALSE;`
- [L4491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4491) **unary_expression** `!pMyChar`
- [L4493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4493) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L4493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4493) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L4495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4495) **assignment_expression** `NetMsgFB.emFB = EMGM_MOVE2CHAR_FB_FAIL`
- [L4496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4496) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4497) **return_statement** `return FALSE;`
- [L4502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4502) **binary_expression** `pNetMsg->dwCHARID != 0`
- [L4502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4502) **if_statement** `if ( pNetMsg->dwCHARID != 0 )`
- [L4504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4504) **assignment_expression** `pTO_CHAR = GetCharID ( pNetMsg->dwCHARID )`
- [L4504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4504) **call_expression** `GetCharID ( pNetMsg->dwCHARID )`
- [L4508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4508) **assignment_expression** `pTO_CHAR = GetChar ( pNetMsg->szNAME )`
- [L4508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4508) **call_expression** `GetChar ( pNetMsg->szNAME )`
- [L4511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4511) **if_statement** `if ( !pTO_CHAR )`
- [L4511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4511) **unary_expression** `!pTO_CHAR`
- [L4513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4513) **assignment_expression** `NetMsgFB.emFB = EMGM_MOVE2CHAR_FB_FAIL`
- [L4514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4514) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4515) **return_statement** `return FALSE;`
- [L4518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4518) **binary_expression** `pTO_CHAR->m_dwCurFieldSvr==FIELDSERVER_MAX`
- [L4518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4518) **if_statement** `if ( pTO_CHAR->m_dwCurFieldSvr==FIELDSERVER_MAX )`
- [L4520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4520) **assignment_expression** `NetMsgFB.emFB = EMGM_MOVE2CHAR_FB_TO_CONDITION`
- [L4521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4521) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4522) **return_statement** `return FALSE;`
- [L4525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4525) **binary_expression** `pTO_CHAR->m_nChannel!=pMyChar->m_nChannel`
- [L4525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4525) **if_statement** `if ( pTO_CHAR->m_nChannel!=pMyChar->m_nChannel )`
- [L4527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4527) **assignment_expression** `NetMsgFB.emFB = EMGM_MOVE2CHAR_FB_CHANNEL`
- [L4528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4528) **assignment_expression** `NetMsgFB.nChannel = pTO_CHAR->m_nChannel`
- [L4529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4529) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4530) **return_statement** `return FALSE;`
- [L4535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4535) **assignment_expression** `NetMsgCK.dwCOMMAND_CHARID = pMyChar->m_dwCharID`
- [L4536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4536) **assignment_expression** `NetMsgCK.dwTO_CHARID = pTO_CHAR->m_dwCharID`
- [L4537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4537) **call_expression** `SENDTOFIELDSVR ( pTO_CHAR->m_nChannel, pTO_CHAR->m_dwCurFieldSvr, &NetMsgCK )`
- [L4539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4539) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmChatBlockUA — [L4545–4600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4545-L4600)

`BOOL GLAgentServer::MsgGmChatBlockUA ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4547) **call_expression** `GetChar ( dwGaeaID )`
- [L4547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4547) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4548) **if_statement** `if ( !pMyChar )`
- [L4548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4548) **return_statement** `return FALSE;`
- [L4548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4548) **unary_expression** `!pMyChar`
- [L4549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4549) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L4549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4549) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L4549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4549) **return_statement** `return FALSE;`
- [L4551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4551) **cast_expression** `(GLMSG::SNET_GM_CHAT_BLOCK_UACCOUNT *) nmg`
- [L4551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4551) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_CHAT_BLOCK_UACCOUNT *) nmg`
- [L4554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4554) **call_expression** `GetCharUA ( pNetMsg->szUACCOUNT )`
- [L4554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4554) **init_declarator** `pCHAR = GetCharUA ( pNetMsg->szUACCOUNT )`
- [L4556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4556) **if_statement** `if ( !pCHAR )`
- [L4556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4556) **unary_expression** `!pCHAR`
- [L4558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4558) **assignment_expression** `NetMsgFB.bBLOCK = false`
- [L4559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4559) **binary_expression** `USR_ID_LENGTH+1`
- [L4559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4559) **call_expression** `StringCchCopy ( NetMsgFB.szUACCOUNT, USR_ID_LENGTH+1, pNetMsg->szUACCOUNT )`
- [L4560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4560) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4564) **return_statement** `return FALSE;`
- [L4567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4567) **binary_expression** `pNetMsg->dwBLOCK_MINUTE!=0`
- [L4567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4567) **if_statement** `if ( pNetMsg->dwBLOCK_MINUTE!=0 )`
- [L4570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4570) **call_expression** `CTime::GetCurrentTime()`
- [L4570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4570) **init_declarator** `cBLOCK = CTime::GetCurrentTime()`
- [L4571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4571) **init_declarator** `cSPAN(0,0,pNetMsg->dwBLOCK_MINUTE,0)`
- [L4572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4572) **assignment_expression** `cBLOCK += cSPAN`
- [L4574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4574) **assignment_expression** `pCHAR->m_tCHATBLOCK = cBLOCK.GetTime()`
- [L4574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4574) **call_expression** `cBLOCK.GetTime()`
- [L4579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4579) **assignment_expression** `pCHAR->m_tCHATBLOCK = 0`
- [L4583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4583) **init_declarator** `*pDbAction = new CSetChatBlockTime(pCHAR->m_dwUserID,pCHAR->m_tCHATBLOCK)`
- [L4583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4583) **new_expression** `new CSetChatBlockTime(pCHAR->m_dwUserID,pCHAR->m_tCHATBLOCK)`
- [L4584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4584) **call_expression** `GetDBMan()`
- [L4584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4584) **call_expression** `GetDBMan()->AddJob ( pDbAction )`
- [L4584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4584) **if_statement** `if ( GetDBMan() )`
- [L4588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4588) **assignment_expression** `NetMsgFLD.dwCHARID = pCHAR->m_dwCharID`
- [L4589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4589) **assignment_expression** `NetMsgFLD.dwBLOCK_MINUTE = pNetMsg->dwBLOCK_MINUTE`
- [L4590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4590) **call_expression** `SENDTOALLCHANNEL(&NetMsgFLD)`
- [L4593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4593) **assignment_expression** `NetMsgFB.bBLOCK = true`
- [L4594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4594) **assignment_expression** `NetMsgFB.dwBLOCK_MINUTE = pNetMsg->dwBLOCK_MINUTE`
- [L4595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4595) **call_expression** `StringCchCopy ( NetMsgFB.szCHARNAME, CHAR_SZNAME, pCHAR->m_szName )`
- [L4596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4596) **binary_expression** `USR_ID_LENGTH+1`
- [L4596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4596) **call_expression** `StringCchCopy ( NetMsgFB.szUACCOUNT, USR_ID_LENGTH+1, pCHAR->m_szUserName )`
- [L4597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4597) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4599) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmChatBlockCN — [L4605–4661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4605-L4661)

`BOOL GLAgentServer::MsgGmChatBlockCN ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4607) **call_expression** `GetChar ( dwGaeaID )`
- [L4607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4607) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4608) **if_statement** `if ( !pMyChar )`
- [L4608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4608) **return_statement** `return FALSE;`
- [L4608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4608) **unary_expression** `!pMyChar`
- [L4609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4609) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L4609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4609) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L4609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4609) **return_statement** `return FALSE;`
- [L4611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4611) **cast_expression** `(GLMSG::SNET_GM_CHAT_BLOCK_CHARNAME *) nmg`
- [L4611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4611) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_CHAT_BLOCK_CHARNAME *) nmg`
- [L4614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4614) **call_expression** `GetChar ( pNetMsg->szCHARNAME )`
- [L4614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4614) **init_declarator** `pCHAR = GetChar ( pNetMsg->szCHARNAME )`
- [L4616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4616) **if_statement** `if ( !pCHAR )`
- [L4616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4616) **unary_expression** `!pCHAR`
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4618) **assignment_expression** `NetMsgFB.bBLOCK = false`
- [L4619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4619) **binary_expression** `USR_ID_LENGTH+1`
- [L4619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4619) **call_expression** `StringCchCopy ( NetMsgFB.szUACCOUNT, USR_ID_LENGTH+1, pNetMsg->szCHARNAME )`
- [L4620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4620) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4625) **return_statement** `return FALSE;`
- [L4628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4628) **binary_expression** `pNetMsg->dwBLOCK_MINUTE!=0`
- [L4628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4628) **if_statement** `if ( pNetMsg->dwBLOCK_MINUTE!=0 )`
- [L4631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4631) **call_expression** `CTime::GetCurrentTime()`
- [L4631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4631) **init_declarator** `cBLOCK = CTime::GetCurrentTime()`
- [L4632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4632) **init_declarator** `cSPAN(0,0,pNetMsg->dwBLOCK_MINUTE,0)`
- [L4633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4633) **assignment_expression** `cBLOCK += cSPAN`
- [L4635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4635) **assignment_expression** `pCHAR->m_tCHATBLOCK = cBLOCK.GetTime()`
- [L4635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4635) **call_expression** `cBLOCK.GetTime()`
- [L4640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4640) **assignment_expression** `pCHAR->m_tCHATBLOCK = 0`
- [L4644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4644) **init_declarator** `*pDbAction = new CSetChatBlockTime(pCHAR->m_dwUserID,pCHAR->m_tCHATBLOCK)`
- [L4644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4644) **new_expression** `new CSetChatBlockTime(pCHAR->m_dwUserID,pCHAR->m_tCHATBLOCK)`
- [L4645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4645) **call_expression** `GetDBMan()`
- [L4645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4645) **call_expression** `GetDBMan()->AddJob ( pDbAction )`
- [L4645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4645) **if_statement** `if ( GetDBMan() )`
- [L4649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4649) **assignment_expression** `NetMsgFLD.dwCHARID = pCHAR->m_dwCharID`
- [L4650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4650) **assignment_expression** `NetMsgFLD.dwBLOCK_MINUTE = pNetMsg->dwBLOCK_MINUTE`
- [L4651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4651) **call_expression** `SENDTOALLCHANNEL(&NetMsgFLD)`
- [L4654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4654) **assignment_expression** `NetMsgFB.bBLOCK = true`
- [L4655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4655) **assignment_expression** `NetMsgFB.dwBLOCK_MINUTE = pNetMsg->dwBLOCK_MINUTE`
- [L4656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4656) **call_expression** `StringCchCopy ( NetMsgFB.szCHARNAME, CHAR_SZNAME, pCHAR->m_szName )`
- [L4657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4657) **binary_expression** `USR_ID_LENGTH+1`
- [L4657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4657) **call_expression** `StringCchCopy ( NetMsgFB.szUACCOUNT, USR_ID_LENGTH+1, pCHAR->m_szUserName )`
- [L4658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4658) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4660) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmChatBlockCI — [L4663–4716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4663-L4716)

`BOOL GLAgentServer::MsgGmChatBlockCI ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4665) **call_expression** `GetChar ( dwGaeaID )`
- [L4665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4665) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4666) **if_statement** `if ( !pMyChar )`
- [L4666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4666) **return_statement** `return FALSE;`
- [L4666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4666) **unary_expression** `!pMyChar`
- [L4667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4667) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L4667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4667) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L4667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4667) **return_statement** `return FALSE;`
- [L4669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4669) **cast_expression** `(GLMSG::SNET_GM_CHAT_BLOCK_CHARID *) nmg`
- [L4669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4669) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_CHAT_BLOCK_CHARID *) nmg`
- [L4672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4672) **call_expression** `GetCharID ( pNetMsg->dwCHARID )`
- [L4672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4672) **init_declarator** `pCHAR = GetCharID ( pNetMsg->dwCHARID )`
- [L4673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4673) **if_statement** `if ( !pCHAR )`
- [L4673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4673) **unary_expression** `!pCHAR`
- [L4675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4675) **assignment_expression** `NetMsgFB.bBLOCK = false`
- [L4676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4676) **binary_expression** `USR_ID_LENGTH+1`
- [L4676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4676) **call_expression** `StringCchCopy ( NetMsgFB.szUACCOUNT, USR_ID_LENGTH+1, "<string>" )`
- [L4677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4677) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4678) **return_statement** `return FALSE;`
- [L4681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4681) **binary_expression** `pNetMsg->dwBLOCK_MINUTE!=0`
- [L4681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4681) **if_statement** `if ( pNetMsg->dwBLOCK_MINUTE!=0 )`
- [L4686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4686) **call_expression** `CTime::GetCurrentTime()`
- [L4686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4686) **init_declarator** `cBLOCK = CTime::GetCurrentTime()`
- [L4687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4687) **init_declarator** `cSPAN(0,0,pNetMsg->dwBLOCK_MINUTE,0)`
- [L4688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4688) **assignment_expression** `cBLOCK += cSPAN`
- [L4690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4690) **assignment_expression** `pCHAR->m_tCHATBLOCK = cBLOCK.GetTime()`
- [L4690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4690) **call_expression** `cBLOCK.GetTime()`
- [L4695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4695) **assignment_expression** `pCHAR->m_tCHATBLOCK = 0`
- [L4699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4699) **init_declarator** `*pDbAction = new CSetChatBlockTime(pCHAR->m_dwUserID,pCHAR->m_tCHATBLOCK)`
- [L4699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4699) **new_expression** `new CSetChatBlockTime(pCHAR->m_dwUserID,pCHAR->m_tCHATBLOCK)`
- [L4700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4700) **call_expression** `GetDBMan()`
- [L4700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4700) **call_expression** `GetDBMan()->AddJob ( pDbAction )`
- [L4700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4700) **if_statement** `if ( GetDBMan() )`
- [L4704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4704) **assignment_expression** `NetMsgFLD.dwCHARID = pCHAR->m_dwCharID`
- [L4705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4705) **assignment_expression** `NetMsgFLD.dwBLOCK_MINUTE = pNetMsg->dwBLOCK_MINUTE`
- [L4706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4706) **call_expression** `SENDTOALLCHANNEL(&NetMsgFLD)`
- [L4709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4709) **assignment_expression** `NetMsgFB.bBLOCK = true`
- [L4710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4710) **assignment_expression** `NetMsgFB.dwBLOCK_MINUTE = pNetMsg->dwBLOCK_MINUTE`
- [L4711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4711) **call_expression** `StringCchCopy ( NetMsgFB.szCHARNAME, CHAR_SZNAME, pCHAR->m_szName )`
- [L4712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4712) **binary_expression** `USR_ID_LENGTH+1`
- [L4712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4712) **call_expression** `StringCchCopy ( NetMsgFB.szUACCOUNT, USR_ID_LENGTH+1, pCHAR->m_szUserName )`
- [L4713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4713) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4715) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmWarningMSG — [L4718–4732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4718-L4732)

`BOOL GLAgentServer::MsgGmWarningMSG ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4720) **call_expression** `GetChar ( dwGaeaID )`
- [L4720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4720) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4721) **if_statement** `if ( !pMyChar )`
- [L4721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4721) **return_statement** `return FALSE;`
- [L4721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4721) **unary_expression** `!pMyChar`
- [L4722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4722) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L4722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4722) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L4722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4722) **return_statement** `return FALSE;`
- [L4724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4724) **cast_expression** `(GLMSG::SNET_GM_WARNING_MSG*) nmg`
- [L4724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4724) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_WARNING_MSG*) nmg`
- [L4727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4727) **assignment_expression** `NetMsgBrd.dwGaeaID = dwGaeaID`
- [L4728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4728) **assignment_expression** `NetMsgBrd.bOn = pNetMsg->bOn`
- [L4729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4729) **call_expression** `SENDTOALLCHANNEL ( &NetMsgBrd )`
- [L4731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4731) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmShowMeTheMoney — [L4734–4750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4734-L4750)

`BOOL GLAgentServer::MsgGmShowMeTheMoney ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4736) **binary_expression** `defined(_RELEASED) \|\| defined(KRT_PARAM)`
- [L4737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4737) **call_expression** `GetChar ( dwGaeaID )`
- [L4737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4737) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4738) **if_statement** `if ( !pMyChar )`
- [L4738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4738) **return_statement** `return FALSE;`
- [L4738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4738) **unary_expression** `!pMyChar`
- [L4739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4739) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L4739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4739) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L4739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4739) **return_statement** `return FALSE;`
- [L4741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4741) **cast_expression** `(GLMSG::SNET_GM_SHOWMETHEMONEY*) nmg`
- [L4741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4741) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_SHOWMETHEMONEY*) nmg`
- [L4744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4744) **assignment_expression** `NetMsgBrd.dwGaeaID = dwGaeaID`
- [L4745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4745) **assignment_expression** `NetMsgBrd.llMoney = pNetMsg->llMoney`
- [L4746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4746) **call_expression** `SENDTOALLCHANNEL( &NetMsgBrd )`
- [L4749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4749) **return_statement** `return TRUE;`


### GLAgentServer::MsgUserCharInfo4NAME — [L4752–4776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4752-L4776)

`BOOL GLAgentServer::MsgUserCharInfo4NAME ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4754) **call_expression** `GetChar ( dwGaeaID )`
- [L4754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4754) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4755) **if_statement** `if ( !pMyChar )`
- [L4755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4755) **return_statement** `return FALSE;`
- [L4755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4755) **unary_expression** `!pMyChar`
- [L4757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4757) **cast_expression** `(GLMSG::SNET_USER_CHAR_INFO_4NAME *) nmg`
- [L4757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4757) **init_declarator** `*pNetMsg = (GLMSG::SNET_USER_CHAR_INFO_4NAME *) nmg`
- [L4760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4760) **call_expression** `GetChar ( pNetMsg->szCHARNAME )`
- [L4760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4760) **init_declarator** `pCHAR = GetChar ( pNetMsg->szCHARNAME )`
- [L4761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4761) **if_statement** `if ( !pCHAR )`
- [L4761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4761) **unary_expression** `!pCHAR`
- [L4763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4763) **call_expression** `StringCchCopy ( NetMsgFB.szCHARNAME, CHAR_SZNAME, "<string>" )`
- [L4764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4764) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4766) **return_statement** `return FALSE;`
- [L4771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4771) **assignment_expression** `NetMsgFld.dwCHARID = pCHAR->m_dwCharID`
- [L4772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4772) **assignment_expression** `NetMsgFld.dwCLIENTID_FB = dwClientID`
- [L4773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4773) **call_expression** `SENDTOALLCHANNEL( &NetMsgFld )`
- [L4775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4775) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmCharInfo4NAME — [L4778–4812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4778-L4812)

`BOOL GLAgentServer::MsgGmCharInfo4NAME ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4780) **call_expression** `GetChar ( dwGaeaID )`
- [L4780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4780) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4781) **if_statement** `if ( !pMyChar )`
- [L4781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4781) **return_statement** `return FALSE;`
- [L4781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4781) **unary_expression** `!pMyChar`
- [L4782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4782) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L4782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4782) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L4782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4782) **return_statement** `return FALSE;`
- [L4784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4784) **cast_expression** `(GLMSG::SNET_GM_CHAR_INFO_4NAME *) nmg`
- [L4784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4784) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_CHAR_INFO_4NAME *) nmg`
- [L4787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4787) **call_expression** `GetChar ( pNetMsg->szCHARNAME )`
- [L4787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4787) **init_declarator** `pCHAR = GetChar ( pNetMsg->szCHARNAME )`
- [L4788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4788) **if_statement** `if ( !pCHAR )`
- [L4788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4788) **unary_expression** `!pCHAR`
- [L4790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4790) **call_expression** `StringCchCopy ( NetMsgFB.szCHARNAME, CHAR_SZNAME, "<string>" )`
- [L4791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4791) **binary_expression** `USR_ID_LENGTH+1`
- [L4791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4791) **call_expression** `StringCchCopy ( NetMsgFB.szUACCOUNT, USR_ID_LENGTH+1, "<string>" )`
- [L4792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4792) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4793) **return_statement** `return FALSE;`
- [L4797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4797) **call_expression** `StringCchCopy ( NetMsgFB.szCHARNAME, CHAR_SZNAME, pCHAR->m_szName )`
- [L4798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4798) **binary_expression** `USR_ID_LENGTH+1`
- [L4798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4798) **call_expression** `StringCchCopy ( NetMsgFB.szUACCOUNT, USR_ID_LENGTH+1, pCHAR->m_szUserName )`
- [L4800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4800) **assignment_expression** `NetMsgFB.dwCHANNEL = (DWORD) pCHAR->m_nChannel`
- [L4800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4800) **cast_expression** `(DWORD) pCHAR->m_nChannel`
- [L4801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4801) **assignment_expression** `NetMsgFB.dwCHARID = pCHAR->m_dwCharID`
- [L4802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4802) **assignment_expression** `NetMsgFB.dwGAEAID = pCHAR->m_dwGaeaID`
- [L4803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4803) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4807) **assignment_expression** `NetMsgFld.dwCHARID = pCHAR->m_dwCharID`
- [L4808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4808) **assignment_expression** `NetMsgFld.dwCLIENTID_FB = dwClientID`
- [L4809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4809) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L4811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4811) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmCharInfo4CID — [L4814–4848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4814-L4848)

`BOOL GLAgentServer::MsgGmCharInfo4CID ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4816) **call_expression** `GetChar ( dwGaeaID )`
- [L4816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4816) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L4817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4817) **if_statement** `if ( !pMyChar )`
- [L4817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4817) **return_statement** `return FALSE;`
- [L4817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4817) **unary_expression** `!pMyChar`
- [L4818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4818) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L4818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4818) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L4818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4818) **return_statement** `return FALSE;`
- [L4820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4820) **cast_expression** `(GLMSG::SNET_GM_CHAR_INFO_4CHARID *) nmg`
- [L4820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4820) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_CHAR_INFO_4CHARID *) nmg`
- [L4823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4823) **call_expression** `GetCharID ( pNetMsg->dwCHARID )`
- [L4823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4823) **init_declarator** `pCHAR = GetCharID ( pNetMsg->dwCHARID )`
- [L4824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4824) **if_statement** `if ( !pCHAR )`
- [L4824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4824) **unary_expression** `!pCHAR`
- [L4826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4826) **call_expression** `StringCchCopy ( NetMsgFB.szCHARNAME, CHAR_SZNAME, "<string>" )`
- [L4827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4827) **binary_expression** `USR_ID_LENGTH+1`
- [L4827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4827) **call_expression** `StringCchCopy ( NetMsgFB.szUACCOUNT, USR_ID_LENGTH+1, "<string>" )`
- [L4828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4828) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4829) **return_statement** `return FALSE;`
- [L4833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4833) **call_expression** `StringCchCopy ( NetMsgFB.szCHARNAME, CHAR_SZNAME, pCHAR->m_szName )`
- [L4834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4834) **binary_expression** `USR_ID_LENGTH+1`
- [L4834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4834) **call_expression** `StringCchCopy ( NetMsgFB.szUACCOUNT, USR_ID_LENGTH+1, pCHAR->m_szUserName )`
- [L4836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4836) **assignment_expression** `NetMsgFB.dwCHANNEL = (DWORD) pCHAR->m_nChannel`
- [L4836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4836) **cast_expression** `(DWORD) pCHAR->m_nChannel`
- [L4837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4837) **assignment_expression** `NetMsgFB.dwCHARID = pCHAR->m_dwCharID`
- [L4838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4838) **assignment_expression** `NetMsgFB.dwGAEAID = pCHAR->m_dwGaeaID`
- [L4839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4839) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4843) **assignment_expression** `NetMsgFld.dwCHARID = pCHAR->m_dwCharID`
- [L4844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4844) **assignment_expression** `NetMsgFld.dwCLIENTID_FB = dwClientID`
- [L4845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4845) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L4847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4847) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmCharInfoFldFB — [L4850–4857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4850-L4857)

`BOOL GLAgentServer::MsgGmCharInfoFldFB ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4852) **cast_expression** `(GLMSG::SNET_GM_CHAR_INFO_FLD_FB *) nmg`
- [L4852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4852) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_CHAR_INFO_FLD_FB *) nmg`
- [L4854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4854) **call_expression** `SENDTOCLIENT ( pNetMsg->dwCLIENTID_FB, pNetMsg )`
- [L4856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4856) **return_statement** `return TRUE;`


### GLAgentServer::MsgUserCharInfoFldFB — [L4859–4866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4859-L4866)

`BOOL GLAgentServer::MsgUserCharInfoFldFB ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4861) **cast_expression** `(GLMSG::SNET_USER_CHAR_INFO_FLD_FB *) nmg`
- [L4861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4861) **init_declarator** `*pNetMsg = (GLMSG::SNET_USER_CHAR_INFO_FLD_FB *) nmg`
- [L4863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4863) **call_expression** `SENDTOCLIENT ( pNetMsg->dwCLIENTID_FB, pNetMsg )`
- [L4865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4865) **return_statement** `return TRUE;`


### GLAgentServer::MsgMove2CharAG — [L4871–4894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4871-L4894)

`BOOL GLAgentServer::MsgMove2CharAG ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4873) **cast_expression** `(GLMSG::SNETPC_GM_MOVE2CHAR_AG *) nmg`
- [L4873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4873) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_GM_MOVE2CHAR_AG *) nmg`
- [L4876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4876) **call_expression** `GetCharID ( pNetMsg->dwCOMMAND_CHARID )`
- [L4876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4876) **init_declarator** `pCHAR = GetCharID ( pNetMsg->dwCOMMAND_CHARID )`
- [L4877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4877) **if_statement** `if ( !pCHAR )`
- [L4877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4877) **return_statement** `return FALSE;`
- [L4877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4877) **unary_expression** `!pCHAR`
- [L4879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4879) **binary_expression** `pNetMsg->emFB==EMGM_MOVE2CHAR_FB_OK`
- [L4879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4879) **if_statement** `if ( pNetMsg->emFB==EMGM_MOVE2CHAR_FB_OK )`
- [L4882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4882) **assignment_expression** `NetMsgFld.sToMapID = pNetMsg->sToMapID`
- [L4883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4883) **assignment_expression** `NetMsgFld.vToPos = pNetMsg->vToPos`
- [L4884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4884) **call_expression** `SENDTOFIELD ( pCHAR->m_dwClientID, &NetMsgFld )`
- [L4889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4889) **assignment_expression** `NetMsgFB.emFB = pNetMsg->emFB`
- [L4890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4890) **call_expression** `SENDTOCLIENT ( pCHAR->m_dwClientID, &NetMsgFB )`
- [L4893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4893) **return_statement** `return TRUE;`


### GLAgentServer::MsgClubBattleRemainTime — [L4896–4910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4896-L4910)

`BOOL GLAgentServer::MsgClubBattleRemainTime ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4898–4899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4898-L4899) **init_declarator** `* pNetMsg = (GLMSG::SNETPC_SERVER_CLUB_BATTLE_REMAIN_AG*) nmg`
- [L4899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4899) **cast_expression** `(GLMSG::SNETPC_SERVER_CLUB_BATTLE_REMAIN_AG*) nmg`
- [L4901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4901) **call_expression** `GetChar ( pNetMsg->dwGaeaID )`
- [L4901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4901) **init_declarator** `pChar = GetChar ( pNetMsg->dwGaeaID )`
- [L4902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4902) **if_statement** `if ( pChar )`
- [L4905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4905) **assignment_expression** `NetMsgBrd.dwTime = GLGuidanceAgentMan().GetInstance().GetRemainTime ()`
- [L4905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4905) **call_expression** `GLGuidanceAgentMan()`
- [L4905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4905) **call_expression** `GLGuidanceAgentMan().GetInstance()`
- [L4905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4905) **call_expression** `GLGuidanceAgentMan().GetInstance().GetRemainTime ()`
- [L4906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4906) **call_expression** `SENDTOCLIENT ( pChar->m_dwClientID, &NetMsgBrd )`
- [L4909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4909) **return_statement** `return TRUE;`


### GLAgentServer::MsgClubDeathMatchRemainTime — [L4912–4926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4912-L4926)

`BOOL GLAgentServer::MsgClubDeathMatchRemainTime ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4914–4915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4914-L4915) **init_declarator** `* pNetMsg = (GLMSG::SNETPC_SERVER_CLUB_DEATHMATCH_REMAIN_AG*) nmg`
- [L4915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4915) **cast_expression** `(GLMSG::SNETPC_SERVER_CLUB_DEATHMATCH_REMAIN_AG*) nmg`
- [L4917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4917) **call_expression** `GetChar ( pNetMsg->dwGaeaID )`
- [L4917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4917) **init_declarator** `pChar = GetChar ( pNetMsg->dwGaeaID )`
- [L4918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4918) **if_statement** `if ( pChar )`
- [L4921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4921) **assignment_expression** `NetMsgBrd.dwTime = GLClubDeathMatchAgentMan().GetInstance().GetRemainTime ()`
- [L4921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4921) **call_expression** `GLClubDeathMatchAgentMan()`
- [L4921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4921) **call_expression** `GLClubDeathMatchAgentMan().GetInstance()`
- [L4921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4921) **call_expression** `GLClubDeathMatchAgentMan().GetInstance().GetRemainTime ()`
- [L4922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4922) **call_expression** `SENDTOCLIENT ( pChar->m_dwClientID, &NetMsgBrd )`
- [L4925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4925) **return_statement** `return TRUE;`


### GLAgentServer::MsgClubCDCertifyIngBrd — [L4930–4935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4930-L4935)

`BOOL GLAgentServer::MsgClubCDCertifyIngBrd ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4932) **call_expression** `SENDTOALLCLIENT ( nmg )`
- [L4934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4934) **return_statement** `return TRUE;`


### GLAgentServer::MsgClubCDCertifyBrd — [L4937–4942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4937-L4942)

`BOOL GLAgentServer::MsgClubCDCertifyBrd ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4939) **call_expression** `SENDTOALLCLIENT ( nmg )`
- [L4941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4941) **return_statement** `return TRUE;`


### GLAgentServer::MsgMarketOpenCheck — [L4944–4954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4944-L4954)

`BOOL GLAgentServer::MsgMarketOpenCheck ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4946) **call_expression** `GetChar(dwGaeaID)`
- [L4946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4946) **init_declarator** `pMyChar = GetChar(dwGaeaID)`
- [L4948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4948) **binary_expression** `pMyChar == NULL`
- [L4948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4948) **if_statement** `if( pMyChar == NULL )`
- [L4950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4950) **call_expression** `m_pConsoleMsg->Write( LOG_TEXT_CONSOLE, "<string>", dwGaeaID )`
- [L4953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4953) **return_statement** `return TRUE;`


### GLAgentServer::MsgClubBattleKillUpdate — [L4956–4967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4956-L4967)

`BOOL GLAgentServer::MsgClubBattleKillUpdate ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4958) **cast_expression** `(GLMSG::SNET_CLUB_BATTLE_KILL_UPDATE_AGT*) nmg`
- [L4958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4958) **init_declarator** `* pNetMsg = (GLMSG::SNET_CLUB_BATTLE_KILL_UPDATE_AGT*) nmg`
- [L4960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4960) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L4960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4960) **init_declarator** `* pClub = m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L4961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4961) **if_statement** `if ( !pClub )`
- [L4961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4961) **return_statement** `return FALSE;`
- [L4961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4961) **unary_expression** `!pClub`
- [L4963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4963) **call_expression** `pClub->KillBattleClubMem( pNetMsg->dwBattleClubID, pNetMsg->wKillPoint )`
- [L4964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4964) **call_expression** `pClub->DeathBattleClubMem( pNetMsg->dwBattleClubID, pNetMsg->wDeathPoint )`
- [L4966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4966) **return_statement** `return TRUE;`


### GLAgentServer::MsgClubBattleLastKillUpdate — [L4969–4979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4969-L4979)

`BOOL GLAgentServer::MsgClubBattleLastKillUpdate( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4971) **cast_expression** `(GLMSG::SNET_CLUB_BATTLE_LAST_KILL_UPDATE_AGT*) nmg`
- [L4971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4971) **init_declarator** `* pNetMsg = (GLMSG::SNET_CLUB_BATTLE_LAST_KILL_UPDATE_AGT*) nmg`
- [L4973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4973) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwClubID_A )`
- [L4973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4973) **init_declarator** `* pClub = m_cClubMan.GetClub ( pNetMsg->dwClubID_A )`
- [L4974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4974) **if_statement** `if ( !pClub )`
- [L4974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4974) **return_statement** `return FALSE;`
- [L4974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4974) **unary_expression** `!pClub`
- [L4976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4976) **call_expression** `pClub->SetLastBattlePoint( pNetMsg->dwClubID_B, pNetMsg->wKillPoint, pNetMsg->wDeathPoint )`
- [L4978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4978) **return_statement** `return TRUE;`


### GLAgentServer::MsgReqTaxi — [L4981–5044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4981-L5044)

`BOOL GLAgentServer::MsgReqTaxi ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4983) **cast_expression** `(GLMSG::SNETPC_REQ_TAXI*)nmg`
- [L4983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4983) **init_declarator** `* pNetMsg = (GLMSG::SNETPC_REQ_TAXI*)nmg`
- [L4987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4987) **call_expression** `GetChar(dwGaeaID)`
- [L4987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4987) **init_declarator** `pMyChar = GetChar(dwGaeaID)`
- [L4988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4988) **if_statement** `if ( !pMyChar )`
- [L4988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4988) **return_statement** `return FALSE;`
- [L4988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4988) **unary_expression** `!pMyChar`
- [L4991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4991) **call_expression** `GLTaxiStation::GetInstance()`
- [L4991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L4991) **call_expression** `GLTaxiStation::GetInstance().GetTaxiMap ( pNetMsg->dwSelectMap )`
