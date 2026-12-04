# RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp — part 4

[Back to file index](GLAgentServerMsg.cpp.md)

- [L2917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2917) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L2917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2917) **return_statement** `return FALSE;`
- [L2919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2919) **call_expression** `SENDTOALLCHANNEL ( nmg )`
- [L2921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2921) **return_statement** `return TRUE;`


### GLAgentServer::MsgServerCtrlTime — [L2924–2936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2924-L2936)

`BOOL GLAgentServer::MsgServerCtrlTime ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2926) **call_expression** `GetChar ( dwGaeaID )`
- [L2926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2926) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L2927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2927) **if_statement** `if ( !pMyChar )`
- [L2927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2927) **return_statement** `return FALSE;`
- [L2927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2927) **unary_expression** `!pMyChar`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2928) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2928) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2928) **return_statement** `return FALSE;`
- [L2930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2930) **cast_expression** `(GLMSG::SNETSERVER_CTRL_TIME *)nmg`
- [L2930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2930) **init_declarator** `*pNetMsg = (GLMSG::SNETSERVER_CTRL_TIME *)nmg`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2931) **call_expression** `GLPeriod::GetInstance()`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2931) **call_expression** `GLPeriod::GetInstance().SetHour ( pNetMsg->dwTime )`
- [L2933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2933) **call_expression** `SENDTOALLCHANNEL ( pNetMsg )`
- [L2935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2935) **return_statement** `return TRUE;`


### GLAgentServer::MsgServerCtrlMonth — [L2938–2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2938-L2949)

`BOOL GLAgentServer::MsgServerCtrlMonth ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2940) **call_expression** `GetChar ( dwGaeaID )`
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2940) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L2941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2941) **if_statement** `if ( !pMyChar )`
- [L2941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2941) **return_statement** `return FALSE;`
- [L2941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2941) **unary_expression** `!pMyChar`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2942) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2942) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2942) **return_statement** `return FALSE;`
- [L2944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2944) **cast_expression** `(GLMSG::SNETSERVER_CTRL_MONTH *)nmg`
- [L2944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2944) **init_declarator** `*pNetMsg = (GLMSG::SNETSERVER_CTRL_MONTH *)nmg`
- [L2948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2948) **return_statement** `return TRUE;`


### GLAgentServer::MsgBlockDetected — [L2951–2975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2951-L2975)

`BOOL GLAgentServer::MsgBlockDetected ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2953) **call_expression** `GetChar ( dwGaeaID )`
- [L2953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2953) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2954) **if_statement** `if ( !pMyChar )`
- [L2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2954) **return_statement** `return FALSE;`
- [L2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2954) **unary_expression** `!pMyChar`
- [L2956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2956) **cast_expression** `(GLMSG::SNET_BLOCK_DETECTED*) nmg`
- [L2956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2956) **init_declarator** `*pNetMsg = (GLMSG::SNET_BLOCK_DETECTED*) nmg`
- [L2957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2957) **binary_expression** `pMyChar->m_dwCharID == pNetMsg->dwCHARID`
- [L2957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2957) **if_statement** `if ( pMyChar->m_dwCharID == pNetMsg->dwCHARID )`
- [L2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2959) **call_expression** `CDebugSet::GetCurTime ()`
- [L2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2959) **init_declarator** `strTIME = CDebugSet::GetCurTime ()`
- [L2960–2963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2960-L2963) **call_expression** `CDebugSet::ToFile ( "<string>", "<string>", strTIME.c_str(), pMyChar->m_szUserName, pMyChar->m_dwUserID, pMyChar->m_szName, pMyChar->m_dwCharID, pNetMsg->dwDETECTED, pNetMsg->szINFO )`
- [L2961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2961) **call_expression** `strTIME.c_str()`
- [L2965–2969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2965-L2969) **init_declarator** `*pDbAction = new CLogHackProgram( pMyChar->m_dwUserID, pMyChar->m_dwCharID, (int) pNetMsg->dwDETECTED, pNetMsg->szINFO )`
- [L2965–2969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2965-L2969) **new_expression** `new CLogHackProgram( pMyChar->m_dwUserID, pMyChar->m_dwCharID, (int) pNetMsg->dwDETECTED, pNetMsg->szINFO )`
- [L2968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2968) **cast_expression** `(int) pNetMsg->dwDETECTED`
- [L2970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2970) **call_expression** `GLAgentServer::GetInstance()`
- [L2970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2970) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L2970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2970) **init_declarator** `*pDbMan = GLAgentServer::GetInstance().GetDBMan()`
- [L2971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2971) **call_expression** `pDbMan->AddJob ( pDbAction )`
- [L2971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2971) **if_statement** `if ( pDbMan )`
- [L2974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2974) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmKickUser — [L2980–3033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2980-L3033)

`BOOL GLAgentServer::MsgGmKickUser ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2982) **call_expression** `GetChar ( dwGaeaID )`
- [L2982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2982) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L2983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2983) **if_statement** `if ( !pMyChar )`
- [L2983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2983) **return_statement** `return FALSE;`
- [L2983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2983) **unary_expression** `!pMyChar`
- [L2984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2984) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L2984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2984) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L2984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2984) **return_statement** `return FALSE;`
- [L2986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2986) **cast_expression** `(GLMSG::SNET_GM_KICK_USER*) nmg`
- [L2986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2986) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_KICK_USER*) nmg`
- [L2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2988) **if_statement** `if ( pNetMsg->bGaeaID )`
- [L2990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2990) **binary_expression** `i < m_dwMaxClient`
- [L2990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2990) **for_statement** `for(int i=0; i < m_dwMaxClient; i++)`
- [L2990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2990) **init_declarator** `i=0`
- [L2990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2990) **update_expression** `i++`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2992) **binary_expression** `i == dwGaeaID`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2992) **continue_statement** `continue;`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2992) **if_statement** `if( i == dwGaeaID )`
- [L2993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2993) **init_declarator** `pTarChar = m_PCArray[i]`
- [L2994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2994) **if_statement** `if ( pTarChar )`
- [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2996) **assignment_expression** `NetMsgFld.dwID = pTarChar->m_dwCharID`
- [L2997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2997) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L3000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3000) **call_expression** `SENDTOCLIENT ( pTarChar->m_dwClientID, &NetMsgProc )`
- [L3001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3001) **call_expression** `ReserveDropOutPC ( i )`
- [L3005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3005) **if_statement** `if ( pNetMsg->bName )`
- [L3007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3007) **call_expression** `GetChar ( pNetMsg->szNAME )`
- [L3007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3007) **init_declarator** `pTarChar = GetChar ( pNetMsg->szNAME )`
- [L3008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3008) **if_statement** `if ( !pTarChar )`
- [L3008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3008) **return_statement** `return FALSE;`
- [L3008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3008) **unary_expression** `!pTarChar`
- [L3011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3011) **assignment_expression** `NetMsgFld.dwID = pTarChar->m_dwCharID`
- [L3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3012) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L3015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3015) **call_expression** `SENDTOCLIENT ( pTarChar->m_dwClientID, &NetMsgProc )`
- [L3017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3017) **call_expression** `ReserveDropOutPC ( pTarChar->m_dwGaeaID )`
- [L3020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3020) **call_expression** `GetCharID ( pNetMsg->dwID )`
- [L3020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3020) **init_declarator** `pTarChar = GetCharID ( pNetMsg->dwID )`
- [L3021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3021) **if_statement** `if ( !pTarChar )`
- [L3021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3021) **return_statement** `return FALSE;`
- [L3021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3021) **unary_expression** `!pTarChar`
- [L3024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3024) **assignment_expression** `NetMsgFld.dwID = pNetMsg->dwID`
- [L3025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3025) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L3028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3028) **call_expression** `SENDTOCLIENT ( pTarChar->m_dwClientID, &NetMsgProc )`
- [L3029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3029) **call_expression** `ReserveDropOutPC ( pTarChar->m_dwGaeaID )`
- [L3032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3032) **return_statement** `return TRUE;`


### GLAgentServer::MsgGMMove2Gate — [L3035–3050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3035-L3050)

`BOOL GLAgentServer::MsgGMMove2Gate ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3037) **call_expression** `GetChar ( dwGaeaID )`
- [L3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3037) **init_declarator** `pCHAR = GetChar ( dwGaeaID )`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3038) **if_statement** `if ( !pCHAR )`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3038) **return_statement** `return FALSE;`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3038) **unary_expression** `!pCHAR`
- [L3039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3039) **binary_expression** `pCHAR->m_dwUserLvl < USER_GM3`
- [L3039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3039) **if_statement** `if ( pCHAR->m_dwUserLvl < USER_GM3 )`
- [L3039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3039) **return_statement** `return FALSE;`
- [L3041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3041) **cast_expression** `(GLMSG::SNET_GM_MOVE2GATE*) nmg`
- [L3041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3041) **init_declarator** `* pNetMsg = (GLMSG::SNET_GM_MOVE2GATE*) nmg`
- [L3044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3044) **assignment_expression** `NetMsgFld.dwGATE = pNetMsg->dwGATE`
- [L3045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3045) **assignment_expression** `NetMsgFld.dwGaeaID = dwGaeaID`
- [L3047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3047) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L3049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3049) **return_statement** `return TRUE;`


### GLAgentServer::MsgGMMove2Pos — [L3055–3072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3055-L3072)

`BOOL GLAgentServer::MsgGMMove2Pos ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3057) **call_expression** `GetChar ( dwGaeaID )`
- [L3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3057) **init_declarator** `pCHAR = GetChar ( dwGaeaID )`
- [L3058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3058) **if_statement** `if ( !pCHAR )`
- [L3058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3058) **return_statement** `return FALSE;`
- [L3058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3058) **unary_expression** `!pCHAR`
- [L3059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3059) **binary_expression** `pCHAR->m_dwUserLvl < USER_GM3`
- [L3059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3059) **if_statement** `if ( pCHAR->m_dwUserLvl < USER_GM3 )`
- [L3059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3059) **return_statement** `return FALSE;`
- [L3061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3061) **cast_expression** `(GLMSG::SNET_GM_MOVE2MAPPOS*) nmg`
- [L3061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3061) **init_declarator** `* pNetMsg = (GLMSG::SNET_GM_MOVE2MAPPOS*) nmg`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3064) **assignment_expression** `NetMsgFld.nidMAP = pNetMsg->nidMAP`
- [L3065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3065) **assignment_expression** `NetMsgFld.dwGaeaID = dwGaeaID`
- [L3066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3066) **assignment_expression** `NetMsgFld.dwPOSX = pNetMsg->dwPOSX`
- [L3067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3067) **assignment_expression** `NetMsgFld.dwPOSY = pNetMsg->dwPOSY`
- [L3069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3069) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L3071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3071) **return_statement** `return TRUE;`


### GLAgentServer::MsgServerGeneralChat — [L3074–3079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3074-L3079)

`BOOL GLAgentServer::MsgServerGeneralChat ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3076) **call_expression** `SENDTOALLCLIENT ( nmg )`
- [L3078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3078) **return_statement** `return TRUE;`


### GLAgentServer::ChatMsgLoudSpeakerAgt — [L3081–3099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3081-L3099)

`BOOL GLAgentServer::ChatMsgLoudSpeakerAgt ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3083) **cast_expression** `(GLMSG::SNETPC_CHAT_LOUDSPEAKER_AGT *) nmg`
- [L3083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3083) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_CHAT_LOUDSPEAKER_AGT *) nmg`
- [L3085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3085) **call_expression** `GetChar ( dwGaeaID )`
- [L3085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3085) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L3086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3086) **if_statement** `if ( !pChar )`
- [L3086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3086) **return_statement** `return FALSE;`
- [L3086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3086) **unary_expression** `!pChar`
- [L3087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3087) **call_expression** `pChar->IsCHATBLOCK()`
- [L3087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3087) **if_statement** `if ( pChar->IsCHATBLOCK() )`
- [L3087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3087) **return_statement** `return FALSE;`
- [L3090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3090) **assignment_expression** `NetMsgFB.emType = CHAT_TYPE_LOUDSPEAKER`
- [L3091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3091) **assignment_expression** `NetMsgFB.sItemLink = pNetMsg->sItemLink`
- [L3092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3092) **call_expression** `StringCchCopy ( NetMsgFB.szName, CHAR_SZNAME, pChar->m_szName )`
- [L3093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3093) **call_expression** `StringCchCopy ( NetMsgFB.szChatMsg, CHAT_MSG_SIZE, pNetMsg->szMSG )`
- [L3095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3095) **call_expression** `SENDTOALLCLIENT ( &NetMsgFB )`
- [L3095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3095) **if_statement** `if ( pNetMsg->bchannel_all )`
- [L3096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3096) **call_expression** `SENDTOALLCLIENT ( &NetMsgFB, pChar->m_nChannel )`
- [L3098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3098) **return_statement** `return TRUE;`


### GLAgentServer::MsgClubNew2Agt — [L3101–3170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3101-L3170)

`BOOL GLAgentServer::MsgClubNew2Agt ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3103) **cast_expression** `(GLMSG::SNET_CLUB_NEW_2AGT *) nmg`
- [L3103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3103) **init_declarator** `*pNetMsg = (GLMSG::SNET_CLUB_NEW_2AGT *) nmg`
- [L3105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3105) **call_expression** `GetChar ( dwGaeaID )`
- [L3105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3105) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L3106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3106) **if_statement** `if ( !pChar )`
- [L3106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3106) **return_statement** `return FALSE;`
- [L3106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3106) **unary_expression** `!pChar`
- [L3109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3109) **assignment_expression** `NetMsgFB.emFB = EMCLUB_NEW_FB_FAIL`
- [L3110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3110) **call_expression** `StringCchCopy ( NetMsgFB.szClubName, CHAR_SZNAME, pNetMsg->szClubName )`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3112) **binary_expression** `pChar->m_dwGuild!=CLUB_NULL`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3112) **if_statement** `if ( pChar->m_dwGuild!=CLUB_NULL )`
- [L3114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3114) **assignment_expression** `NetMsgFB.emFB = EMCLUB_NEW_FB_FAIL`
- [L3115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3115) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3116) **return_statement** `return FALSE;`
- [L3119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3119) **call_expression** `m_cPartyMan.GetParty ( pChar->m_dwPartyID )`
- [L3119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3119) **init_declarator** `*pPARTY = m_cPartyMan.GetParty ( pChar->m_dwPartyID )`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3120) **binary_expression** `!pPARTY \|\| !pPARTY->ISMASTER(pChar->m_dwGaeaID)`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3120) **call_expression** `pPARTY->ISMASTER(pChar->m_dwGaeaID)`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3120) **if_statement** `if ( !pPARTY \|\| !pPARTY->ISMASTER(pChar->m_dwGaeaID) )`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3120) **unary_expression** `!pPARTY`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3120) **unary_expression** `!pPARTY->ISMASTER(pChar->m_dwGaeaID)`
- [L3122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3122) **assignment_expression** `NetMsgFB.emFB = EMCLUB_NEW_FB_NOTMASTER`
- [L3123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3123) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3124) **return_statement** `return FALSE;`
- [L3127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3127) **binary_expression** `pPARTY->GETNUMBER() < GLCONST_CHAR::dwCLUB_PARTYNUM`
- [L3127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3127) **call_expression** `pPARTY->GETNUMBER()`
- [L3127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3127) **if_statement** `if ( pPARTY->GETNUMBER() < GLCONST_CHAR::dwCLUB_PARTYNUM )`
- [L3129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3129) **assignment_expression** `NetMsgFB.emFB = EMCLUB_NEW_FB_NOTMEMBER`
- [L3130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3130) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3131) **return_statement** `return S_FALSE;`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3134) **call_expression** `pPARTY->m_cMEMBER.begin()`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3134) **init_declarator** `pos = pPARTY->m_cMEMBER.begin()`
- [L3135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3135) **call_expression** `pPARTY->m_cMEMBER.end()`
- [L3135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3135) **init_declarator** `end = pPARTY->m_cMEMBER.end()`
- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3136) **binary_expression** `pos!=end`
- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3136) **for_statement** `for ( ; pos!=end; ++pos )`
- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3136) **update_expression** `++pos`
- [L3138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3138) **call_expression** `GetChar ( (*pos) )`
- [L3138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3138) **init_declarator** `pMEMBER = GetChar ( (*pos) )`
- [L3139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3139) **if_statement** `if ( !pMEMBER )`
- [L3139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3139) **unary_expression** `!pMEMBER`
- [L3141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3141) **assignment_expression** `NetMsgFB.emFB = EMCLUB_NEW_FB_NOTEXIST_MEM`
- [L3142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3142) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3143) **return_statement** `return FALSE;`
- [L3146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3146) **binary_expression** `pMEMBER->m_dwGuild != CLUB_NULL`
- [L3146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3146) **if_statement** `if ( pMEMBER->m_dwGuild != CLUB_NULL )`
- [L3148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3148) **assignment_expression** `NetMsgFB.emFB = EMCLUB_NEW_FB_MEM_ALREADY`
- [L3149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3149) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3150) **return_statement** `return FALSE;`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3156) **call_expression** `m_cClubMan.FindClub ( pNetMsg->szClubName )`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3156) **init_declarator** `dwOLDGLUB = m_cClubMan.FindClub ( pNetMsg->szClubName )`
- [L3157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3157) **binary_expression** `dwOLDGLUB!=CLUB_NULL`
- [L3157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3157) **if_statement** `if ( dwOLDGLUB!=CLUB_NULL )`
- [L3159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3159) **assignment_expression** `NetMsgFB.emFB = EMCLUB_NEW_FB_NAME`
- [L3160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3160) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3161) **return_statement** `return FALSE;`
- [L3166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3166) **init_declarator** `*pDbAction = new CCreateClub ( dwClientID, pNetMsg->szClubName, pChar->m_dwCharID )`
- [L3166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3166) **new_expression** `new CCreateClub ( dwClientID, pNetMsg->szClubName, pChar->m_dwCharID )`
- [L3167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3167) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L3169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3169) **return_statement** `return TRUE;`


### GLAgentServer::MsgClubNewDb2Agt — [L3172–3333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3172-L3333)

`BOOL GLAgentServer::MsgClubNewDb2Agt ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3174) **cast_expression** `(GLMSG::SNET_CLUB_NEW_DB2AGT *) nmg`
- [L3174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3174) **init_declarator** `*pNetMsg = (GLMSG::SNET_CLUB_NEW_DB2AGT *) nmg`
- [L3176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3176) **call_expression** `GetCharID ( pNetMsg->dwMasterID )`
- [L3176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3176) **init_declarator** `pChar = GetCharID ( pNetMsg->dwMasterID )`
- [L3177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3177) **if_statement** `if ( !pChar )`
- [L3177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3177) **unary_expression** `!pChar`
- [L3180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3180) **init_declarator** `*pDbAction = new CDeleteClub(pNetMsg->dwClubID,pNetMsg->dwMasterID)`
- [L3180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3180) **new_expression** `new CDeleteClub(pNetMsg->dwClubID,pNetMsg->dwMasterID)`
- [L3181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3181) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L3182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3182) **return_statement** `return FALSE;`
- [L3187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3187) **binary_expression** `pNetMsg->emFB==EMCLUB_NEW_FB_ALREADY`
- [L3187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3187) **if_statement** `if ( pNetMsg->emFB==EMCLUB_NEW_FB_ALREADY )`
- [L3189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3189) **assignment_expression** `NetMsgFB.emFB = EMCLUB_NEW_FB_ALREADY`
- [L3190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3190) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3191) **return_statement** `return FALSE;`
- [L3194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3194) **binary_expression** `pNetMsg->emFB==EMCLUB_NEW_FB_NAME`
- [L3194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3194) **if_statement** `if ( pNetMsg->emFB==EMCLUB_NEW_FB_NAME )`
- [L3196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3196) **assignment_expression** `NetMsgFB.emFB = EMCLUB_NEW_FB_NAME`
- [L3197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3197) **call_expression** `StringCchCopy ( NetMsgFB.szClubName, CHAR_SZNAME, pNetMsg->szClubName )`
- [L3198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3198) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3199) **return_statement** `return FALSE;`
- [L3202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3202) **binary_expression** `pNetMsg->emFB==EMCLUB_NEW_FB_FAIL`
- [L3202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3202) **if_statement** `if ( pNetMsg->emFB==EMCLUB_NEW_FB_FAIL )`
- [L3204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3204) **assignment_expression** `NetMsgFB.emFB = EMCLUB_NEW_FB_FAIL`
- [L3205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3205) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3206) **return_statement** `return FALSE;`
- [L3209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3209) **assignment_expression** `NetMsgFB.emFB = EMCLUB_NEW_FB_FAIL`
- [L3210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3210) **call_expression** `StringCchCopy ( NetMsgFB.szClubName, CHAR_SZNAME, pNetMsg->szClubName )`
- [L3212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3212) **call_expression** `m_cPartyMan.GetParty ( pChar->m_dwPartyID )`
- [L3212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3212) **init_declarator** `*pPARTY = m_cPartyMan.GetParty ( pChar->m_dwPartyID )`
- [L3213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3213) **binary_expression** `!pPARTY \|\| !pPARTY->ISMASTER(pChar->m_dwGaeaID)`
- [L3213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3213) **call_expression** `pPARTY->ISMASTER(pChar->m_dwGaeaID)`
- [L3213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3213) **if_statement** `if ( !pPARTY \|\| !pPARTY->ISMASTER(pChar->m_dwGaeaID) )`
- [L3213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3213) **unary_expression** `!pPARTY`
- [L3213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3213) **unary_expression** `!pPARTY->ISMASTER(pChar->m_dwGaeaID)`
- [L3215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3215) **assignment_expression** `NetMsgFB.emFB = EMCLUB_NEW_FB_NOTMASTER`
- [L3216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3216) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3218) **init_declarator** `*pDbAction = new CDeleteClub(pNetMsg->dwClubID,pNetMsg->dwMasterID)`
- [L3218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3218) **new_expression** `new CDeleteClub(pNetMsg->dwClubID,pNetMsg->dwMasterID)`
- [L3219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3219) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L3221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3221) **return_statement** `return FALSE;`
- [L3224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3224) **binary_expression** `pPARTY->GETNUMBER() < GLCONST_CHAR::dwCLUB_PARTYNUM`
- [L3224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3224) **call_expression** `pPARTY->GETNUMBER()`
- [L3224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3224) **if_statement** `if ( pPARTY->GETNUMBER() < GLCONST_CHAR::dwCLUB_PARTYNUM )`
- [L3226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3226) **assignment_expression** `NetMsgFB.emFB = EMCLUB_NEW_FB_NOTMEMBER`
- [L3227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3227) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3229) **init_declarator** `*pDbAction = new CDeleteClub(pNetMsg->dwClubID,pNetMsg->dwMasterID)`
- [L3229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3229) **new_expression** `new CDeleteClub(pNetMsg->dwClubID,pNetMsg->dwMasterID)`
- [L3230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3230) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L3232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3232) **return_statement** `return S_FALSE;`
- [L3238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3238) **assignment_expression** `cClubNew.m_dwID = pNetMsg->dwClubID`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3239) **call_expression** `StringCchCopy(cClubNew.m_szName,CHAR_SZNAME,pNetMsg->szClubName)`
- [L3241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3241) **call_expression** `CTime::GetCurrentTime()`
- [L3241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3241) **init_declarator** `cTIME_CUR = CTime::GetCurrentTime()`
- [L3242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3242) **assignment_expression** `cClubNew.m_tOrganize = cTIME_CUR.GetTime()`
- [L3242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3242) **call_expression** `cTIME_CUR.GetTime()`
- [L3244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3244) **assignment_expression** `cClubNew.m_dwMasterID = pChar->m_dwCharID`
- [L3245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3245) **call_expression** `StringCchCopy(cClubNew.m_szMasterName,CHAR_SZNAME,pChar->m_szName)`
- [L3250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3250) **init_declarator** `cTIME_DIS(1970,2,1,1,1,1)`
- [L3251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3251) **assignment_expression** `cClubNew.m_tDissolution = cTIME_DIS.GetTime()`
- [L3251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3251) **call_expression** `cTIME_DIS.GetTime()`
- [L3255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3255) **call_expression** `pPARTY->m_cMEMBER.begin()`
- [L3255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3255) **init_declarator** `pos = pPARTY->m_cMEMBER.begin()`
- [L3256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3256) **call_expression** `pPARTY->m_cMEMBER.end()`
- [L3256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3256) **init_declarator** `end = pPARTY->m_cMEMBER.end()`
- [L3257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3257) **binary_expression** `pos!=end`
- [L3257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3257) **for_statement** `for ( ; pos!=end; ++pos )`
- [L3257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3257) **update_expression** `++pos`
- [L3259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3259) **call_expression** `GetChar ( (*pos) )`
- [L3259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3259) **init_declarator** `pMEMBER = GetChar ( (*pos) )`
- [L3260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3260) **continue_statement** `continue;`
- [L3260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3260) **if_statement** `if ( !pMEMBER )`
- [L3260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3260) **unary_expression** `!pMEMBER`
- [L3261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3261) **binary_expression** `pMEMBER->m_dwGuild != CLUB_NULL`
- [L3261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3261) **continue_statement** `continue;`
- [L3261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3261) **if_statement** `if ( pMEMBER->m_dwGuild != CLUB_NULL )`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3264) **assignment_expression** `pMEMBER->m_dwGuild = cClubNew.m_dwID`
- [L3267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3267) **assignment_expression** `cMEMBER.dwID = pMEMBER->m_dwCharID`
- [L3268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3268) **call_expression** `StringCchCopy ( cMEMBER.m_szName, CHAR_SZNAME, pMEMBER->m_szName )`
- [L3270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3270) **call_expression** `cClubNew.m_mapMembers.insert ( std::make_pair(cMEMBER.dwID,cMEMBER) )`
- [L3270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3270) **call_expression** `std::make_pair(cMEMBER.dwID,cMEMBER)`
- [L3274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3274) **init_declarator** `*pDbAction = new CAddClubMember ( cClubNew.m_dwID, cMEMBER.dwID )`
- [L3274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3274) **new_expression** `new CAddClubMember ( cClubNew.m_dwID, cMEMBER.dwID )`
- [L3275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3275) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L3279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3279) **call_expression** `m_cClubMan.AddClub ( cClubNew )`
- [L3283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3283) **assignment_expression** `NetMsgFLD.emFB = EMCLUB_NEW_FB_OK`
- [L3284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3284) **assignment_expression** `NetMsgFLD.dwCLUBID = cClubNew.m_dwID`
- [L3285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3285) **call_expression** `StringCchCopy ( NetMsgFLD.szClubName, CHAR_SZNAME, cClubNew.m_szName )`
- [L3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3286) **call_expression** `SENDTOFIELD ( dwClientID, &NetMsgFLD )`
- [L3291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3291) **assignment_expression** `NetMsgInfo.dwClubID = cClubNew.m_dwID`
- [L3292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3292) **call_expression** `StringCchCopy ( NetMsgInfo.szClubName, CHAR_SZNAME, cClubNew.m_szName )`
- [L3294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3294) **assignment_expression** `NetMsgInfo.dwMasterID = cClubNew.m_dwMasterID`
- [L3295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3295) **call_expression** `StringCchCopy ( NetMsgInfo.szMasterName, CHAR_SZNAME, cClubNew.m_szMasterName )`
- [L3296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3296) **assignment_expression** `NetMsgInfo.dwCDCertifior = cClubNew.m_dwCDCertifior`
- [L3298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3298) **assignment_expression** `NetMsgInfo.dwRank = cClubNew.m_dwRank`
- [L3299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3299) **assignment_expression** `NetMsgInfo.dwMarkVER = cClubNew.m_dwMarkVER`
- [L3301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3301) **assignment_expression** `NetMsgInfo.tOrganize = cClubNew.m_tOrganize`
- [L3302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3302) **assignment_expression** `NetMsgInfo.tDissolution = cClubNew.m_tDissolution`
- [L3304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3304) **assignment_expression** `NetMsgInfo.dwMemberNum = cClubNew.GetNemberNum()`
- [L3304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3304) **call_expression** `cClubNew.GetNemberNum()`
- [L3306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3306) **init_declarator** `i=0`
- [L3307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3307) **call_expression** `cClubNew.m_mapMembers.begin()`
- [L3307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3307) **init_declarator** `pos = cClubNew.m_mapMembers.begin()`
- [L3308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3308) **call_expression** `cClubNew.m_mapMembers.end()`
- [L3308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3308) **init_declarator** `end = cClubNew.m_mapMembers.end()`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3309) **binary_expression** `pos!=end`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3309) **for_statement** `for ( ; pos!=end; ++pos )`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3309) **update_expression** `++pos`
- [L3311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3311) **init_declarator** `&sCLUBMEMBER = (*pos).second`
- [L3313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3313) **call_expression** `StringCchCopy ( NetMsgInfo.szMemberName[i], CHAR_SZNAME, sCLUBMEMBER.m_szName )`
- [L3314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3314) **assignment_expression** `NetMsgInfo.aMembers[i] = sCLUBMEMBER.dwID`
- [L3315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3315) **update_expression** `++i`
- [L3318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3318) **call_expression** `GLITEMLMT::GetInstance()`
- [L3318–3327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3318-L3327) **call_expression** `GLITEMLMT::GetInstance().ReqAction ( cClubNew.m_dwMasterID, // 당사자. EMLOGACT_CLUB_JOIN_MEMBER, // 행위. ID_CHAR, sCLUBMEMBER.dwID, // 상대방. 0, // exp 0, // bright 0, // life 0 // money )`
- [L3330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3330) **call_expression** `SENDTOALLCHANNEL ( &NetMsgInfo )`
- [L3332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3332) **return_statement** `return TRUE;`


### GLAgentServer::MsgClubDissolution — [L3335–3437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3335-L3437)

`BOOL GLAgentServer::MsgClubDissolution ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3337) **cast_expression** `(GLMSG::SNET_CLUB_DISSOLUTION *) nmg`
- [L3337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3337) **init_declarator** `*pNetMsg = (GLMSG::SNET_CLUB_DISSOLUTION *) nmg`
- [L3339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3339) **call_expression** `GetChar ( dwGaeaID )`
- [L3339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3339) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L3340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3340) **if_statement** `if ( !pChar )`
- [L3340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3340) **return_statement** `return FALSE;`
- [L3340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3340) **unary_expression** `!pChar`
- [L3344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3344) **binary_expression** `pChar->m_dwGuild == CLUB_NULL`
- [L3344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3344) **if_statement** `if ( pChar->m_dwGuild == CLUB_NULL )`
- [L3346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3346) **assignment_expression** `NetMsgFB.emFB = EMCLUB_DIS_FB_FAIL`
- [L3347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3347) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3348) **return_statement** `return FALSE;`
- [L3351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3351) **call_expression** `m_cClubMan.GetClub ( pChar->m_dwGuild )`
- [L3351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3351) **init_declarator** `* pCLUB = m_cClubMan.GetClub ( pChar->m_dwGuild )`
- [L3352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3352) **if_statement** `if ( !pCLUB )`
- [L3352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3352) **unary_expression** `!pCLUB`
- [L3354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3354) **assignment_expression** `NetMsgFB.emFB = EMCLUB_DIS_FB_FAIL`
- [L3355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3355) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3356) **return_statement** `return FALSE;`
- [L3359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3359) **call_expression** `pCLUB->IsMaster( pChar->m_dwCharID )`
- [L3359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3359) **if_statement** `if ( !pCLUB->IsMaster( pChar->m_dwCharID ) )`
- [L3359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3359) **unary_expression** `!pCLUB->IsMaster( pChar->m_dwCharID )`
- [L3361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3361) **assignment_expression** `NetMsgFB.emFB = EMCLUB_DIS_FB_FAIL`
- [L3362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3362) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3363) **return_statement** `return FALSE;`
- [L3367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3367) **call_expression** `pCLUB->IsAlliance()`
- [L3367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3367) **if_statement** `if ( pCLUB->IsAlliance() )`
- [L3369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3369) **assignment_expression** `NetMsgFB.emFB = EMCLUB_DIS_FB_FAIL`
- [L3370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3370) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3371) **return_statement** `return FALSE;`
- [L3374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3374) **binary_expression** `pCLUB->GetAllBattleNum() > 0`
- [L3374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3374) **call_expression** `pCLUB->GetAllBattleNum()`
- [L3374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3374) **if_statement** `if ( pCLUB->GetAllBattleNum() > 0 )`
- [L3376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3376) **assignment_expression** `NetMsgFB.emFB = EMCLUB_DIS_FB_CLUBBATTLE`
- [L3377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3377) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3378) **return_statement** `return FALSE;`
- [L3381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3381) **if_statement** `if ( pNetMsg->bCANCEL )`
- [L3383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3383) **call_expression** `pCLUB->IsRegDissolution()`
- [L3383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3383) **if_statement** `if ( !pCLUB->IsRegDissolution() )`
- [L3383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3383) **unary_expression** `!pCLUB->IsRegDissolution()`
- [L3385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3385) **assignment_expression** `NetMsgFB.emFB = EMCLUB_DIS_FB_FAIL`
- [L3386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3386) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3387) **return_statement** `return FALSE;`
- [L3390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3390) **call_expression** `pCLUB->DoDissolutionCancel ()`
- [L3393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3393) **init_declarator** `*pDbAction = new CSetClubDissolutionTime(pCLUB->m_dwID,pCLUB->m_tDissolution)`
- [L3393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3393) **new_expression** `new CSetClubDissolutionTime(pCLUB->m_dwID,pCLUB->m_tDissolution)`
- [L3394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3394) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L3399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3399) **assignment_expression** `NetMsgFld.dwClubID = pCLUB->m_dwID`
- [L3400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3400) **init_declarator** `tDisTime(1970,2,1,1,1,1)`
- [L3401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3401) **assignment_expression** `NetMsgFld.tDissolution = tDisTime.GetTime()`
- [L3401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3401) **call_expression** `tDisTime.GetTime()`
- [L3402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3402) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L3406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3406) **assignment_expression** `NetMsgFB.emFB = EMCLUB_DIS_FB_CANCEL`
- [L3407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3407) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3412) **call_expression** `CTime::GetCurrentTime()`
- [L3412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3412) **init_declarator** `tDisTime = CTime::GetCurrentTime()`
- [L3413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3413) **init_declarator** `tADD(GLCONST_CHAR::dwCLUB_DISSOLUTION_DAY,0,10,0)`
- [L3414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3414) **assignment_expression** `tDisTime += tADD`
- [L3416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3416) **call_expression** `pCLUB->DoDissolution(tDisTime.GetTime())`
- [L3416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3416) **call_expression** `tDisTime.GetTime()`
- [L3419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3419) **init_declarator** `*pDbAction = new CSetClubDissolutionTime(pCLUB->m_dwID,pCLUB->m_tDissolution)`
- [L3419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3419) **new_expression** `new CSetClubDissolutionTime(pCLUB->m_dwID,pCLUB->m_tDissolution)`
- [L3420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3420) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L3424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3424) **assignment_expression** `NetMsgFB.emFB = EMCLUB_DIS_FB_OK`
- [L3425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3425) **assignment_expression** `NetMsgFB.tDissolution = pCLUB->m_tDissolution`
- [L3426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3426) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3431) **assignment_expression** `NetMsgFld.dwClubID = pCLUB->m_dwID`
- [L3432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3432) **assignment_expression** `NetMsgFld.tDissolution = pCLUB->m_tDissolution`
- [L3433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3433) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L3436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3436) **return_statement** `return TRUE;`


### GLAgentServer::MsgClubCertified — [L3439–3476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3439-L3476)

`BOOL GLAgentServer::MsgClubCertified ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3441) **cast_expression** `(GLMSG::SNET_CLUB_CERTIFIED_AGT *) nmg`
- [L3441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3441) **init_declarator** `*pNetMsg = (GLMSG::SNET_CLUB_CERTIFIED_AGT *) nmg`
- [L3443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3443) **call_expression** `GLGuidanceAgentMan::GetInstance()`
- [L3443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3443) **call_expression** `GLGuidanceAgentMan::GetInstance().ChangeGuidClub ( pNetMsg->dwID, pNetMsg->dwCLUBID )`
- [L3443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3443) **init_declarator** `bOK = GLGuidanceAgentMan::GetInstance().ChangeGuidClub ( pNetMsg->dwID, pNetMsg->dwCLUBID )`
- [L3444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3444) **if_statement** `if ( !bOK )`
- [L3444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3444) **return_statement** `return FALSE;`
- [L3444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3444) **unary_expression** `!bOK`
- [L3449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3449) **assignment_expression** `NetMsgFld.dwID = pNetMsg->dwID`
- [L3450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3450) **assignment_expression** `NetMsgFld.dwCLUBID = pNetMsg->dwCLUBID`
- [L3451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3451) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L3456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3456) **call_expression** `GLGuidanceAgentMan::GetInstance()`
- [L3456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3456) **call_expression** `GLGuidanceAgentMan::GetInstance().Find ( pNetMsg->dwID )`
- [L3456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3456) **init_declarator** `*pGuid = GLGuidanceAgentMan::GetInstance().Find ( pNetMsg->dwID )`
- [L3457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3457) **assignment_expression** `strGuidName = pGuid->m_strName`
- [L3457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3457) **if_statement** `if ( pGuid )`
- [L3459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3459) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwCLUBID )`
- [L3459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3459) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( pNetMsg->dwCLUBID )`
- [L3460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3460) **assignment_expression** `strClubName = pCLUB->m_szName`
- [L3460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3460) **if_statement** `if ( pCLUB )`
- [L3464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3464) **call_expression** `StringCchCopy ( NetMsgCertified.szMapName, CHAR_SZNAME, strGuidName.c_str() )`
- [L3464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3464) **call_expression** `strGuidName.c_str()`
- [L3465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3465) **call_expression** `StringCchCopy ( NetMsgCertified.szGuildName, CHAR_SZNAME, strClubName.c_str() )`
- [L3465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3465) **call_expression** `strClubName.c_str()`
- [L3466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3466) **call_expression** `SENDTOALLCLIENT ( &NetMsgCertified )`
- [L3475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3475) **return_statement** `return TRUE;`


### GLAgentServer::MsgClubIncomeMoney — [L3478–3503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3478-L3503)

`BOOL GLAgentServer::MsgClubIncomeMoney ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3480) **cast_expression** `(GLMSG::SNET_CLUB_INCOME_MONEY_AGT *) nmg`
- [L3480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3480) **init_declarator** `*pNetMsg = (GLMSG::SNET_CLUB_INCOME_MONEY_AGT *) nmg`
- [L3482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3482) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwID )`
- [L3482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3482) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( pNetMsg->dwID )`
- [L3483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3483) **if_statement** `if ( !pCLUB )`
- [L3483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3483) **return_statement** `return FALSE;`
- [L3483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3483) **unary_expression** `!pCLUB`
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3485) **binary_expression** `pNetMsg->lnMoney < 0`
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3485) **if_statement** `if ( pNetMsg->lnMoney < 0 )`
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3485) **return_statement** `return FALSE;`
- [L3488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3488) **assignment_expression** `pCLUB->m_lnIncomeMoney += LONGLONG ( pNetMsg->lnMoney * GLCONST_CHAR::fEARNING_RATE + 0.1f )`
- [L3488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3488) **binary_expression** `pNetMsg->lnMoney * GLCONST_CHAR::fEARNING_RATE`
- [L3488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3488) **binary_expression** `pNetMsg->lnMoney * GLCONST_CHAR::fEARNING_RATE + 0.1f`
- [L3488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3488) **call_expression** `LONGLONG ( pNetMsg->lnMoney * GLCONST_CHAR::fEARNING_RATE + 0.1f )`
- [L3490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3490) **call_expression** `GLITEMLMT::GetInstance()`
- [L3490–3493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3490-L3493) **call_expression** `GLITEMLMT::GetInstance().ReqMoneyExc( ID_CLUB, pNetMsg->dwID, ID_CLUB, pNetMsg->dwID, pNetMsg->lnMoney, EMITEM_ROUTE_CLUBINCOME )`
- [L3499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3499) **init_declarator** `*pDbAction = new CSetClubIncomeMoney ( pCLUB->m_dwID, pCLUB->m_lnIncomeMoney )`
- [L3499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3499) **new_expression** `new CSetClubIncomeMoney ( pCLUB->m_dwID, pCLUB->m_lnIncomeMoney )`
- [L3500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3500) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L3502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3502) **return_statement** `return TRUE;`


### GLAgentServer::MsgClubIncomeMoneyUp — [L3505–3531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3505-L3531)

`BOOL GLAgentServer::MsgClubIncomeMoneyUp ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3507) **cast_expression** `(GLMSG::SNET_CLUB_INCOME_UP *) nmg`
- [L3507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3507) **init_declarator** `*pNetMsg = (GLMSG::SNET_CLUB_INCOME_UP *) nmg`
- [L3509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3509) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L3509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3509) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L3510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3510) **if_statement** `if ( !pCLUB )`
- [L3510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3510) **return_statement** `return FALSE;`
- [L3510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3510) **unary_expression** `!pCLUB`
- [L3513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3513) **binary_expression** `pCLUB->m_lnIncomeMoney > 0`
- [L3513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3513) **if_statement** `if ( pCLUB->m_lnIncomeMoney > 0 )`
- [L3516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3516) **assignment_expression** `NetMsgDn.dwClubID = pCLUB->m_dwID`
- [L3517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3517) **assignment_expression** `NetMsgDn.lnInComeMoney = pCLUB->m_lnIncomeMoney`
- [L3518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3518) **call_expression** `SENDTOALLCHANNEL ( &NetMsgDn )`
- [L3520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3520) **assignment_expression** `pCLUB->m_lnIncomeMoney = 0`
- [L3526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3526) **init_declarator** `*pDbAction = new CSetClubIncomeMoney ( pCLUB->m_dwID, pCLUB->m_lnIncomeMoney )`
- [L3526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3526) **new_expression** `new CSetClubIncomeMoney ( pCLUB->m_dwID, pCLUB->m_lnIncomeMoney )`
- [L3527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3527) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L3530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3530) **return_statement** `return TRUE;`


### GLAgentServer::MsgClubMemberDb2Del — [L3560–3635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3560-L3635)

`BOOL GLAgentServer::MsgClubMemberDb2Del ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3562) **cast_expression** `(GLMSG::SNET_CLUB_MEMBER_DB2DEL *) nmg`
- [L3562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3562) **init_declarator** `*pNetMsg = (GLMSG::SNET_CLUB_MEMBER_DB2DEL *) nmg`
- [L3564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3564) **binary_expression** `pNetMsg->dwClub==CLUB_NULL`
- [L3564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3564) **if_statement** `if ( pNetMsg->dwClub==CLUB_NULL )`
- [L3566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3566) **return_statement** `return S_FALSE;`
- [L3569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3569) **call_expression** `GLAgentServer::GetInstance()`
- [L3569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3569) **call_expression** `GLAgentServer::GetInstance().GetClubMan()`
- [L3569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3569) **init_declarator** `&sClubMan = GLAgentServer::GetInstance().GetClubMan()`
- [L3570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3570) **call_expression** `sClubMan.GetClub ( pNetMsg->dwClub )`
- [L3570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3570) **init_declarator** `*pCLUB = sClubMan.GetClub ( pNetMsg->dwClub )`
- [L3571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3571) **if_statement** `if ( !pCLUB )`
- [L3571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3571) **unary_expression** `!pCLUB`
- [L3573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3573) **return_statement** `return S_FALSE;`
- [L3576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3576) **binary_expression** `pCLUB->m_dwMasterID==pNetMsg->dwMember`
- [L3576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3576) **if_statement** `if ( pCLUB->m_dwMasterID==pNetMsg->dwMember )`
- [L3578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3578) **return_statement** `return S_FALSE;`
- [L3581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3581) **call_expression** `pCLUB->IsMember ( pNetMsg->dwMember )`
- [L3581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3581) **init_declarator** `bFOUND = pCLUB->IsMember ( pNetMsg->dwMember )`
- [L3582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3582) **if_statement** `if ( !bFOUND )`
- [L3582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3582) **unary_expression** `!bFOUND`
- [L3584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3584) **return_statement** `return S_FALSE;`
- [L3588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3588) **call_expression** `GLITEMLMT::GetInstance()`
- [L3588–3597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3588-L3597) **call_expression** `GLITEMLMT::GetInstance().ReqAction ( pCLUB->m_dwMasterID, // 당사자. EMLOGACT_CLUB_SECEDE_MEMBER,// 행위. ID_CHAR, pNetMsg->dwMember, // 상대방. 0, // exp 0, // bright 0, // life 0 // money )`
- [L3600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3600) **init_declarator** `*pDbAction = new CDeleteClubMember(pNetMsg->dwMember)`
- [L3600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3600) **new_expression** `new CDeleteClubMember(pNetMsg->dwMember)`
- [L3601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3601) **call_expression** `GLAgentServer::GetInstance()`
- [L3601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3601) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L3601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3601) **call_expression** `GLAgentServer::GetInstance().GetDBMan()->AddJob ( pDbAction )`
- [L3604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3604) **init_declarator** `dwCD_OLD = pCLUB->m_dwCDCertifior`
- [L3607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3607) **call_expression** `pCLUB->SetMemberCDMFlag( pNetMsg->dwMember, FALSE )`
- [L3610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3610) **call_expression** `pCLUB->DelMember ( pNetMsg->dwMember )`
- [L3613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3613) **binary_expression** `dwCD_OLD!=pCLUB->m_dwCDCertifior`
- [L3613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3613) **if_statement** `if ( dwCD_OLD!=pCLUB->m_dwCDCertifior )`
- [L3616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3616) **init_declarator** `*pDbAction = new CSetClubDeputy ( pCLUB->m_dwID, pCLUB->m_dwCDCertifior )`
- [L3616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3616) **new_expression** `new CSetClubDeputy ( pCLUB->m_dwID, pCLUB->m_dwCDCertifior )`
- [L3617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3617) **call_expression** `GLAgentServer::GetInstance()`
- [L3617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3617) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L3617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3617) **init_declarator** `* pDbMan = GLAgentServer::GetInstance().GetDBMan()`
- [L3618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3618) **call_expression** `pDbMan->AddJob ( pDbAction )`
- [L3618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3618) **if_statement** `if ( pDbMan )`
- [L3622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3622) **assignment_expression** `NetMsgBrd.dwCharID = pCLUB->m_dwMasterID`
- [L3623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3623) **assignment_expression** `NetMsgBrd.dwFlags = NULL`
- [L3624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3624) **assignment_expression** `NetMsgBrd.dwCDCertifior = pCLUB->m_dwCDCertifior`
- [L3625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3625) **call_expression** `GLAgentServer::GetInstance()`
- [L3625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3625) **call_expression** `GLAgentServer::GetInstance().SENDTOCLUBCLIENT ( pCLUB->m_dwID, &NetMsgBrd )`
- [L3630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3630) **assignment_expression** `NetMsgFld.dwClub = pNetMsg->dwClub`
- [L3631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3631) **assignment_expression** `NetMsgFld.dwMember = pNetMsg->dwMember`
- [L3632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3632) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L3634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3634) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmViewWorkEvent — [L3639–3690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3639-L3690)

`BOOL GLAgentServer::MsgGmViewWorkEvent ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3641) **call_expression** `GetChar ( dwGaeaID )`
- [L3641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3641) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3642) **if_statement** `if ( !pMyChar )`
- [L3642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3642) **return_statement** `return FALSE;`
- [L3642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3642) **unary_expression** `!pMyChar`
- [L3643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3643) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L3643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3643) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L3643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3643) **return_statement** `return FALSE;`
- [L3647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3647) **if_statement** `if( m_WorkEvent.bWorkEvent[0] ) // 경험치`
- [L3649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3649) **call_expression** `sprintf( NetMsgFB.szWorkEventInfo, "<string>", m_WorkEvent.exp_Event.fRATE )`
- [L3650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3650) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3653) **if_statement** `if( m_WorkEvent.bWorkEvent[1] ) // 아이템`
- [L3655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3655) **call_expression** `sprintf( NetMsgFB.szWorkEventInfo, "<string>", m_WorkEvent.item_Event.fRATE )`
- [L3656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3656) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3659) **if_statement** `if( m_WorkEvent.bWorkEvent[2] ) // 돈 드랍율`
- [L3661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3661) **call_expression** `sprintf( NetMsgFB.szWorkEventInfo, "<string>", m_WorkEvent.money_Event.fRATE )`
- [L3662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3662) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3665) **if_statement** `if( m_WorkEvent.bWorkEvent[3] ) // EX 이벤트`
- [L3667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3667) **init_declarator** `szTempChar[32] = {0,}`
- [L3668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3668) **binary_expression** `m_WorkEvent.ex_Event.emType & EMGM_EVENT_SPEED`
- [L3668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3668) **if_statement** `if( m_WorkEvent.ex_Event.emType & EMGM_EVENT_SPEED )`
- [L3669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3669) **call_expression** `strcat( szTempChar, "<string>")`
- [L3670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3670) **binary_expression** `m_WorkEvent.ex_Event.emType & EMGM_EVENT_ASPEED`
- [L3670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3670) **if_statement** `if( m_WorkEvent.ex_Event.emType & EMGM_EVENT_ASPEED )`
- [L3671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3671) **call_expression** `strcat( szTempChar, "<string>")`
- [L3672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3672) **binary_expression** `m_WorkEvent.ex_Event.emType & EMGM_EVENT_ATTACK`
- [L3672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3672) **if_statement** `if( m_WorkEvent.ex_Event.emType & EMGM_EVENT_ATTACK )`
- [L3673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3673) **call_expression** `strcat( szTempChar, "<string>")`
- [L3675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3675) **assignment_expression** `szTempChar[strlen(szTempChar)-1] = "<string>"`
- [L3675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3675) **binary_expression** `strlen(szTempChar)-1`
- [L3675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3675) **call_expression** `strlen(szTempChar)`
- [L3676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3676) **call_expression** `sprintf( NetMsgFB.szWorkEventInfo, "<string>", szTempChar, m_WorkEvent.ex_Event.wValue )`
- [L3677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3677) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3680) **if_statement** `if( m_WorkEvent.bWorkEvent[4] ) // 리미트 이벤트`
- [L3682–3684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3682-L3684) **call_expression** `sprintf( NetMsgFB.szWorkEventInfo, "<string>", m_WorkEvent.limit_Event.start_Lv, m_WorkEvent.limit_Event.end_Lv, m_WorkEvent.limit_Event.play_Time, m_WorkEvent.limit_Event.buster_Time, m_WorkEvent.limit_Event.expGain_Rate, m_WorkEvent.limit_Event.itemGain_Rate, m_WorkEvent.limit_Event.dwEventMinute )`
- [L3685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3685) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3689) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmEventEx — [L3692–3708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3692-L3708)

`BOOL GLAgentServer::MsgGmEventEx ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3694) **call_expression** `GetChar ( dwGaeaID )`
- [L3694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3694) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3695) **if_statement** `if ( !pMyChar )`
- [L3695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3695) **return_statement** `return FALSE;`
- [L3695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3695) **unary_expression** `!pMyChar`
- [L3696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3696) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L3696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3696) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L3696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3696) **return_statement** `return FALSE;`
- [L3698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3698) **cast_expression** `(GLMSG::SNET_GM_EVENT_EX *)nmg`
- [L3698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3698) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_EVENT_EX *)nmg`
- [L3699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3699) **assignment_expression** `pNetMsg->wValue = 1`
- [L3699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3699) **binary_expression** `pNetMsg->wValue < 1`
- [L3699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3699) **if_statement** `if( pNetMsg->wValue < 1 )`
- [L3700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3700) **assignment_expression** `pNetMsg->wValue = 65535`
- [L3700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3700) **binary_expression** `pNetMsg->wValue > 65535`
- [L3700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3700) **if_statement** `if( pNetMsg->wValue > 65535 )`
- [L3702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3702) **call_expression** `SENDTOALLCHANNEL ( pNetMsg )`
- [L3704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3704) **assignment_expression** `m_WorkEvent.bWorkEvent[3] = TRUE`
- [L3705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3705) **assignment_expression** `m_WorkEvent.ex_Event = *pNetMsg`
- [L3707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3707) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmEventExEnd — [L3710–3721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3710-L3721)

`BOOL GLAgentServer::MsgGmEventExEnd ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3712) **call_expression** `GetChar ( dwGaeaID )`
- [L3712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3712) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3713) **if_statement** `if ( !pMyChar )`
- [L3713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3713) **return_statement** `return FALSE;`
- [L3713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3713) **unary_expression** `!pMyChar`
- [L3714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3714) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L3714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3714) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L3714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3714) **return_statement** `return FALSE;`
- [L3716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3716) **call_expression** `SENDTOALLCHANNEL ( nmg )`
- [L3718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3718) **assignment_expression** `m_WorkEvent.bWorkEvent[3] = FALSE`
- [L3720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3720) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmLimitEventBegin — [L3724–3761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3724-L3761)

`BOOL GLAgentServer::MsgGmLimitEventBegin ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3726) **call_expression** `GetChar ( dwGaeaID )`
- [L3726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3726) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3727) **if_statement** `if ( !pMyChar )`
- [L3727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3727) **return_statement** `return FALSE;`
- [L3727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3727) **unary_expression** `!pMyChar`
- [L3728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3728) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L3728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3728) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L3728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3728) **return_statement** `return FALSE;`
- [L3731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3731) **cast_expression** `(GLMSG::SNET_GM_LIMIT_EVENT_BEGIN *)nmg`
- [L3731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3731) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_LIMIT_EVENT_BEGIN *)nmg`
- [L3733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3733) **assignment_expression** `m_sEventState.bEventStart = TRUE`
- [L3734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3734) **assignment_expression** `m_sEventState.EventBusterTime = pNetMsg->buster_Time * 60`
- [L3734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3734) **binary_expression** `pNetMsg->buster_Time * 60`
- [L3735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3735) **assignment_expression** `m_sEventState.EventPlayTime = pNetMsg->play_Time * 60`
- [L3735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3735) **binary_expression** `pNetMsg->play_Time * 60`
- [L3737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3737) **assignment_expression** `m_sEventState.fExpGainRate = pNetMsg->expGain_Rate`
- [L3738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3738) **assignment_expression** `m_sEventState.fItemGainRate = pNetMsg->itemGain_Rate`
- [L3739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3739) **assignment_expression** `m_sEventState.MinEventLevel = pNetMsg->start_Lv`
- [L3740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3740) **assignment_expression** `m_sEventState.MaxEventLevel = pNetMsg->end_Lv`
- [L3741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3741) **assignment_expression** `m_sEventState.dwEventEndMinute = pNetMsg->dwEventMinute`
- [L3743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3743) **assignment_expression** `m_sEventState.EventStartTime = CTime::GetCurrentTime()`
- [L3743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3743) **call_expression** `CTime::GetCurrentTime()`
- [L3745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3745) **call_expression** `CTime::GetCurrentTime()`
- [L3745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3745) **init_declarator** `crtTime = CTime::GetCurrentTime()`
- [L3746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3746) **binary_expression** `i<m_dwMaxClient`
- [L3746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3746) **for_statement** `for ( DWORD i=0; i<m_dwMaxClient; ++i )`
- [L3746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3746) **init_declarator** `i=0`
- [L3746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3746) **update_expression** `++i`
- [L3748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3748) **init_declarator** `pChar = m_PCArray[i]`
- [L3749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3749) **if_statement** `if ( pChar )`
- [L3751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3751) **assignment_expression** `pChar->m_sEventTime.loginTime = crtTime.GetTime()`
- [L3751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3751) **call_expression** `crtTime.GetTime()`
- [L3755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3755) **call_expression** `SENDTOALLCHANNEL ( pNetMsg )`
- [L3757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3757) **assignment_expression** `m_WorkEvent.bWorkEvent[4] = TRUE`
- [L3758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3758) **assignment_expression** `m_WorkEvent.limit_Event = *pNetMsg`
- [L3760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3760) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmLimitEventEnd — [L3764–3779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3764-L3779)

`BOOL GLAgentServer::MsgGmLimitEventEnd ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3766) **call_expression** `GetChar ( dwGaeaID )`
- [L3766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3766) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3767) **if_statement** `if ( !pMyChar )`
- [L3767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3767) **return_statement** `return FALSE;`
- [L3767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3767) **unary_expression** `!pMyChar`
- [L3768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3768) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L3768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3768) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L3768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3768) **return_statement** `return FALSE;`
- [L3770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3770) **assignment_expression** `m_sEventState.bEventStart = false`
- [L3772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3772) **cast_expression** `(GLMSG::SNET_GM_LIMIT_EVENT_END *)nmg`
- [L3772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3772) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_LIMIT_EVENT_END *)nmg`
- [L3774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3774) **call_expression** `SENDTOALLCHANNEL ( nmg )`
- [L3776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3776) **assignment_expression** `m_WorkEvent.bWorkEvent[4] = FALSE`
- [L3778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3778) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmLimitEventRestart — [L3782–3793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3782-L3793)

`BOOL GLAgentServer::MsgGmLimitEventRestart ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3784) **call_expression** `GetChar ( dwGaeaID )`
- [L3784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3784) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3785) **if_statement** `if ( !pMyChar )`
- [L3785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3785) **return_statement** `return FALSE;`
- [L3785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3785) **unary_expression** `!pMyChar`
- [L3787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3787) **cast_expression** `(GLMSG::SNET_GM_LIMIT_EVENT_RESTART *)nmg`
- [L3787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3787) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_LIMIT_EVENT_RESTART *)nmg`
- [L3789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3789) **assignment_expression** `pMyChar->m_sEventTime.loginTime = pNetMsg->restartTime`
- [L3792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3792) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmLimitEventTimeReq — [L3795–3839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3795-L3839)

`BOOL GLAgentServer::MsgGmLimitEventTimeReq( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3797) **call_expression** `GetChar ( dwGaeaID )`
- [L3797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3797) **init_declarator** `pCHAR = GetChar ( dwGaeaID )`
- [L3798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3798) **if_statement** `if ( !pCHAR )`
- [L3798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3798) **return_statement** `return FALSE;`
- [L3798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3798) **unary_expression** `!pCHAR`
- [L3802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3802) **binary_expression** `m_sEventState.bEventStart == FALSE`
- [L3802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3802) **if_statement** `if( m_sEventState.bEventStart == FALSE )`
- [L3804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3804) **assignment_expression** `NetSendMsg.bEventStart = FALSE`
- [L3806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3806) **assignment_expression** `NetSendMsg.bEventStart = TRUE`
- [L3808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3808) **assignment_expression** `NetSendMsg.buster_Time = m_sEventState.EventBusterTime`
- [L3809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3809) **assignment_expression** `NetSendMsg.play_Time = m_sEventState.EventPlayTime`
- [L3810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3810) **assignment_expression** `NetSendMsg.start_Lv = m_sEventState.MinEventLevel`
- [L3811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3811) **assignment_expression** `NetSendMsg.end_Lv = m_sEventState.MaxEventLevel`
- [L3812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3812) **binary_expression** `pCHAR->m_bReciveEventTime == FALSE`
- [L3812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3812) **if_statement** `if( pCHAR->m_bReciveEventTime == FALSE )`
- [L3814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3814) **call_expression** `CTime::GetCurrentTime()`
- [L3814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3814) **init_declarator** `crtTime = CTime::GetCurrentTime()`
- [L3816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3816) **assignment_expression** `pCHAR->m_sEventTime.loginTime = crtTime.GetTime()`
- [L3816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3816) **call_expression** `crtTime.GetTime()`
- [L3817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3817) **assignment_expression** `NetSendMsg.loginTime = pCHAR->m_sEventTime.loginTime`
- [L3820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3820) **assignment_expression** `NetResetMsg.dwGaeaID = pCHAR->m_dwGaeaID`
- [L3821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3821) **assignment_expression** `NetResetMsg.loginTime = crtTime.GetTime()`
- [L3821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3821) **call_expression** `crtTime.GetTime()`
- [L3822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3822) **call_expression** `SENDTOFIELD ( pCHAR->m_dwClientID, &NetResetMsg )`
- [L3825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3825) **assignment_expression** `pCHAR->m_bReciveEventTime = TRUE`
- [L3828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3828) **assignment_expression** `NetSendMsg.loginTime = pCHAR->m_sEventTime.loginTime`
- [L3836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3836) **call_expression** `SENDTOCLIENT ( pCHAR->m_dwClientID, &NetSendMsg )`
- [L3838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3838) **return_statement** `return TRUE;`


### GLAgentServer::MsgCyberCafeClassUpdate — [L3842–3855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3842-L3855)

`BOOL GLAgentServer::MsgCyberCafeClassUpdate( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3844) **call_expression** `GetChar ( dwGaeaID )`
- [L3844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3844) **init_declarator** `pCHAR = GetChar ( dwGaeaID )`
- [L3845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3845) **if_statement** `if ( !pCHAR )`
- [L3845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3845) **return_statement** `return FALSE;`
- [L3845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3845) **unary_expression** `!pCHAR`
- [L3847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3847) **cast_expression** `(GLMSG::SNET_CYBERCAFECLASS_UPDATE *)nmg`
- [L3847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3847) **init_declarator** `*pNetMsg = (GLMSG::SNET_CYBERCAFECLASS_UPDATE *)nmg`
- [L3848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3848) **assignment_expression** `pCHAR->m_dwThaiCCafeClass = pNetMsg->dwCyberCafeClass`
- [L3849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3849) **assignment_expression** `pCHAR->m_nMyCCafeClass = pNetMsg->dwCyberCafeClass`
- [L3851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3851) **call_expression** `SENDTOFIELD ( pCHAR->m_dwClientID, pNetMsg )`
- [L3852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3852) **call_expression** `SENDTOCLIENT ( pCHAR->m_dwClientID, pNetMsg )`
- [L3854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3854) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmEventExp — [L3857–3877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3857-L3877)

`BOOL GLAgentServer::MsgGmEventExp( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3859) **call_expression** `GetChar ( dwGaeaID )`
- [L3859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3859) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3860) **if_statement** `if ( !pMyChar )`
- [L3860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3860) **return_statement** `return FALSE;`
- [L3860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3860) **unary_expression** `!pMyChar`
- [L3861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3861) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L3861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3861) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L3861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3861) **return_statement** `return FALSE;`
- [L3862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3862) **cast_expression** `(GLMSG::SNET_GM_EVENT_EXP *)nmg`
- [L3862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3862) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_EVENT_EXP *)nmg`
- [L3863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3863) **assignment_expression** `pNetMsg->fRATE = 1.0f`
- [L3863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3863) **binary_expression** `pNetMsg->fRATE < 1.0f`
- [L3863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3863) **if_statement** `if( pNetMsg->fRATE < 1.0f )`
- [L3864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3864) **assignment_expression** `pNetMsg->fRATE = 10.0f`
- [L3864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3864) **binary_expression** `pNetMsg->fRATE > 10.0f`
- [L3864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3864) **if_statement** `if( pNetMsg->fRATE > 10.0f )`
- [L3866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3866) **binary_expression** `pNetMsg->dwCHARID != pMyChar->m_dwCharID`
- [L3866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3866) **if_statement** `if ( pNetMsg->dwCHARID != pMyChar->m_dwCharID )`
- [L3866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3866) **return_statement** `return FALSE;`
- [L3869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3869) **assignment_expression** `NetMsgField.fRATE = pNetMsg->fRATE`
- [L3870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3870) **assignment_expression** `NetMsgField.dwCHARID = pMyChar->m_dwCharID`
- [L3871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3871) **call_expression** `SENDTOALLCHANNEL ( &NetMsgField )`
- [L3873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3873) **assignment_expression** `m_WorkEvent.bWorkEvent[0] = TRUE`
- [L3874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3874) **assignment_expression** `m_WorkEvent.exp_Event = *pNetMsg`
- [L3876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3876) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmEventExpEnd — [L3879–3895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3879-L3895)

`BOOL GLAgentServer::MsgGmEventExpEnd( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3881) **call_expression** `GetChar ( dwGaeaID )`
- [L3881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3881) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3882) **if_statement** `if ( !pMyChar )`
- [L3882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3882) **return_statement** `return FALSE;`
- [L3882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3882) **unary_expression** `!pMyChar`
- [L3883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3883) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L3883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3883) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L3883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3883) **return_statement** `return FALSE;`
- [L3885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3885) **cast_expression** `(GLMSG::SNET_GM_EVENT_EXP_END *)nmg`
- [L3885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3885) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_EVENT_EXP_END *)nmg`
- [L3886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3886) **binary_expression** `pNetMsg->dwCHARID != pMyChar->m_dwCharID`
- [L3886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3886) **if_statement** `if ( pNetMsg->dwCHARID != pMyChar->m_dwCharID )`
- [L3886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3886) **return_statement** `return FALSE;`
- [L3889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3889) **assignment_expression** `NetMsgField.dwCHARID = pMyChar->m_dwCharID`
- [L3890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3890) **call_expression** `SENDTOALLCHANNEL ( &NetMsgField )`
- [L3892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3892) **assignment_expression** `m_WorkEvent.bWorkEvent[0] = FALSE`
- [L3894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3894) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmEventItemGen — [L3897–3918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3897-L3918)

`BOOL GLAgentServer::MsgGmEventItemGen ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3899) **call_expression** `GetChar ( dwGaeaID )`
- [L3899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3899) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3900) **if_statement** `if ( !pMyChar )`
- [L3900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3900) **return_statement** `return FALSE;`
- [L3900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3900) **unary_expression** `!pMyChar`
- [L3901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3901) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L3901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3901) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L3901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3901) **return_statement** `return FALSE;`
- [L3903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3903) **cast_expression** `(GLMSG::SNET_GM_EVENT_ITEM_GEN *)nmg`
- [L3903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3903) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_EVENT_ITEM_GEN *)nmg`
- [L3904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3904) **assignment_expression** `pNetMsg->fRATE = 1.0f`
- [L3904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3904) **binary_expression** `pNetMsg->fRATE < 1.0f`
- [L3904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3904) **if_statement** `if( pNetMsg->fRATE < 1.0f )`
- [L3905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3905) **assignment_expression** `pNetMsg->fRATE = 10.0f`
- [L3905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3905) **binary_expression** `pNetMsg->fRATE > 10.0f`
- [L3905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3905) **if_statement** `if( pNetMsg->fRATE > 10.0f )`
- [L3907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3907) **binary_expression** `pNetMsg->dwCHARID != pMyChar->m_dwCharID`
- [L3907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3907) **if_statement** `if ( pNetMsg->dwCHARID != pMyChar->m_dwCharID )`
- [L3907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3907) **return_statement** `return FALSE;`
- [L3910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3910) **assignment_expression** `NetMsgField.fRATE = pNetMsg->fRATE`
- [L3911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3911) **assignment_expression** `NetMsgField.dwCHARID = pMyChar->m_dwCharID`
- [L3912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3912) **call_expression** `SENDTOALLCHANNEL ( &NetMsgField )`
- [L3914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3914) **assignment_expression** `m_WorkEvent.bWorkEvent[1] = TRUE`
- [L3915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3915) **assignment_expression** `m_WorkEvent.item_Event = *pNetMsg`
- [L3917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3917) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmEventItemGenEnd — [L3920–3936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3920-L3936)

`BOOL GLAgentServer::MsgGmEventItemGenEnd ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3922) **call_expression** `GetChar ( dwGaeaID )`
- [L3922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3922) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3923) **if_statement** `if ( !pMyChar )`
- [L3923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3923) **return_statement** `return FALSE;`
- [L3923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3923) **unary_expression** `!pMyChar`
- [L3924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3924) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L3924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3924) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L3924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3924) **return_statement** `return FALSE;`
- [L3926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3926) **cast_expression** `(GLMSG::SNET_GM_EVENT_ITEM_GEN_END *)nmg`
- [L3926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3926) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_EVENT_ITEM_GEN_END *)nmg`
- [L3927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3927) **binary_expression** `pNetMsg->dwCHARID != pMyChar->m_dwCharID`
- [L3927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3927) **if_statement** `if ( pNetMsg->dwCHARID != pMyChar->m_dwCharID )`
- [L3927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3927) **return_statement** `return FALSE;`
- [L3930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3930) **assignment_expression** `NetMsgField.dwCHARID = pMyChar->m_dwCharID`
- [L3931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3931) **call_expression** `SENDTOALLCHANNEL ( &NetMsgField )`
- [L3933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3933) **assignment_expression** `m_WorkEvent.bWorkEvent[1] = FALSE`
- [L3935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3935) **return_statement** `return TRUE;`


### GLAgentServer::MsgGmEventMoneyGen — [L3938–3959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3938-L3959)

`BOOL GLAgentServer::MsgGmEventMoneyGen ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3940) **call_expression** `GetChar ( dwGaeaID )`
- [L3940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3940) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3941) **if_statement** `if ( !pMyChar )`
- [L3941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3941) **return_statement** `return FALSE;`
- [L3941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3941) **unary_expression** `!pMyChar`
- [L3942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3942) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
- [L3942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3942) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM1 )`
- [L3942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3942) **return_statement** `return FALSE;`
- [L3944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3944) **cast_expression** `(GLMSG::SNET_GM_EVENT_MONEY_GEN *)nmg`
- [L3944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3944) **init_declarator** `*pNetMsg = (GLMSG::SNET_GM_EVENT_MONEY_GEN *)nmg`
- [L3945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3945) **assignment_expression** `pNetMsg->fRATE = 1.0f`
- [L3945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3945) **binary_expression** `pNetMsg->fRATE < 1.0f`
- [L3945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3945) **if_statement** `if( pNetMsg->fRATE < 1.0f )`
- [L3946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3946) **assignment_expression** `pNetMsg->fRATE = 10.0f`
- [L3946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3946) **binary_expression** `pNetMsg->fRATE > 10.0f`
- [L3946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3946) **if_statement** `if( pNetMsg->fRATE > 10.0f )`
- [L3948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3948) **binary_expression** `pNetMsg->dwCHARID != pMyChar->m_dwCharID`
- [L3948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3948) **if_statement** `if ( pNetMsg->dwCHARID != pMyChar->m_dwCharID )`
- [L3948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L3948) **return_statement** `return FALSE;`
