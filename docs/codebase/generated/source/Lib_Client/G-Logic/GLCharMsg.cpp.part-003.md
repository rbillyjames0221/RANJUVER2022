# RanSource/Lib_Client/G-Logic/GLCharMsg.cpp — part 3

[Back to file index](GLCharMsg.cpp.md)

- [L1964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1964) **assignment_expression** `m_sExperience.lnMax = GLOGICEX::GLNEEDEXP(GLCONST_CHAR::wMAX_LEVEL)`
- [L1964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1964) **call_expression** `GLOGICEX::GLNEEDEXP(GLCONST_CHAR::wMAX_LEVEL)`
- [L1967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1967) **return_statement** `return E_FAIL;`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1970) **assignment_expression** `m_bVietnamLevelUp = FALSE`
- [L1972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1972) **return_statement** `return S_OK;`


### GLChar::MsgReqStatsUp — [L1975–1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1975-L1990)

`inline HRESULT GLChar::MsgReqStatsUp ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1977) **cast_expression** `(GLMSG::SNETPC_REQ_STATSUP *) nmg`
- [L1977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1977) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_STATSUP *) nmg`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1978) **binary_expression** `m_wStatsPoint == 0`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1978) **if_statement** `if ( m_wStatsPoint == 0 )`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1978) **return_statement** `return S_FALSE;`
- [L1980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1980) **call_expression** `STATSUP(pNetMsg->emStats)`
- [L1983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1983) **assignment_expression** `NetMsg.emStats = pNetMsg->emStats`
- [L1984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1984) **assignment_expression** `NetMsg.wStatsPoint = m_wStatsPoint`
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1985) **call_expression** `GLGaeaServer::GetInstance()`
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1985) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsg)`
- [L1987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1987) **call_expression** `MsgSendUpdateState()`
- [L1989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1989) **return_statement** `return S_OK;`


### GLChar::MsgReqActionQSet — [L1992–2051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1992-L2051)

`inline HRESULT GLChar::MsgReqActionQSet ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1994) **cast_expression** `(GLMSG::SNETPC_REQ_ACTIONQUICK_SET *) nmg`
- [L1994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1994) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_ACTIONQUICK_SET *) nmg`
- [L1996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1996) **init_declarator** `wSLOT = pNetMsg->wSLOT`
- [L1997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1997) **binary_expression** `EMACTIONQUICK_SIZE <= wSLOT`
- [L1997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1997) **if_statement** `if ( EMACTIONQUICK_SIZE <= wSLOT )`
- [L1997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1997) **return_statement** `return E_FAIL;`
- [L1998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1998) **call_expression** `VALID_HOLD_ITEM()`
- [L1998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1998) **if_statement** `if ( !VALID_HOLD_ITEM() )`
- [L1998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1998) **return_statement** `return S_FALSE;`
- [L1998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1998) **unary_expression** `!VALID_HOLD_ITEM()`
- [L2000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2000) **call_expression** `GET_HOLD_ITEM ()`
- [L2000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2000) **init_declarator** `& sITEM = GET_HOLD_ITEM ()`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2003) **if_statement** `if ( sITEM.bVietnamGainItem )`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2003) **return_statement** `return E_FAIL;`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2006) **call_expression** `GLItemMan::GetInstance()`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2006) **call_expression** `GLItemMan::GetInstance().GetItem ( sITEM.sNativeID )`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2006) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( sITEM.sNativeID )`
- [L2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2007) **if_statement** `if ( !pITEM )`
- [L2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2007) **return_statement** `return S_FALSE;`
- [L2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2007) **unary_expression** `!pITEM`
- [L2009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2009) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_CURE`
- [L2009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2009) **if_statement** `if ( pITEM->sBasicOp.emItemType != ITEM_CURE && pITEM->sBasicOp.emItemType != ITEM_RECALL && pITEM->sBasicOp.emItemType != ITEM_TELEPORT_CARD && pITEM->sBasicOp.emItemType != ITEM_PET_CARD )`
- [L2009–2010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2009-L2010) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_CURE && pITEM->sBasicOp.emItemType != ITEM_RECALL`
- [L2009–2011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2009-L2011) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_CURE && pITEM->sBasicOp.emItemType != ITEM_RECALL && pITEM->sBasicOp.emItemType != ITEM_TELEPORT_CARD`
- [L2009–2012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2009-L2012) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_CURE && pITEM->sBasicOp.emItemType != ITEM_RECALL && pITEM->sBasicOp.emItemType != ITEM_TELEPORT_CARD && pITEM->sBasicOp.emItemType != ITEM_PET_CARD`
- [L2010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2010) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_RECALL`
- [L2011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2011) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_TELEPORT_CARD`
- [L2012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2012) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_PET_CARD`
- [L2013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2013) **return_statement** `return S_FALSE;`
- [L2017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2017) **assignment_expression** `m_sACTIONQUICK[wSLOT].wACT = pNetMsg->wACT`
- [L2018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2018) **assignment_expression** `m_sACTIONQUICK[wSLOT].sNID = sITEM.sNativeID`
- [L2023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2023) **assignment_expression** `NetMsgFB.wSLOT = wSLOT`
- [L2024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2024) **assignment_expression** `NetMsgFB.sACT = m_sACTIONQUICK[wSLOT]`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2025) **call_expression** `GLGaeaServer::GetInstance()`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2025) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgFB )`
- [L2029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2029) **call_expression** `m_cInventory.FindInsrtable ( pITEM->sBasicOp.wInvenSizeX, pITEM->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L2029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2029) **init_declarator** `bOk = m_cInventory.FindInsrtable ( pITEM->sBasicOp.wInvenSizeX, pITEM->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L2030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2030) **if_statement** `if ( !bOk )`
- [L2030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2030) **return_statement** `return S_OK;`
- [L2030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2030) **unary_expression** `!bOk`
- [L2033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2033) **call_expression** `GET_HOLD_ITEM()`
- [L2033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2033) **call_expression** `m_cInventory.InsertItem ( GET_HOLD_ITEM(), wPosX, wPosY )`
- [L2036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2036) **call_expression** `RELEASE_HOLD_ITEM ()`
- [L2038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2038) **call_expression** `m_cInventory.GetItem ( wPosX, wPosY )`
- [L2038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2038) **init_declarator** `*pInvenItem = m_cInventory.GetItem ( wPosX, wPosY )`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2039) **if_statement** `if ( !pInvenItem )`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2039) **return_statement** `return E_FAIL;`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2039) **unary_expression** `!pInvenItem`
- [L2043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2043) **assignment_expression** `NetMsg_Inven.Data = *pInvenItem`
- [L2044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2044) **call_expression** `GLGaeaServer::GetInstance()`
- [L2044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2044) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsg_Inven)`
- [L2048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2048) **call_expression** `GLGaeaServer::GetInstance()`
- [L2048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2048) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsg_ReleaseHold)`
- [L2050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2050) **return_statement** `return S_OK;`


### GLChar::MsgReqActionQReSet — [L2053–2070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2053-L2070)

`inline HRESULT GLChar::MsgReqActionQReSet ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2055) **cast_expression** `(GLMSG::SNETPC_REQ_ACTIONQUICK_RESET *) nmg`
- [L2055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2055) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_ACTIONQUICK_RESET *) nmg`
- [L2057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2057) **init_declarator** `wSLOT = pNetMsg->wSLOT`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2058) **binary_expression** `EMACTIONQUICK_SIZE <= wSLOT`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2058) **if_statement** `if ( EMACTIONQUICK_SIZE <= wSLOT )`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2058) **return_statement** `return E_FAIL;`
- [L2060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2060) **call_expression** `m_sACTIONQUICK[wSLOT].RESET ()`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2065) **assignment_expression** `NetMsgFB.wSLOT = wSLOT`
- [L2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2066) **assignment_expression** `NetMsgFB.sACT = m_sACTIONQUICK[wSLOT]`
- [L2067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2067) **call_expression** `GLGaeaServer::GetInstance()`
- [L2067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2067) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgFB )`
- [L2069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2069) **return_statement** `return S_OK;`


### GLChar::MsgReqReGenGate — [L2075–2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2075-L2116)

`HRESULT GLChar::MsgReqReGenGate ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2077) **cast_expression** `(GLMSG::SNETPC_REQ_REGEN_GATE *)nmg`
- [L2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2077) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_REGEN_GATE *)nmg`
- [L2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2080) **assignment_expression** `MsgFB.emFB = EMREGEN_GATE_FAIL`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2082) **call_expression** `m_pLandMan->GetCrow ( pNetMsg->dwNpcID )`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2082) **init_declarator** `pCrow = m_pLandMan->GetCrow ( pNetMsg->dwNpcID )`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2083) **goto_statement** `goto _REQ_FAIL;`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2083) **if_statement** `if ( !pCrow )`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2083) **unary_expression** `!pCrow`
- [L2084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2084) **binary_expression** `pCrow->GETCROW() != CROW_NPC`
- [L2084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2084) **call_expression** `pCrow->GETCROW()`
- [L2084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2084) **goto_statement** `goto _REQ_FAIL;`
- [L2084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2084) **if_statement** `if ( pCrow->GETCROW() != CROW_NPC )`
- [L2086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2086) **call_expression** `pCrow->GetMobSchedule()`
- [L2086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2086) **init_declarator** `* pMOBSCH = pCrow->GetMobSchedule()`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2087) **goto_statement** `goto _REQ_FAIL;`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2087) **if_statement** `if ( !pMOBSCH )`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2087) **unary_expression** `!pMOBSCH`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2089) **binary_expression** `pMOBSCH->m_dwPC_REGEN_GATEID == UINT_MAX`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2089) **goto_statement** `goto _REQ_FAIL;`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2089) **if_statement** `if ( pMOBSCH->m_dwPC_REGEN_GATEID == UINT_MAX )`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2091) **call_expression** `m_pLandMan->GetLandGateMan()`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2091) **init_declarator** `* pLandGateMan = &m_pLandMan->GetLandGateMan()`
- [L2092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2092) **call_expression** `pLandGateMan->FindLandGate ( pMOBSCH->m_dwPC_REGEN_GATEID )`
- [L2092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2092) **init_declarator** `pLandGate = pLandGateMan->FindLandGate ( pMOBSCH->m_dwPC_REGEN_GATEID )`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2093) **goto_statement** `goto _REQ_FAIL;`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2093) **if_statement** `if ( !pLandGate )`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2093) **unary_expression** `!pLandGate`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2095) **binary_expression** `pLandGate->GetFlags()&DxLandGate::GATE_IN`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2095) **call_expression** `pLandGate->GetFlags()`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2095) **goto_statement** `goto _REQ_FAIL;`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2095) **if_statement** `if ( !(pLandGate->GetFlags()&DxLandGate::GATE_IN) )`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2095) **unary_expression** `!(pLandGate->GetFlags()&DxLandGate::GATE_IN)`
- [L2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2099) **assignment_expression** `m_sStartMapID = m_pLandMan->GetMapID()`
- [L2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2099) **call_expression** `m_pLandMan->GetMapID()`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2100) **assignment_expression** `m_dwStartGate = pLandGate->GetGateID()`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2100) **call_expression** `pLandGate->GetGateID()`
- [L2104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2104) **assignment_expression** `MsgFB.emFB = EMREGEN_GATE_SUCCEED`
- [L2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2105) **assignment_expression** `MsgFB.sMapID = m_sStartMapID`
- [L2106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2106) **assignment_expression** `MsgFB.dwGateID = m_dwStartGate`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2107) **call_expression** `GLGaeaServer::GetInstance()`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2107) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT(m_dwClientID,&MsgFB)`
- [L2109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2109) **return_statement** `return S_OK;`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2114) **call_expression** `GLGaeaServer::GetInstance()`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2114) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L2115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2115) **return_statement** `return E_FAIL;`


### GLChar::MsgReqCure — [L2118–2175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2118-L2175)

`HRESULT GLChar::MsgReqCure ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2120) **cast_expression** `(GLMSG::SNETPC_REQ_CURE *)nmg`
- [L2120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2120) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_CURE *)nmg`
- [L2123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2123) **assignment_expression** `MsgFB.emFB = EMREGEN_CURE_FAIL`
- [L2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2125) **call_expression** `m_pLandMan->GetCrow ( pNetMsg->dwNpcID )`
- [L2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2125) **init_declarator** `pCrow = m_pLandMan->GetCrow ( pNetMsg->dwNpcID )`
- [L2127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2127) **goto_statement** `goto _REQ_FAIL;`
- [L2127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2127) **if_statement** `if ( !pCrow )`
- [L2127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2127) **unary_expression** `!pCrow`
- [L2128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2128) **binary_expression** `pCrow->GETCROW() != CROW_NPC`
- [L2128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2128) **call_expression** `pCrow->GETCROW()`
- [L2128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2128) **goto_statement** `goto _REQ_FAIL;`
- [L2128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2128) **if_statement** `if ( pCrow->GETCROW() != CROW_NPC )`
- [L2133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2133) **call_expression** `pCrow->m_pCrowData->m_sNpcTalkDlg.IsCURE()`
- [L2133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2133) **init_declarator** `bCURE = pCrow->m_pCrowData->m_sNpcTalkDlg.IsCURE()`
- [L2134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2134) **goto_statement** `goto _REQ_FAIL;`
- [L2134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2134) **if_statement** `if ( !bCURE )`
- [L2134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2134) **unary_expression** `!bCURE`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2137) **call_expression** `pCrow->m_pCrowData->m_sNpcTalkDlg.GetTalk( pNetMsg->dwGlobalID )`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2137) **init_declarator** `* pTalk = pCrow->m_pCrowData->m_sNpcTalkDlg.GetTalk( pNetMsg->dwGlobalID )`
- [L2138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2138) **goto_statement** `goto _REQ_FAIL;`
- [L2138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2138) **if_statement** `if ( !pTalk )`
- [L2138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2138) **unary_expression** `!pTalk`
- [L2140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2140) **call_expression** `dynamic_cast<GLCHARLOGIC*>(this)`
- [L2140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2140) **init_declarator** `* pCharLogic = dynamic_cast<GLCHARLOGIC*>(this)`
- [L2141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2141) **if_statement** `if ( pCharLogic )`
- [L2143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2143) **call_expression** `pTalk->DoTEST ( pCharLogic )`
- [L2143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2143) **if_statement** `if ( !(pTalk->DoTEST ( pCharLogic )) )`
- [L2143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2143) **unary_expression** `!(pTalk->DoTEST ( pCharLogic ))`
- [L2145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2145) **goto_statement** `goto _REQ_FAIL;`
- [L2150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2150) **binary_expression** `m_vPos-pCrow->GetPosition()`
- [L2150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2150) **call_expression** `D3DXVECTOR3(m_vPos-pCrow->GetPosition())`
- [L2150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2150) **call_expression** `D3DXVec3Length ( &D3DXVECTOR3(m_vPos-pCrow->GetPosition()) )`
- [L2150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2150) **call_expression** `pCrow->GetPosition()`
- [L2150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2150) **init_declarator** `fDist = D3DXVec3Length ( &D3DXVECTOR3(m_vPos-pCrow->GetPosition()) )`
- [L2151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2151) **binary_expression** `pCrow->GetBodyRadius() + GETBODYRADIUS()`
- [L2151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2151) **binary_expression** `pCrow->GetBodyRadius() + GETBODYRADIUS() + 30`
- [L2151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2151) **call_expression** `GETBODYRADIUS()`
- [L2151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2151) **call_expression** `pCrow->GetBodyRadius()`
- [L2151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2151) **cast_expression** `(float) (pCrow->GetBodyRadius() + GETBODYRADIUS() + 30)`
- [L2151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2151) **init_declarator** `fTalkRange = (float) (pCrow->GetBodyRadius() + GETBODYRADIUS() + 30)`
- [L2152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2152) **binary_expression** `fTalkRange + 20`
- [L2152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2152) **init_declarator** `fTalkableDis = fTalkRange + 20`
- [L2154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2154) **binary_expression** `fDist>fTalkableDis`
- [L2154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2154) **goto_statement** `goto _REQ_FAIL;`
- [L2154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2154) **if_statement** `if ( fDist>fTalkableDis )`
- [L2158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2158) **call_expression** `m_sHP.TO_FULL()`
- [L2159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2159) **call_expression** `CURE_STATEBLOW ( DIS_ALL )`
- [L2163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2163) **assignment_expression** `MsgFB.emFB = EMREGEN_CURE_SUCCEED`
- [L2164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2164) **assignment_expression** `MsgFB.sHP = m_sHP`
- [L2165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2165) **assignment_expression** `MsgFB.dwCUREFLAG = DIS_ALL`
- [L2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2167) **call_expression** `GLGaeaServer::GetInstance()`
- [L2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2167) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L2169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2169) **return_statement** `return S_OK;`
- [L2172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2172) **call_expression** `GLGaeaServer::GetInstance()`
- [L2172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2172) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L2174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2174) **return_statement** `return S_OK;`


### GLChar::MsgReqCharReset — [L2177–2248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2177-L2248)

`HRESULT GLChar::MsgReqCharReset ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2179) **cast_expression** `(GLMSG::SNETPC_REQ_CHARRESET *)nmg`
- [L2179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2179) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_CHARRESET *)nmg`
- [L2182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2182) **assignment_expression** `MsgFB.emFB = EMREGEN_CHARRESET_FAIL`
- [L2187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2187) **call_expression** `m_pLandMan->GetCrow ( pNetMsg->dwNpcID )`
- [L2187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2187) **init_declarator** `pCrow = m_pLandMan->GetCrow ( pNetMsg->dwNpcID )`
- [L2189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2189) **goto_statement** `goto _REQ_FAIL;`
- [L2189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2189) **if_statement** `if ( !pCrow )`
- [L2189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2189) **unary_expression** `!pCrow`
- [L2190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2190) **binary_expression** `pCrow->GETCROW() != CROW_NPC`
- [L2190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2190) **call_expression** `pCrow->GETCROW()`
- [L2190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2190) **goto_statement** `goto _REQ_FAIL;`
- [L2190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2190) **if_statement** `if ( pCrow->GETCROW() != CROW_NPC )`
- [L2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2194) **call_expression** `pCrow->m_pCrowData->m_sNpcTalkDlg.IsCHARRESET()`
- [L2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2194) **init_declarator** `bRESET = pCrow->m_pCrowData->m_sNpcTalkDlg.IsCHARRESET()`
- [L2195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2195) **goto_statement** `goto _REQ_FAIL;`
- [L2195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2195) **if_statement** `if ( !bRESET )`
- [L2195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2195) **unary_expression** `!bRESET`
- [L2199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2199) **init_declarator** `wPosX(0)`
- [L2199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2199) **init_declarator** `wPosY(0)`
- [L2200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2200) **call_expression** `m_cInventory.GetCharResetItem ( wPosX, wPosY )`
- [L2200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2200) **init_declarator** `bITEM = m_cInventory.GetCharResetItem ( wPosX, wPosY )`
- [L2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2201) **if_statement** `if ( !bITEM )`
- [L2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2201) **unary_expression** `!bITEM`
- [L2203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2203) **assignment_expression** `MsgFB.emFB = EMREGEN_CHARRESET_ITEM_FAIL`
- [L2204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2204) **goto_statement** `goto _REQ_FAIL;`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2207) **call_expression** `m_cInventory.DeleteItem ( wPosX, wPosY )`
- [L2210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2210) **assignment_expression** `NetMsg_Inven_Delete.wPosX = wPosX`
- [L2211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2211) **assignment_expression** `NetMsg_Inven_Delete.wPosY = wPosY`
- [L2212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2212) **call_expression** `GLGaeaServer::GetInstance()`
- [L2212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2212) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsg_Inven_Delete)`
- [L2217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2217) **call_expression** `RESET_STATS_SKILL()`
- [L2221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2221) **call_expression** `IsACTION(GLAT_SKILL)`
- [L2221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2221) **if_statement** `if ( IsACTION(GLAT_SKILL) )`
- [L2224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2224) **assignment_expression** `NetMsgBrd.dwGaeaID = m_dwGaeaID`
- [L2226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2226) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC *)&NetMsgBrd )`
- [L2226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2226) **cast_expression** `(NET_MSG_GENERIC *)&NetMsgBrd`
- [L2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2228) **call_expression** `TurnAction(GLAT_IDLE)`
- [L2233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2233) **assignment_expression** `MsgFB.emFB = EMREGEN_CHARRESET_SUCCEED`
- [L2234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2234) **assignment_expression** `MsgFB.dwSKILL_P = m_dwSkillPoint`
- [L2235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2235) **assignment_expression** `MsgFB.dwSTATS_P = m_wStatsPoint`
- [L2237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2237) **call_expression** `GLGaeaServer::GetInstance()`
- [L2237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2237) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L2239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2239) **return_statement** `return S_OK;`
- [L2245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2245) **call_expression** `GLGaeaServer::GetInstance()`
- [L2245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2245) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L2247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2247) **return_statement** `return S_OK;`


### GLChar::DoConftStateBackup — [L2250–2274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2250-L2274)

`void GLChar::DoConftStateBackup ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2254) **assignment_expression** `m_sCONFTING.sBACKUP_HP = m_sHP`
- [L2255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2255) **assignment_expression** `m_sCONFTING.sBACKUP_MP = m_sMP`
- [L2256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2256) **assignment_expression** `m_sCONFTING.sBACKUP_SP = m_sSP`
- [L2258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2258) **call_expression** `m_mapPlayHostile.empty()`
- [L2258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2258) **if_statement** `if ( !m_mapPlayHostile.empty() )`
- [L2258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2258) **unary_expression** `!m_mapPlayHostile.empty()`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2260) **assignment_expression** `m_sCONFTING.sOption.fHP_RATE = 1.0f`
- [L2264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2264) **call_expression** `UPDATE_MAX_POINT ( m_sCONFTING.sOption.fHP_RATE )`
- [L2267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2267) **call_expression** `m_sHP.TO_FULL()`
- [L2268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2268) **call_expression** `m_sMP.TO_FULL()`
- [L2269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2269) **call_expression** `m_sSP.TO_FULL()`
- [L2273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2273) **call_expression** `MsgSendUpdateState()`


### GLChar::DoConftStateRestore — [L2276–2300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2276-L2300)

`void GLChar::DoConftStateRestore ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2278) **call_expression** `m_sCONFTING.IsCONFRONTING()`
- [L2278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2278) **if_statement** `if ( !m_sCONFTING.IsCONFRONTING() )`
- [L2278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2278) **return_statement** `return;`
- [L2278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2278) **unary_expression** `!m_sCONFTING.IsCONFRONTING()`
- [L2282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2282) **assignment_expression** `m_sHP = m_sCONFTING.sBACKUP_HP`
- [L2283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2283) **assignment_expression** `m_sMP = m_sCONFTING.sBACKUP_MP`
- [L2284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2284) **assignment_expression** `m_sSP = m_sCONFTING.sBACKUP_SP`
- [L2287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2287) **call_expression** `UPDATE_MAX_POINT ( 1.0f )`
- [L2289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2289) **call_expression** `m_sHP.LIMIT()`
- [L2290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2290) **call_expression** `m_sMP.LIMIT()`
- [L2291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2291) **call_expression** `m_sSP.LIMIT()`
- [L2295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2295) **call_expression** `MsgSendUpdateState()`
- [L2299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2299) **call_expression** `TurnAction(GLAT_IDLE)`


### GLChar::MsgReqConFrontStart — [L2302–2379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2302-L2379)

`HRESULT GLChar::MsgReqConFrontStart ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2304) **cast_expression** `(GLMSG::SNETPC_CONFRONT_START2_FLD *)nmg`
- [L2304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2304) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_CONFRONT_START2_FLD *)nmg`
- [L2306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2306) **call_expression** `m_sCONFTING.RESET()`
- [L2308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2308) **call_expression** `m_cDamageLog.clear ()`
- [L2310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2310) **call_expression** `GLGaeaServer::GetInstance()`
- [L2310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2310) **call_expression** `GLGaeaServer::GetInstance().GetChar(pNetMsg->dwTARID)`
- [L2310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2310) **init_declarator** `pTAR = GLGaeaServer::GetInstance().GetChar(pNetMsg->dwTARID)`
- [L2311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2311) **if_statement** `if ( !pTAR )`
- [L2311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2311) **unary_expression** `!pTAR`
- [L2314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2314) **assignment_expression** `NetMsgFB.emTYPE = EMCONFT_ONE`
- [L2315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2315) **assignment_expression** `NetMsgFB.dwID = m_dwGaeaID`
- [L2316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2316) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2317) **call_expression** `GLGaeaServer::GetInstance()`
- [L2317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2317) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( m_dwClientID, &NetMsgFB )`
- [L2319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2319) **return_statement** `return E_FAIL;`
- [L2323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2323) **call_expression** `pTAR->IsDie()`
- [L2323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2323) **if_statement** `if( pTAR->IsDie() )`
- [L2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2326) **assignment_expression** `NetMsgFB.emTYPE = EMCONFT_ONE`
- [L2327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2327) **assignment_expression** `NetMsgFB.dwID = m_dwGaeaID`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2328) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_DIE_YOU`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2329) **call_expression** `GLGaeaServer::GetInstance()`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2329) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( m_dwClientID, &NetMsgFB )`
- [L2331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2331) **return_statement** `return E_FAIL;`
- [L2335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2335) **call_expression** `IsDie()`
- [L2335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2335) **if_statement** `if( IsDie() )`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2338) **assignment_expression** `NetMsgFB.emTYPE = EMCONFT_ONE`
- [L2339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2339) **assignment_expression** `NetMsgFB.dwID = m_dwGaeaID`
- [L2340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2340) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_DIE_ME`
- [L2341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2341) **call_expression** `GLGaeaServer::GetInstance()`
- [L2341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2341) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( m_dwClientID, &NetMsgFB )`
- [L2343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2343) **return_statement** `return E_FAIL;`
- [L2346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2346) **binary_expression** `( m_vPos + pTAR->m_vPos ) / 2.0f`
- [L2346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2346) **binary_expression** `m_vPos + pTAR->m_vPos`
- [L2346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2346) **init_declarator** `vPosition = ( m_vPos + pTAR->m_vPos ) / 2.0f`
- [L2350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2350) **call_expression** `DelPlayHostile()`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2354) **assignment_expression** `m_sCONFTING.emTYPE = pNetMsg->emTYPE`
- [L2355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2355) **assignment_expression** `m_sCONFTING.dwTAR_ID = pNetMsg->dwTARID`
- [L2356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2356) **assignment_expression** `m_sCONFTING.vPosition = vPosition`
- [L2357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2357) **assignment_expression** `m_sCONFTING.sOption = pNetMsg->sOption`
- [L2361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2361) **assignment_expression** `NetMsgClt.emTYPE = pNetMsg->emTYPE`
- [L2362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2362) **assignment_expression** `NetMsgClt.dwTARID = pNetMsg->dwTARID`
- [L2363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2363) **assignment_expression** `NetMsgClt.vPosition = vPosition`
- [L2364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2364) **assignment_expression** `NetMsgClt.sOption = pNetMsg->sOption`
- [L2365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2365) **call_expression** `GLGaeaServer::GetInstance()`
- [L2365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2365) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsgClt)`
- [L2371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2371) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L2371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2371) **for_statement** `for ( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L2371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2371) **init_declarator** `i=0`
- [L2371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2371) **update_expression** `++i`
- [L2372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2372) **call_expression** `GLGaeaServer::GetInstance()`
- [L2372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2372) **call_expression** `GLGaeaServer::GetInstance().DropOutSummon ( m_dwSummonGUID_FLD[i] )`
- [L2376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2376) **call_expression** `DoConftStateBackup()`
- [L2378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2378) **return_statement** `return S_OK;`


### GLChar::MsgReqConFrontEnd — [L2381–2451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2381-L2451)

`HRESULT GLChar::MsgReqConFrontEnd ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2383) **cast_expression** `(GLMSG::SNETPC_CONFRONT_END2_FLD *)nmg`
- [L2383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2383) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_CONFRONT_END2_FLD *)nmg`
- [L2385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2385) **init_declarator** `emEND = pNetMsg->emEND`
- [L2389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2389) **call_expression** `DoConftStateRestore()`
- [L2393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2393) **assignment_expression** `NetMsgClt.emEND = emEND`
- [L2394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2394) **call_expression** `GLGaeaServer::GetInstance()`
- [L2394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2394) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsgClt)`
- [L2398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2398) **assignment_expression** `NetMsgTarBrd.dwGaeaID = m_dwGaeaID`
- [L2399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2399) **assignment_expression** `NetMsgTarBrd.emEND = emEND`
- [L2401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2401) **switch_statement** `switch ( m_sCONFTING.emTYPE )`
- [L2403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2403) **case_statement** `case EMCONFT_PARTY`
- [L2406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2406) **call_expression** `GLGaeaServer::GetInstance()`
- [L2406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2406) **call_expression** `GLGaeaServer::GetInstance().GetParty(m_dwPartyID)`
- [L2406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2406) **init_declarator** `*pParty = GLGaeaServer::GetInstance().GetParty(m_dwPartyID)`
- [L2407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2407) **if_statement** `if ( pParty )`
- [L2410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2410) **call_expression** `pParty->MBR_CONFRONT_LEAVE(m_dwGaeaID)`
- [L2413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2413) **call_expression** `GLGaeaServer::GetInstance()`
- [L2413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2413) **call_expression** `GLGaeaServer::GetInstance().SENDTOPARTYCLIENT ( m_dwPartyID, &NetMsgTarBrd )`
- [L2416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2416) **break_statement** `break;`
- [L2418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2418) **case_statement** `case EMCONFT_GUILD`
- [L2420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2420) **call_expression** `GLGaeaServer::GetInstance()`
- [L2420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2420) **call_expression** `GLGaeaServer::GetInstance().GetClubMan()`
- [L2420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2420) **init_declarator** `&cClubMan = GLGaeaServer::GetInstance().GetClubMan()`
- [L2421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2421) **call_expression** `cClubMan.GetClub(m_dwGuild)`
- [L2421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2421) **init_declarator** `*pCLUB = cClubMan.GetClub(m_dwGuild)`
- [L2422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2422) **if_statement** `if ( pCLUB )`
- [L2424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2424) **call_expression** `pCLUB->DELCONFT_MEMBER ( m_dwCharID )`
- [L2427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2427) **call_expression** `GLGaeaServer::GetInstance()`
- [L2427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2427) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLUBCLIENT ( m_dwGuild, &NetMsgTarBrd )`
- [L2430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2430) **break_statement** `break;`
- [L2434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2434) **binary_expression** `emEND==EMCONFRONT_END_LOSS`
- [L2434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2434) **binary_expression** `emEND==EMCONFRONT_END_WIN`
- [L2434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2434) **binary_expression** `emEND==EMCONFRONT_END_WIN \|\| emEND==EMCONFRONT_END_LOSS`
- [L2434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2434) **if_statement** `if ( emEND==EMCONFRONT_END_WIN \|\| emEND==EMCONFRONT_END_LOSS )`
- [L2436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2436) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgTarBrd )`
- [L2436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2436) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgTarBrd`
- [L2442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2442) **call_expression** `m_sCONFTING.RESET()`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2445) **call_expression** `m_sCONFTING.SETPOWERFULTIME ( 10.0f )`
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2448) **call_expression** `TurnAction ( GLAT_IDLE )`
- [L2450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2450) **return_statement** `return S_OK;`


### GLChar::MsgActState — [L2453–2491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2453-L2491)

`HRESULT GLChar::MsgActState ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2455) **cast_expression** `(GLMSG::SNETPC_ACTSTATE *)nmg`
- [L2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2455) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_ACTSTATE *)nmg`
- [L2457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2457) **init_declarator** `dwOldActState = m_dwActState`
- [L2461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2461) **binary_expression** `m_dwUserLvl >= USER_GM3`
- [L2461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2461) **binary_expression** `m_dwUserLvl >= USER_GM3 \|\| GLCONST_CHAR::bBATTLEROYAL`
- [L2461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2461) **if_statement** `if ( m_dwUserLvl >= USER_GM3 \|\| GLCONST_CHAR::bBATTLEROYAL )`
- [L2463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2463) **binary_expression** `pNetMsg->dwActState & EM_REQ_VISIBLENONE`
- [L2463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2463) **call_expression** `SetSTATE ( EM_REQ_VISIBLENONE )`
- [L2463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2463) **if_statement** `if ( pNetMsg->dwActState & EM_REQ_VISIBLENONE )`
- [L2464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2464) **call_expression** `ReSetSTATE ( EM_REQ_VISIBLENONE )`
- [L2466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2466) **binary_expression** `pNetMsg->dwActState & EM_REQ_VISIBLEOFF`
- [L2466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2466) **call_expression** `SetSTATE ( EM_REQ_VISIBLEOFF )`
- [L2466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2466) **if_statement** `if ( pNetMsg->dwActState & EM_REQ_VISIBLEOFF )`
- [L2467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2467) **call_expression** `ReSetSTATE ( EM_REQ_VISIBLEOFF )`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2470) **binary_expression** `pNetMsg->dwActState & EM_ACT_PEACEMODE`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2470) **call_expression** `SetSTATE ( EM_ACT_PEACEMODE )`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2470) **if_statement** `if ( pNetMsg->dwActState & EM_ACT_PEACEMODE )`
- [L2471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2471) **call_expression** `ReSetSTATE ( EM_ACT_PEACEMODE )`
- [L2474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2474) **binary_expression** `pNetMsg->dwActState & EM_ACT_VEHICLE_BOOSTER`
- [L2474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2474) **if_statement** `if ( pNetMsg->dwActState & EM_ACT_VEHICLE_BOOSTER )`
- [L2475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2475) **call_expression** `SetSTATE ( EM_ACT_VEHICLE_BOOSTER )`
- [L2477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2477) **call_expression** `ReSetSTATE ( EM_ACT_VEHICLE_BOOSTER )`
- [L2479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2479) **call_expression** `SetSTATE ( EM_ACT_PEACEMODE )`
- [L2479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2479) **if_statement** `if ( m_bPassenger )`
- [L2481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2481) **binary_expression** `dwOldActState != m_dwActState`
- [L2481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2481) **binary_expression** `dwOldActState != m_dwActState \|\| GLCONST_CHAR::bBATTLEROYAL`
- [L2481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2481) **if_statement** `if ( dwOldActState != m_dwActState \|\| GLCONST_CHAR::bBATTLEROYAL )`
- [L2484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2484) **assignment_expression** `NetMsgBrd.dwGaeaID = m_dwGaeaID`
- [L2485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2485) **assignment_expression** `NetMsgBrd.dwActState = m_dwActState`
- [L2487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2487) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgBrd )`
- [L2487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2487) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBrd`
- [L2490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2490) **return_statement** `return S_OK;`


### GLChar::MsgReqGesture — [L2493–2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2493-L2511)

`HRESULT GLChar::MsgReqGesture ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2496) **if_statement** `if ( m_bPassenger )`
- [L2496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2496) **return_statement** `return S_OK;`
- [L2497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2497) **cast_expression** `(GLMSG::SNETPC_REQ_GESTURE *)nmg`
- [L2497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2497) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_GESTURE *)nmg`
- [L2500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2500) **call_expression** `TurnAction ( GLAT_TALK )`
- [L2501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2501) **assignment_expression** `m_dwANISUBSELECT = pNetMsg->dwID`
- [L2505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2505) **assignment_expression** `NetMsgBrd.dwGaeaID = m_dwGaeaID`
- [L2506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2506) **assignment_expression** `NetMsgBrd.dwID = pNetMsg->dwID`
- [L2508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2508) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgBrd )`
- [L2508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2508) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBrd`
- [L2510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2510) **return_statement** `return S_OK;`


### GLChar::MsgReqNpcItemTrade — [L2530–2704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2530-L2704)

`HRESULT GLChar::MsgReqNpcItemTrade ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2532) **cast_expression** `(GLMSG::SNETPC_REQ_NPC_ITEM_TRADE *) nmg`
- [L2532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2532) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_NPC_ITEM_TRADE *) nmg`
- [L2538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2538) **assignment_expression** `MsgFB.emFB = EMNPC_ITEM_TRADE_FAIL`
- [L2541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2541) **call_expression** `m_pLandMan->GetCrow ( pNetMsg->dwNpcID )`
- [L2541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2541) **init_declarator** `pCrow = m_pLandMan->GetCrow ( pNetMsg->dwNpcID )`
- [L2543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2543) **init_declarator** `wPosX[] = { 0, 0, 0, 0, 0 }`
- [L2544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2544) **init_declarator** `wPosY[] = { 0, 0, 0, 0, 0 }`
- [L2545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2545) **init_declarator** `wInsertX(0)`
- [L2545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2545) **init_declarator** `wInsertY(0)`
- [L2547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2547) **init_declarator** `bITEM[] = { FALSE, FALSE, FALSE, FALSE, FALSE }`
- [L2551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2551) **init_declarator** `bOK(FALSE)`
- [L2555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2555) **call_expression** `GLItemMan::GetInstance()`
- [L2555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2555) **call_expression** `GLItemMan::GetInstance().GetItem ( SNATIVEID(pNetMsg->dwB_NID) )`
- [L2555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2555) **call_expression** `SNATIVEID(pNetMsg->dwB_NID)`
- [L2555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2555) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( SNATIVEID(pNetMsg->dwB_NID) )`
- [L2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2556) **goto_statement** `goto _REQ_FAIL;`
- [L2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2556) **if_statement** `if ( !pITEM )`
- [L2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2556) **unary_expression** `!pITEM`
- [L2558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2558) **goto_statement** `goto _REQ_FAIL;`
- [L2558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2558) **if_statement** `if ( !pCrow )`
- [L2558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2558) **unary_expression** `!pCrow`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2559) **binary_expression** `pCrow->GETCROW() != CROW_NPC`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2559) **call_expression** `pCrow->GETCROW()`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2559) **goto_statement** `goto _REQ_FAIL;`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2559) **if_statement** `if ( pCrow->GETCROW() != CROW_NPC )`
- [L2561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2561) **call_expression** `pCrow->m_pCrowData->m_sNpcTalkDlg.GetTalk( pNetMsg->dwGlobalID )`
- [L2561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2561) **init_declarator** `* pTalk = pCrow->m_pCrowData->m_sNpcTalkDlg.GetTalk( pNetMsg->dwGlobalID )`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2563) **goto_statement** `goto _REQ_FAIL;`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2563) **if_statement** `if ( !pTalk )`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2563) **unary_expression** `!pTalk`
- [L2573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2573) **binary_expression** `pTalk->m_sNeedItem[0].dwItemID != pNetMsg->dwA_NID[0]`
- [L2573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2573) **if_statement** `if ( pTalk->m_sNeedItem[0].dwItemID != pNetMsg->dwA_NID[0] \|\| pTalk->m_sNeedItem[1].dwItemID != pNetMsg->dwA_NID[1] \|\| pTalk->m_sNeedItem[2].dwItemID != pNetMsg->dwA_NID[2] \|\| pTalk->m_sNeedItem[3].dwItemID != pNetMsg->dwA_NID[3] \|\| pTalk->m_sNeedItem[4].dwItemID != pNetMsg->dwA_NID[4] \|\| pTalk->m_dwACTION_PARAM2 != pNetMsg->dwB_NID )`
- [L2573–2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2573-L2574) **binary_expression** `pTalk->m_sNeedItem[0].dwItemID != pNetMsg->dwA_NID[0] \|\| pTalk->m_sNeedItem[1].dwItemID != pNetMsg->dwA_NID[1]`
- [L2573–2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2573-L2575) **binary_expression** `pTalk->m_sNeedItem[0].dwItemID != pNetMsg->dwA_NID[0] \|\| pTalk->m_sNeedItem[1].dwItemID != pNetMsg->dwA_NID[1] \|\| pTalk->m_sNeedItem[2].dwItemID != pNetMsg->dwA_NID[2]`
- [L2573–2576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2573-L2576) **binary_expression** `pTalk->m_sNeedItem[0].dwItemID != pNetMsg->dwA_NID[0] \|\| pTalk->m_sNeedItem[1].dwItemID != pNetMsg->dwA_NID[1] \|\| pTalk->m_sNeedItem[2].dwItemID != pNetMsg->dwA_NID[2] \|\| pTalk->m_sNeedItem[3].dwItemID != pNetMsg->dwA_NID[3]`
- [L2573–2577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2573-L2577) **binary_expression** `pTalk->m_sNeedItem[0].dwItemID != pNetMsg->dwA_NID[0] \|\| pTalk->m_sNeedItem[1].dwItemID != pNetMsg->dwA_NID[1] \|\| pTalk->m_sNeedItem[2].dwItemID != pNetMsg->dwA_NID[2] \|\| pTalk->m_sNeedItem[3].dwItemID != pNetMsg->dwA_NID[3] \|\| pTalk->m_sNeedItem[4].dwItemID != pNetMsg->dwA_NID[4]`
- [L2573–2578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2573-L2578) **binary_expression** `pTalk->m_sNeedItem[0].dwItemID != pNetMsg->dwA_NID[0] \|\| pTalk->m_sNeedItem[1].dwItemID != pNetMsg->dwA_NID[1] \|\| pTalk->m_sNeedItem[2].dwItemID != pNetMsg->dwA_NID[2] \|\| pTalk->m_sNeedItem[3].dwItemID != pNetMsg->dwA_NID[3] \|\| pTalk->m_sNeedItem[4].dwItemID != pNetMsg->dwA_NID[4] \|\| pTalk->m_dwACTION_PARAM2 != pNetMsg->dwB_NID`
- [L2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2574) **binary_expression** `pTalk->m_sNeedItem[1].dwItemID != pNetMsg->dwA_NID[1]`
- [L2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2575) **binary_expression** `pTalk->m_sNeedItem[2].dwItemID != pNetMsg->dwA_NID[2]`
- [L2576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2576) **binary_expression** `pTalk->m_sNeedItem[3].dwItemID != pNetMsg->dwA_NID[3]`
- [L2577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2577) **binary_expression** `pTalk->m_sNeedItem[4].dwItemID != pNetMsg->dwA_NID[4]`
- [L2578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2578) **binary_expression** `pTalk->m_dwACTION_PARAM2 != pNetMsg->dwB_NID`
- [L2578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2578) **goto_statement** `goto _REQ_FAIL;`
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2582) **assignment_expression** `bITEM[0] = m_cInventory.GetPileItem ( SNATIVEID(pNetMsg->dwA_NID[0]), wPosX[0], wPosY[0] )`
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2582) **call_expression** `SNATIVEID(pNetMsg->dwA_NID[0])`
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2582) **call_expression** `m_cInventory.GetPileItem ( SNATIVEID(pNetMsg->dwA_NID[0]), wPosX[0], wPosY[0] )`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2585) **assignment_expression** `i = 1`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2585) **binary_expression** `i < MAX_NEEDITEM_COUNT`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2585) **for_statement** `for( i = 1; i < MAX_NEEDITEM_COUNT; i++ )`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2585) **update_expression** `i++`
- [L2587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2587) **binary_expression** `pNetMsg->dwA_NID[i] == UINT_MAX`
- [L2587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2587) **if_statement** `if( pNetMsg->dwA_NID[i] == UINT_MAX )`
- [L2588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2588) **assignment_expression** `bITEM[i] = TRUE`
- [L2590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2590) **assignment_expression** `bITEM[i] = m_cInventory.GetPileItem ( SNATIVEID(pNetMsg->dwA_NID[i]), wPosX[i], wPosY[i] )`
- [L2590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2590) **call_expression** `SNATIVEID(pNetMsg->dwA_NID[i])`
- [L2590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2590) **call_expression** `m_cInventory.GetPileItem ( SNATIVEID(pNetMsg->dwA_NID[i]), wPosX[i], wPosY[i] )`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2592) **binary_expression** `bITEM[0] == FALSE`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2592) **binary_expression** `bITEM[0] == FALSE \|\| bITEM[1] == FALSE`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2592) **binary_expression** `bITEM[0] == FALSE \|\| bITEM[1] == FALSE \|\| bITEM[2] == FALSE`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2592) **binary_expression** `bITEM[0] == FALSE \|\| bITEM[1] == FALSE \|\| bITEM[2] == FALSE \|\| bITEM[3] == FALSE`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2592) **binary_expression** `bITEM[0] == FALSE \|\| bITEM[1] == FALSE \|\| bITEM[2] == FALSE \|\| bITEM[3] == FALSE \|\| bITEM[4] == FALSE`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2592) **binary_expression** `bITEM[1] == FALSE`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2592) **binary_expression** `bITEM[2] == FALSE`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2592) **binary_expression** `bITEM[3] == FALSE`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2592) **binary_expression** `bITEM[4] == FALSE`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2592) **if_statement** `if( bITEM[0] == FALSE \|\| bITEM[1] == FALSE \|\| bITEM[2] == FALSE \|\| bITEM[3] == FALSE \|\| bITEM[4] == FALSE )`
- [L2594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2594) **assignment_expression** `MsgFB.emFB = EMNPC_ITEM_TRADE_ITEM_FAIL`
- [L2595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2595) **goto_statement** `goto _REQ_FAIL;`
- [L2600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2600) **assignment_expression** `i = 0`
- [L2600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2600) **binary_expression** `i < MAX_NEEDITEM_COUNT`
- [L2600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2600) **for_statement** `for( i = 0; i < MAX_NEEDITEM_COUNT; i++ )`
- [L2600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2600) **update_expression** `i++`
- [L2602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2602) **binary_expression** `pNetMsg->dwA_NID[i] == UINT_MAX`
- [L2602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2602) **continue_statement** `continue;`
- [L2602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2602) **if_statement** `if( pNetMsg->dwA_NID[i] == UINT_MAX )`
- [L2604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2604) **assignment_expression** `pDEL_ITEM = m_cInventory.GetItem ( wPosX[i], wPosY[i] )`
- [L2604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2604) **call_expression** `m_cInventory.GetItem ( wPosX[i], wPosY[i] )`
- [L2605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2605) **goto_statement** `goto _REQ_FAIL;`
- [L2605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2605) **if_statement** `if ( !pDEL_ITEM )`
- [L2605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2605) **unary_expression** `!pDEL_ITEM`
- [L2606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2606) **assignment_expression** `sDEL_CUSTOM = pDEL_ITEM->sItemCustom`
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2609) **call_expression** `m_cInventory.DeleteItem ( wPosX[i], wPosY[i] )`
- [L2612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2612) **assignment_expression** `bOK = m_cInventory.FindInsrtable ( pITEM->sBasicOp.wInvenSizeX, pITEM->sBasicOp.wInvenSizeY, wInsertX, wInsertY )`
- [L2612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2612) **call_expression** `m_cInventory.FindInsrtable ( pITEM->sBasicOp.wInvenSizeX, pITEM->sBasicOp.wInvenSizeY, wInsertX, wInsertY )`
- [L2613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2613) **if_statement** `if ( !bOK )`
- [L2613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2613) **unary_expression** `!bOK`
- [L2616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2616) **call_expression** `m_cInventory.InsertItem ( sDEL_CUSTOM, wPosX[i], wPosY[i] )`
- [L2618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2618) **assignment_expression** `MsgFB.emFB = EMNPC_ITEM_TRADE_INSERT_FAIL`
- [L2619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2619) **goto_statement** `goto _REQ_FAIL;`
- [L2625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2625) **call_expression** `GLITEMLMT::GetInstance()`
- [L2625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2625) **call_expression** `GLITEMLMT::GetInstance().ReqItemRoute ( sDEL_CUSTOM, ID_CHAR, m_dwCharID, ID_CHAR, 0, EMITEM_ROUTE_DELETE, sDEL_CUSTOM.wTurnNum )`
- [L2629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2629) **assignment_expression** `sITEM_NEW.sNativeID = SNATIVEID(pNetMsg->dwB_NID)`
- [L2629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2629) **call_expression** `SNATIVEID(pNetMsg->dwB_NID)`
- [L2630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2630) **assignment_expression** `cTIME = CTime::GetCurrentTime()`
- [L2630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2630) **call_expression** `CTime::GetCurrentTime()`
- [L2631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2631) **assignment_expression** `sITEM_NEW.tBORNTIME = cTIME.GetTime()`
- [L2631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2631) **call_expression** `cTIME.GetTime()`
- [L2633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2633) **assignment_expression** `sITEM_NEW.wTurnNum = 1`
- [L2634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2634) **assignment_expression** `sITEM_NEW.cGenType = EMGEN_NPC`
- [L2635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2635) **assignment_expression** `sITEM_NEW.cChnID = (BYTE)GLGaeaServer::GetInstance().GetServerChannel()`
- [L2635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2635) **call_expression** `GLGaeaServer::GetInstance()`
- [L2635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2635) **call_expression** `GLGaeaServer::GetInstance().GetServerChannel()`
- [L2635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2635) **cast_expression** `(BYTE)GLGaeaServer::GetInstance().GetServerChannel()`
- [L2636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2636) **assignment_expression** `sITEM_NEW.cFieldID = (BYTE)GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L2636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2636) **call_expression** `GLGaeaServer::GetInstance()`
- [L2636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2636) **call_expression** `GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L2636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2636) **cast_expression** `(BYTE)GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L2637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2637) **assignment_expression** `sITEM_NEW.lnGenNum = GLITEMLMT::GetInstance().RegItemGen ( sITEM_NEW.sNativeID, EMGEN_NPC )`
- [L2637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2637) **call_expression** `GLITEMLMT::GetInstance()`
- [L2637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2637) **call_expression** `GLITEMLMT::GetInstance().RegItemGen ( sITEM_NEW.sNativeID, EMGEN_NPC )`
- [L2640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2640) **call_expression** `GLItemMan::GetInstance()`
- [L2640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2640) **call_expression** `GLItemMan::GetInstance().GetItem( sITEM_NEW.sNativeID )`
- [L2640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2640) **init_declarator** `* pitem_data_check = GLItemMan::GetInstance().GetItem( sITEM_NEW.sNativeID )`
- [L2641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2641) **binary_expression** `pitem_data_check && pitem_data_check->sBasicOp.bItemColor`
- [L2641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2641) **if_statement** `if ( pitem_data_check && pitem_data_check->sBasicOp.bItemColor )`
- [L2643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2643) **assignment_expression** `sITEM_NEW.wColor1 = pitem_data_check->sBasicOp.wItemColor1`
- [L2644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2644) **assignment_expression** `sITEM_NEW.wColor2 = pitem_data_check->sBasicOp.wItemColor2`
- [L2652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2652) **call_expression** `sITEM_NEW.GENERATE_RANDOM_OPT()`
- [L2652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2652) **if_statement** `if( sITEM_NEW.GENERATE_RANDOM_OPT() )`
- [L2654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2654) **call_expression** `GLITEMLMT::GetInstance()`
- [L2654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2654) **call_expression** `GLITEMLMT::GetInstance().ReqRandomItem( sITEM_NEW )`
- [L2657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2657) **call_expression** `m_cInventory.InsertItem ( sITEM_NEW, wInsertX, wInsertY )`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2658) **call_expression** `m_cInventory.GetItem ( wInsertX, wInsertY )`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2658) **init_declarator** `*pINVENITEM = m_cInventory.GetItem ( wInsertX, wInsertY )`
- [L2659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2659) **if_statement** `if ( !pINVENITEM )`
- [L2659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2659) **return_statement** `return E_FAIL;`
- [L2659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2659) **unary_expression** `!pINVENITEM`
- [L2663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2663) **call_expression** `GLITEMLMT::GetInstance()`
- [L2663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2663) **call_expression** `GLITEMLMT::GetInstance().ReqItemRoute ( sITEM_NEW, ID_CHAR, 0, ID_CHAR, m_dwCharID, EMITEM_ROUTE_CHAR, sITEM_NEW.wTurnNum )`
- [L2667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2667) **call_expression** `QuestStartFromGetITEM ( sITEM_NEW.sNativeID )`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2672) **assignment_expression** `i = 0`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2672) **binary_expression** `i < 5`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2672) **for_statement** `for( i = 0; i < 5; i++ )`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2672) **update_expression** `i++`
- [L2674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2674) **binary_expression** `pNetMsg->dwA_NID[i] == UINT_MAX`
- [L2674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2674) **if_statement** `if( pNetMsg->dwA_NID[i] == UINT_MAX )`
- [L2676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2676) **continue_statement** `continue;`
- [L2678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2678) **assignment_expression** `NetMsgDelete.wPosX = wPosX[i]`
- [L2679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2679) **assignment_expression** `NetMsgDelete.wPosY = wPosY[i]`
- [L2680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2680) **call_expression** `GLGaeaServer::GetInstance()`
- [L2680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2680) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsgDelete)`
- [L2685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2685) **assignment_expression** `NetMsgInsert.Data = *pINVENITEM`
- [L2686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2686) **assignment_expression** `NetMsgInsert.bAllLine = true`
- [L2687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2687) **call_expression** `GLGaeaServer::GetInstance()`
- [L2687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2687) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsgInsert)`
- [L2692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2692) **assignment_expression** `MsgFB.emFB = EMNPC_ITEM_TRADE_SUCCEED`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2693) **call_expression** `GLGaeaServer::GetInstance()`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2693) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L2695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2695) **return_statement** `return S_OK;`
- [L2701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2701) **call_expression** `GLGaeaServer::GetInstance()`
- [L2701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2701) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L2703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2703) **return_statement** `return S_OK;`


### GLChar::MsgReqPhoneNumber — [L2706–2719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2706-L2719)

`HRESULT GLChar::MsgReqPhoneNumber( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2708) **cast_expression** `(GLMSG::SNETPC_PHONE_NUMBER*) nmg`
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2708) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_PHONE_NUMBER*) nmg`
- [L2711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2711) **init_declarator** `* pDBAction = new CSetChaPhoneNumber( m_dwClientID, m_dwCharID, pNetMsg->szPhoneNumber )`
- [L2711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2711) **new_expression** `new CSetChaPhoneNumber( m_dwClientID, m_dwCharID, pNetMsg->szPhoneNumber )`
- [L2713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2713) **call_expression** `GLGaeaServer::GetInstance()`
- [L2713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2713) **call_expression** `GLGaeaServer::GetInstance().GetDBMan()`
- [L2713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2713) **if_statement** `if( GLGaeaServer::GetInstance().GetDBMan() )`
- [L2715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2715) **call_expression** `GLGaeaServer::GetInstance()`
- [L2715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2715) **call_expression** `GLGaeaServer::GetInstance().GetDBMan()`
- [L2715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2715) **call_expression** `GLGaeaServer::GetInstance().GetDBMan()->AddJob( pDBAction )`
- [L2718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2718) **return_statement** `return S_OK;`


### GLChar::MsgPhoneNumber — [L2724–2753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2724-L2753)

`HRESULT GLChar::MsgPhoneNumber( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2726) **cast_expression** `(GLMSG::SNETPC_PHONE_NUMBER_FROM_DB *)nmg`
- [L2726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2726) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_PHONE_NUMBER_FROM_DB *)nmg`
- [L2731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2731) **binary_expression** `pNetMsg->emFB == EMSMS_PHONE_NUMBER_FROM_DB_FAIL`
- [L2731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2731) **if_statement** `if ( pNetMsg->emFB == EMSMS_PHONE_NUMBER_FROM_DB_FAIL )`
- [L2733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2733) **assignment_expression** `MsgFB.emFB = EMSMS_PHONE_NUMBER_FROM_DB_FAIL`
- [L2734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2734) **call_expression** `StringCchCopy ( MsgFB.szPhoneNumber, SMS_RECEIVER, pNetMsg->szPhoneNumber )`
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2735) **call_expression** `GLGaeaServer::GetInstance()`
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2735) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L2736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2736) **return_statement** `return S_FALSE;`
- [L2739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2739) **call_expression** `StringCchCopy ( MsgFB.szPhoneNumber, SMS_RECEIVER, pNetMsg->szPhoneNumber )`
- [L2740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2740) **assignment_expression** `MsgFB.emFB = EMSMS_PHONE_NUMBER_FB_OK`
- [L2741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2741) **call_expression** `GLGaeaServer::GetInstance()`
- [L2741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2741) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L2745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2745) **assignment_expression** `NetMsgAgt.dwID = m_dwGaeaID`
- [L2746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2746) **call_expression** `StringCchCopy ( NetMsgAgt.szName, CHAR_SZNAME, m_szName )`
- [L2747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2747) **call_expression** `StringCchCopy ( NetMsgAgt.szNewPhoneNumber, SMS_RECEIVER, pNetMsg->szPhoneNumber )`
- [L2748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2748) **call_expression** `GLGaeaServer::GetInstance()`
- [L2748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2748) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( m_dwClientID, &NetMsgAgt )`
- [L2750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2750) **call_expression** `GLGaeaServer::GetInstance()`
- [L2750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2750) **call_expression** `GLGaeaServer::GetInstance().ChangeNameMap( this, pNetMsg->szPhoneNumber )`
- [L2752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2752) **return_statement** `return S_OK;`


### GLChar::MsgPetReviveInfo — [L2755–2763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2755-L2763)

`HRESULT GLChar::MsgPetReviveInfo ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2757) **cast_expression** `( GLMSG::SNETPET_REQ_PETREVIVEINFO* ) nmg`
- [L2757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2757) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_REQ_PETREVIVEINFO* ) nmg`
- [L2758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2758) **init_declarator** `*pDbAction = new CGetRestorePetList ( m_dwCharID, m_dwClientID )`
- [L2758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2758) **new_expression** `new CGetRestorePetList ( m_dwCharID, m_dwClientID )`
- [L2759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2759) **call_expression** `GLGaeaServer::GetInstance()`
- [L2759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2759) **call_expression** `GLGaeaServer::GetInstance().GetDBMan ()`
- [L2759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2759) **init_declarator** `* pDBMan = GLGaeaServer::GetInstance().GetDBMan ()`
- [L2760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2760) **call_expression** `pDBMan->AddJob ( pDbAction )`
- [L2760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2760) **if_statement** `if ( pDBMan )`
- [L2762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2762) **return_statement** `return S_OK;`


### GLChar::ActiveVehicle — [L2765–2969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2765-L2969)

`HRESULT GLChar::ActiveVehicle ( bool bActive, bool bMoveMap )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2769) **call_expression** `GLItemMan::GetInstance()`
- [L2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2769) **call_expression** `GLItemMan::GetInstance().GetItem(m_PutOnItems[SLOT_VEHICLE].sNativeID)`
- [L2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2769) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem(m_PutOnItems[SLOT_VEHICLE].sNativeID)`
- [L2770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2770) **if_statement** `if (!pItem)`
- [L2770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2770) **return_statement** `return E_FAIL;`
- [L2770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2770) **unary_expression** `!pItem`
- [L2772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2772) **call_expression** `IsCoolTime(m_PutOnItems[SLOT_VEHICLE].sNativeID)`
- [L2772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2772) **if_statement** `if (IsCoolTime(m_PutOnItems[SLOT_VEHICLE].sNativeID))`
- [L2773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2773) **return_statement** `return E_FAIL;`
- [L2775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2775) **call_expression** `pItem->sBasicOp.IsCoolTime()`
- [L2775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2775) **if_statement** `if (pItem->sBasicOp.IsCoolTime())`
- [L2776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2776) **call_expression** `SetCoolTime(m_PutOnItems[SLOT_VEHICLE].sNativeID, pItem->sBasicOp.emCoolType)`
- [L2780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2780) **if_statement** `if ( bActive )`
- [L2784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2784) **if_statement** `if ( m_bVehicle )`
- [L2786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2786) **assignment_expression** `NetMsgFB.bActive = bActive`
- [L2787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2787) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_RESET`
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2788) **call_expression** `GLGaeaServer::GetInstance()`
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2788) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgFB )`
- [L2789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2789) **return_statement** `return E_FAIL;`
- [L2792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2792) **assignment_expression** `m_bVehicle = TRUE`
- [L2795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2795) **init_declarator** `emType = m_sVehicle.m_emTYPE`
- [L2796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2796) **binary_expression** `emType == VEHICLE_TYPE_BOARD`
- [L2796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2796) **if_statement** `if ( emType == VEHICLE_TYPE_BOARD )`
- [L2798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2798) **assignment_expression** `m_emANISUBTYPE = (EMANI_SUBTYPE) ( AN_SUB_HOVERBOARD )`
- [L2798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2798) **call_expression** `(EMANI_SUBTYPE) ( AN_SUB_HOVERBOARD )`
- [L2800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2800) **assignment_expression** `m_emANISUBTYPE = (EMANI_SUBTYPE) ( AN_SUB_NONE )`
- [L2800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2800) **call_expression** `(EMANI_SUBTYPE) ( AN_SUB_NONE )`
- [L2803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2803) **call_expression** `SetSTATE(EM_ACT_PEACEMODE)`
- [L2806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2806) **call_expression** `VehicleBoosterStateReset()`
- [L2808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2808) **if_statement** `if ( m_sVehicle.m_bBooster )`
- [L2809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2809) **call_expression** `VehicleBoosterStateCharge( true )`
- [L2812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2812) **binary_expression** `i < SKILLFACT_SIZE`
- [L2812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2812) **for_statement** `for ( int i = 0; i < SKILLFACT_SIZE; ++i )`
- [L2812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2812) **init_declarator** `i = 0`
- [L2812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2812) **update_expression** `++i`
- [L2814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2814) **binary_expression** `m_sSKILLFACT[i].sNATIVEID == NATIVEID_NULL()`
- [L2814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2814) **call_expression** `NATIVEID_NULL()`
- [L2814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2814) **continue_statement** `continue;`
- [L2814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2814) **if_statement** `if ( m_sSKILLFACT[i].sNATIVEID == NATIVEID_NULL() )`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2816) **call_expression** `GLSkillMan::GetInstance()`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2816) **call_expression** `GLSkillMan::GetInstance().GetData( m_sSKILLFACT[i].sNATIVEID )`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2816) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData( m_sSKILLFACT[i].sNATIVEID )`
- [L2818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2818) **binary_expression** `pSkill && pSkill->m_sBASIC.emIMPACT_SIDE != SIDE_ENEMY`
- [L2818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2818) **binary_expression** `pSkill->m_sBASIC.emIMPACT_SIDE != SIDE_ENEMY`
- [L2818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2818) **if_statement** `if ( pSkill && pSkill->m_sBASIC.emIMPACT_SIDE != SIDE_ENEMY )`
- [L2820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2820) **call_expression** `DISABLESKEFF( i )`
- [L2825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2825) **call_expression** `m_sQITEMFACT.RESET()`
- [L2826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2826) **call_expression** `m_sPKCOMBOCOUNT.RESET()`
- [L2832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2832) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L2832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2832) **for_statement** `for ( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L2832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2832) **init_declarator** `i=0`
- [L2832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2832) **update_expression** `++i`
- [L2833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2833) **call_expression** `GLGaeaServer::GetInstance()`
- [L2833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2833) **call_expression** `GLGaeaServer::GetInstance().DropOutSummon ( m_dwSummonGUID_FLD[i] )`
- [L2835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2835) **call_expression** `GLCHARLOGIC::INIT_DATA ( FALSE, FALSE )`
- [L2836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2836) **call_expression** `ReSelectAnimation()`
- [L2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2838) **assignment_expression** `NetMsgFB.bActive = true`
- [L2839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2839) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_OK`
- [L2840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2840) **call_expression** `GLGaeaServer::GetInstance()`
- [L2840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2840) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgFB )`
- [L2845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2845) **assignment_expression** `NetMsgBRD.bActive = true`
- [L2846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2846) **assignment_expression** `NetMsgBRD.dwGaeaID = m_dwGaeaID`
- [L2848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2848) **call_expression** `SendMsgViewAround ( reinterpret_cast<NET_MSG_GENERIC*>(&NetMsgBRD) )`
- [L2848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2848) **call_expression** `reinterpret_cast<NET_MSG_GENERIC*>(&NetMsgBRD)`
- [L2857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2857) **if_statement** `if ( !m_bVehicle )`
- [L2857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2857) **unary_expression** `!m_bVehicle`
- [L2860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2860) **assignment_expression** `NetMsgFB.bActive = bActive`
- [L2861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2861) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_RESET`
- [L2862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2862) **call_expression** `GLGaeaServer::GetInstance()`
- [L2862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2862) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgFB )`
- [L2863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2863) **return_statement** `return E_FAIL;`
- [L2866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2866) **assignment_expression** `m_bVehicle = FALSE`
- [L2867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2867) **call_expression** `GetCurRHand()`
- [L2867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2867) **init_declarator** `emRHand = GetCurRHand()`
- [L2868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2868) **call_expression** `GetCurLHand()`
- [L2868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2868) **init_declarator** `emLHand = GetCurLHand()`
- [L2869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2869) **assignment_expression** `m_emANISUBTYPE = CHECK_ANISUB ( m_pITEMS[emRHand], m_pITEMS[emLHand] )`
- [L2869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2869) **call_expression** `CHECK_ANISUB ( m_pITEMS[emRHand], m_pITEMS[emLHand] )`
- [L2872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2872) **call_expression** `VehicleBoosterStateReset()`
- [L2875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2875) **binary_expression** `i < SKILLFACT_SIZE`
- [L2875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2875) **for_statement** `for ( int i = 0; i < SKILLFACT_SIZE; ++i )`
- [L2875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2875) **init_declarator** `i = 0`
- [L2875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2875) **update_expression** `++i`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2877) **binary_expression** `m_sSKILLFACT[i].sNATIVEID == NATIVEID_NULL()`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2877) **call_expression** `NATIVEID_NULL()`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2877) **continue_statement** `continue;`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2877) **if_statement** `if ( m_sSKILLFACT[i].sNATIVEID == NATIVEID_NULL() )`
- [L2879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2879) **call_expression** `GLSkillMan::GetInstance()`
- [L2879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2879) **call_expression** `GLSkillMan::GetInstance().GetData( m_sSKILLFACT[i].sNATIVEID )`
- [L2879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2879) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData( m_sSKILLFACT[i].sNATIVEID )`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2881) **binary_expression** `pSkill && pSkill->m_sBASIC.emIMPACT_SIDE != SIDE_ENEMY`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2881) **binary_expression** `pSkill->m_sBASIC.emIMPACT_SIDE != SIDE_ENEMY`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2881) **if_statement** `if ( pSkill && pSkill->m_sBASIC.emIMPACT_SIDE != SIDE_ENEMY )`
- [L2883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2883) **call_expression** `DISABLESKEFF( i )`
- [L2888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2888) **call_expression** `m_sQITEMFACT.RESET()`
- [L2889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2889) **call_expression** `m_sPKCOMBOCOUNT.RESET()`
- [L2891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2891) **call_expression** `GLCHARLOGIC::INIT_DATA ( FALSE, FALSE )`
- [L2892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2892) **call_expression** `ReSelectAnimation()`
- [L2894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2894) **assignment_expression** `NetMsgFB.bActive = false`
- [L2895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2895) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_OK`
- [L2896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2896) **assignment_expression** `NetMsgFB.bLeaveFieldServer = bMoveMap`
- [L2897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2897) **call_expression** `GLGaeaServer::GetInstance()`
- [L2897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2897) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgFB )`
- [L2902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2902) **assignment_expression** `NetMsgBRD.bActive = false`
- [L2903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2903) **assignment_expression** `NetMsgBRD.dwGaeaID = m_dwGaeaID`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2905) **call_expression** `SendMsgViewAround ( reinterpret_cast<NET_MSG_GENERIC*>(&NetMsgBRD) )`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2905) **call_expression** `reinterpret_cast<NET_MSG_GENERIC*>(&NetMsgBRD)`
- [L2908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2908) **call_expression** `m_sPassenger.Valid()`
- [L2908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2908) **if_statement** `if ( !m_sPassenger.Valid() )`
- [L2908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2908) **return_statement** `return S_OK;`
- [L2908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2908) **unary_expression** `!m_sPassenger.Valid()`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2909) **init_declarator** `dwTargetID = GAEAID_NULL`
- [L2910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2910) **init_declarator** `pTarChar = NULL`
- [L2911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2911) **if_statement** `if ( m_bPassenger )`
- [L2913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2913) **assignment_expression** `dwTargetID = m_sPassenger.GetDriver()`
- [L2913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2913) **call_expression** `m_sPassenger.GetDriver()`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2914) **assignment_expression** `pTarChar = GLGaeaServer::GetInstance().GetChar ( dwTargetID )`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2914) **call_expression** `GLGaeaServer::GetInstance()`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2914) **call_expression** `GLGaeaServer::GetInstance().GetChar ( dwTargetID )`
- [L2918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2918) **assignment_expression** `dwTargetID = m_sPassenger.GetPassenger()`
- [L2918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2918) **call_expression** `m_sPassenger.GetPassenger()`
- [L2919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2919) **assignment_expression** `pTarChar = GLGaeaServer::GetInstance().GetChar ( dwTargetID )`
- [L2919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2919) **call_expression** `GLGaeaServer::GetInstance()`
- [L2919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2919) **call_expression** `GLGaeaServer::GetInstance().GetChar ( dwTargetID )`
- [L2922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2922) **if_statement** `if ( !pTarChar )`
- [L2922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2922) **return_statement** `return FALSE;`
- [L2922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2922) **unary_expression** `!pTarChar`
- [L2925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2925) **call_expression** `m_sPassenger.Reset()`
- [L2926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2926) **call_expression** `pTarChar->m_sPassenger.Reset()`
- [L2930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2930) **assignment_expression** `NetMsg.emCancel = EMPASSENGER_CANCEL_OTHER`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2931) **call_expression** `GLGaeaServer::GetInstance()`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2931) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( m_dwClientID, &NetMsg )`
- [L2936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2936) **assignment_expression** `NetMsg.emCancel = EMPASSENGER_CANCEL_OTHER`
- [L2937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2937) **call_expression** `GLGaeaServer::GetInstance()`
- [L2937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2937) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( pTarChar->m_dwClientID, &NetMsg )`
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2940) **if_statement** `if ( m_bPassenger )`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2942) **assignment_expression** `m_bPassenger = false`
- [L2944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2944) **assignment_expression** `NetMsgBRD.dwGaeaID = m_dwGaeaID`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2945) **assignment_expression** `NetMsgBRD.bActive = false`
- [L2946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2946) **assignment_expression** `NetMsgBRD.dwDriverID = GAEAID_NULL`
- [L2947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2947) **assignment_expression** `NetMsgBRD.dwPassengerID = GAEAID_NULL`
- [L2948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2948) **assignment_expression** `NetMsgBRD.emTYPE = VEHICLE_TYPE_NONE`
- [L2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2949) **assignment_expression** `NetMsgBRD.sVehicleID = NATIVEID_NULL()`
- [L2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2949) **call_expression** `NATIVEID_NULL()`
- [L2950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2950) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgBRD )`
- [L2950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2950) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBRD`
- [L2953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2953) **if_statement** `if ( pTarChar->m_bPassenger )`
- [L2955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2955) **assignment_expression** `pTarChar->m_bPassenger = false`
- [L2957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2957) **assignment_expression** `NetMsgBRD.dwGaeaID = pTarChar->m_dwGaeaID`
- [L2958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2958) **assignment_expression** `NetMsgBRD.bActive = false`
- [L2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2959) **assignment_expression** `NetMsgBRD.dwDriverID = GAEAID_NULL`
- [L2960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2960) **assignment_expression** `NetMsgBRD.dwPassengerID = GAEAID_NULL`
- [L2961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2961) **assignment_expression** `NetMsgBRD.emTYPE = VEHICLE_TYPE_NONE`
- [L2962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2962) **assignment_expression** `NetMsgBRD.sVehicleID = NATIVEID_NULL()`
- [L2962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2962) **call_expression** `NATIVEID_NULL()`
- [L2963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2963) **call_expression** `pTarChar->SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgBRD )`
- [L2963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2963) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBRD`
- [L2968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2968) **return_statement** `return S_OK;`


### GLChar::MsgVehicleSlotExHold — [L2971–3042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2971-L3042)

`HRESULT GLChar::MsgVehicleSlotExHold( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2973) **cast_expression** `( GLMSG::SNET_VEHICLE_REQ_SLOT_EX_HOLD* )nmg`
- [L2973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2973) **init_declarator** `* pNetMsg = ( GLMSG::SNET_VEHICLE_REQ_SLOT_EX_HOLD* )nmg`
- [L2977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2977) **call_expression** `GLItemMan::GetInstance()`
- [L2977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2977) **call_expression** `GLItemMan::GetInstance().GetItem( m_sVehicle.m_sVehicleID )`
- [L2977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2977) **init_declarator** `* pitem_vehicle = GLItemMan::GetInstance().GetItem( m_sVehicle.m_sVehicleID )`
- [L2978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2978) **binary_expression** `pitem_vehicle && pitem_vehicle->sVehicle.bNoAcc`
- [L2978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2978) **if_statement** `if ( pitem_vehicle && pitem_vehicle->sVehicle.bNoAcc )`
- [L2978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2978) **return_statement** `return E_FAIL;`
- [L2982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2982) **call_expression** `GET_HOLD_ITEM ()`
- [L2982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2982) **init_declarator** `sHoldItemCustom = GET_HOLD_ITEM ()`
- [L2983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2983) **call_expression** `m_sVehicle.GetSlotitembySuittype ( pNetMsg->emSuit )`
- [L2983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2983) **init_declarator** `sSlotItemCustom = m_sVehicle.GetSlotitembySuittype ( pNetMsg->emSuit )`
- [L2985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2985) **call_expression** `GLItemMan::GetInstance()`
- [L2985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2985) **call_expression** `GLItemMan::GetInstance().GetItem ( sHoldItemCustom.sNativeID )`
- [L2985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2985) **init_declarator** `* pHoldItem = GLItemMan::GetInstance().GetItem ( sHoldItemCustom.sNativeID )`
- [L2986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2986) **call_expression** `GLItemMan::GetInstance()`
- [L2986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2986) **call_expression** `GLItemMan::GetInstance().GetItem ( sSlotItemCustom.sNativeID )`
- [L2986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2986) **init_declarator** `* pSlotItem = GLItemMan::GetInstance().GetItem ( sSlotItemCustom.sNativeID )`
- [L2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2988) **binary_expression** `!pHoldItem \|\| !pSlotItem`
- [L2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2988) **if_statement** `if ( !pHoldItem \|\| !pSlotItem )`
- [L2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2988) **unary_expression** `!pHoldItem`
- [L2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2988) **unary_expression** `!pSlotItem`
- [L2991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2991) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_REQ_SLOT_EX_HOLD_FB_FAIL`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2992) **call_expression** `GLGaeaServer::GetInstance()`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2992) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsgFB)`
- [L2993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2993) **return_statement** `return E_FAIL;`
- [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2996) **binary_expression** `pHoldItem->sBasicOp.emItemType != ITEM_SUIT`
- [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2996) **if_statement** `if ( pHoldItem->sBasicOp.emItemType != ITEM_SUIT )`
- [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2996) **return_statement** `return E_FAIL;`
- [L2998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2998) **binary_expression** `pHoldItem->sSuitOp.emSuit < SUIT_VEHICLE_SKIN`
- [L2998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2998) **binary_expression** `pHoldItem->sSuitOp.emSuit < SUIT_VEHICLE_SKIN && pHoldItem->sSuitOp.emSuit > SUIT_VEHICLE_PARTS_C`
- [L2998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2998) **binary_expression** `pHoldItem->sSuitOp.emSuit > SUIT_VEHICLE_PARTS_C`
- [L2998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L2998) **if_statement** `if ( pHoldItem->sSuitOp.emSuit < SUIT_VEHICLE_SKIN && pHoldItem->sSuitOp.emSuit > SUIT_VEHICLE_PARTS_C )`
- [L3001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3001) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_REQ_SLOT_EX_HOLD_FB_INVALIDITEM`
- [L3002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3002) **call_expression** `GLGaeaServer::GetInstance()`
- [L3002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3002) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsgFB)`
- [L3003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3003) **return_statement** `return E_FAIL;`
- [L3007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3007) **binary_expression** `pHoldItem->sSuitOp.emSuit != pSlotItem->sSuitOp.emSuit`
- [L3007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3007) **if_statement** `if ( pHoldItem->sSuitOp.emSuit != pSlotItem->sSuitOp.emSuit )`
- [L3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3009) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_REQ_SLOT_EX_HOLD_FB_NOMATCH`
- [L3010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3010) **call_expression** `GLGaeaServer::GetInstance()`
- [L3010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3010) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsgFB)`
- [L3011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3011) **return_statement** `return E_FAIL;`
- [L3014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3014) **call_expression** `m_sVehicle.CheckSlotItem( pHoldItem->sBasicOp.sNativeID, pNetMsg->emSuit )`
- [L3014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3014) **if_statement** `if ( !m_sVehicle.CheckSlotItem( pHoldItem->sBasicOp.sNativeID, pNetMsg->emSuit ) )`
- [L3014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3014) **return_statement** `return E_FAIL;`
- [L3014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3014) **unary_expression** `!m_sVehicle.CheckSlotItem( pHoldItem->sBasicOp.sNativeID, pNetMsg->emSuit )`
- [L3017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3017) **call_expression** `m_sVehicle.SetSlotItem ( pNetMsg->emSuit, sHoldItemCustom )`
- [L3018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3018) **assignment_expression** `m_fVehicleSpeedRate = m_sVehicle.GetSpeedRate()`
- [L3018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3018) **call_expression** `m_sVehicle.GetSpeedRate()`
- [L3019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3019) **assignment_expression** `m_fVehicleSpeedVol = m_sVehicle.GetSpeedVol()`
- [L3019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3019) **call_expression** `m_sVehicle.GetSpeedVol()`
- [L3020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3020) **call_expression** `INIT_DATA( FALSE, FALSE )`
- [L3023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3023) **call_expression** `HOLD_ITEM ( sSlotItemCustom )`
- [L3026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3026) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_REQ_SLOT_EX_HOLD_FB_OK`
- [L3027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3027) **assignment_expression** `NetMsgFB.emSuit = pNetMsg->emSuit`
- [L3028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3028) **assignment_expression** `NetMsgFB.sItemCustom = m_sVehicle.m_PutOnItems[pNetMsg->emSuit]`
- [L3029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3029) **call_expression** `GLGaeaServer::GetInstance()`
- [L3029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3029) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsgFB)`
- [L3034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3034) **assignment_expression** `NetMsgBRD.dwGaeaID = m_dwGaeaID`
- [L3035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L3035) **assignment_expression** `NetMsgBRD.emSuit = pNetMsg->emSuit`
