# RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp — part 3

[Back to file index](GLGaeaServer.cpp.md)

- [L2230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2230) **if_statement** `if ( pHoldItem->sBasicOp.emItemType != ITEM_PET_REVIVE )`
- [L2230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2230) **return_statement** `return FALSE;`
- [L2233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2233) **call_expression** `GLITEMLMT::GetInstance()`
- [L2233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2233) **call_expression** `GLITEMLMT::GetInstance().ReqPetAction( pNetMsg->dwPetID, pInvenItem->sItemCustom.sNativeID, EMPET_ACTION_REVIVE, 0 )`
- [L2236–2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2236-L2240) **init_declarator** `* pDbActionRestore = new CRestorePet ( pNetMsg->dwPetID, dwClientID, pOwner->m_dwCharID, pNetMsg->wPosX, pNetMsg->wPosY )`
- [L2236–2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2236-L2240) **new_expression** `new CRestorePet ( pNetMsg->dwPetID, dwClientID, pOwner->m_dwCharID, pNetMsg->wPosX, pNetMsg->wPosY )`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2241) **call_expression** `m_pDBMan->AddJob ( pDbActionRestore )`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2243) **return_statement** `return TRUE;`


### GLGaeaServer::RevivePet — [L2246–2306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2246-L2306)

`BOOL GLGaeaServer::RevivePet ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNETPET_REQ_REVIVE_FROMDB_FB* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2248) **call_expression** `GetChar ( dwGaeaID )`
- [L2248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2248) **init_declarator** `pOwner = GetChar ( dwGaeaID )`
- [L2249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2249) **if_statement** `if ( !pOwner )`
- [L2249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2249) **return_statement** `return FALSE;`
- [L2249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2249) **unary_expression** `!pOwner`
- [L2252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2252) **call_expression** `pOwner->m_cInventory.FindPosItem ( pNetMsg->wPosX, pNetMsg->wPosY )`
- [L2252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2252) **init_declarator** `* pInvenItem = pOwner->m_cInventory.FindPosItem ( pNetMsg->wPosX, pNetMsg->wPosY )`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2253) **if_statement** `if ( !pInvenItem )`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2253) **return_statement** `return FALSE;`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2253) **unary_expression** `!pInvenItem`
- [L2255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2255) **call_expression** `GLItemMan::GetInstance()`
- [L2255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2255) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L2255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2255) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L2256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2256) **if_statement** `if ( !pItem )`
- [L2256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2256) **return_statement** `return FALSE;`
- [L2256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2256) **unary_expression** `!pItem`
- [L2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2257) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_PET_CARD`
- [L2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2257) **if_statement** `if ( pItem->sBasicOp.emItemType != ITEM_PET_CARD )`
- [L2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2257) **return_statement** `return FALSE;`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2260) **call_expression** `pOwner->GET_HOLD_ITEM ()`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2260) **init_declarator** `sHold = pOwner->GET_HOLD_ITEM ()`
- [L2262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2262) **call_expression** `GLItemMan::GetInstance()`
- [L2262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2262) **call_expression** `GLItemMan::GetInstance().GetItem ( sHold.sNativeID )`
- [L2262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2262) **init_declarator** `* pHoldItem = GLItemMan::GetInstance().GetItem ( sHold.sNativeID )`
- [L2263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2263) **if_statement** `if ( !pHoldItem )`
- [L2263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2263) **return_statement** `return FALSE;`
- [L2263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2263) **unary_expression** `!pHoldItem`
- [L2265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2265) **binary_expression** `pHoldItem->sBasicOp.emItemType != ITEM_PET_REVIVE`
- [L2265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2265) **if_statement** `if ( pHoldItem->sBasicOp.emItemType != ITEM_PET_REVIVE )`
- [L2265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2265) **return_statement** `return FALSE;`
- [L2268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2268) **binary_expression** `pOwner->m_dwPetID == pInvenItem->sItemCustom.dwPetID`
- [L2268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2268) **if_statement** `if ( pOwner->m_dwPetID == pInvenItem->sItemCustom.dwPetID )`
- [L2270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2270) **call_expression** `DropOutPET ( pOwner->m_dwPetGUID, true, false )`
- [L2273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2273) **binary_expression** `pInvenItem->sItemCustom.dwPetID != 0`
- [L2273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2273) **if_statement** `if ( pInvenItem->sItemCustom.dwPetID != 0 )`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2275) **init_declarator** `* pDbAction = new CDeletePet ( pOwner->m_dwCharID, pInvenItem->sItemCustom.dwPetID )`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2275) **new_expression** `new CDeletePet ( pOwner->m_dwCharID, pInvenItem->sItemCustom.dwPetID )`
- [L2276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2276) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L2276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2276) **if_statement** `if ( m_pDBMan )`
- [L2280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2280) **assignment_expression** `pInvenItem->sItemCustom.dwPetID = pNetMsg->dwPetID`
- [L2283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2283) **call_expression** `GLITEMLMT::GetInstance()`
- [L2283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2283) **call_expression** `GLITEMLMT::GetInstance().ReqItemRoute ( sHold, ID_CHAR, 0, ID_CHAR, pOwner->m_dwCharID, EMITEM_ROUTE_DELETE, sHold.wTurnNum )`
- [L2286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2286) **call_expression** `pOwner->RELEASE_HOLD_ITEM ()`
- [L2289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2289) **call_expression** `GLGaeaServer::GetInstance()`
- [L2289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2289) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT( dwClientID, &NetMsg_ReleaseHold )`
- [L2293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2293) **assignment_expression** `NetMsg.emFB = EMPET_REQ_REVIVE_FB_OK`
- [L2294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2294) **assignment_expression** `NetMsg.dwPetID = pNetMsg->dwPetID`
- [L2295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2295) **call_expression** `GLGaeaServer::GetInstance()`
- [L2295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2295) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT( dwClientID, &NetMsg )`
- [L2298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2298) **init_declarator** `pPetInfo = new GLPET ()`
- [L2298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2298) **new_expression** `new GLPET ()`
- [L2301–2302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2301-L2302) **init_declarator** `* pDbActionGetPet = new CGetPet ( pPetInfo, pNetMsg->dwPetID, dwClientID, pOwner->m_dwCharID, pNetMsg->wPosX, pNetMsg->wPosY, false, true )`
- [L2301–2302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2301-L2302) **new_expression** `new CGetPet ( pPetInfo, pNetMsg->dwPetID, dwClientID, pOwner->m_dwCharID, pNetMsg->wPosX, pNetMsg->wPosY, false, true )`
- [L2303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2303) **call_expression** `m_pDBMan->AddJob ( pDbActionGetPet )`
- [L2305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2305) **return_statement** `return TRUE;`


### GLGaeaServer::CreatePETOnDB — [L2308–2411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2308-L2411)

`void GLGaeaServer::CreatePETOnDB ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNETPET_CREATEPET_FROMDB_FB* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2312) **call_expression** `GetChar ( dwGaeaID )`
- [L2312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2312) **init_declarator** `pOwner = GetChar ( dwGaeaID )`
- [L2313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2313) **if_statement** `if ( !pOwner )`
- [L2313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2313) **return_statement** `return;`
- [L2313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2313) **unary_expression** `!pOwner`
- [L2315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2315) **assignment_expression** `pOwner->m_bGetPetFromDB = false`
- [L2317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2317) **call_expression** `pOwner->m_cInventory.FindPosItem ( pNetMsg->wPosX, pNetMsg->wPosY )`
- [L2317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2317) **init_declarator** `* pInvenItem = pOwner->m_cInventory.FindPosItem ( pNetMsg->wPosX, pNetMsg->wPosY )`
- [L2318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2318) **if_statement** `if ( !pInvenItem )`
- [L2318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2318) **unary_expression** `!pInvenItem`
- [L2320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2320) **assignment_expression** `NetMsgFB.emFB = EMPET_USECARD_FB_NOITEM`
- [L2321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2321) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2322) **return_statement** `return;`
- [L2325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2325) **call_expression** `GLItemMan::GetInstance()`
- [L2325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2325) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L2325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2325) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2326) **if_statement** `if ( !pItem )`
- [L2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2326) **unary_expression** `!pItem`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2328) **assignment_expression** `NetMsgFB.emFB = EMPET_USECARD_FB_FAIL`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2329) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2330) **return_statement** `return;`
- [L2333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2333) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_PET_CARD`
- [L2333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2333) **if_statement** `if ( pItem->sBasicOp.emItemType != ITEM_PET_CARD )`
- [L2335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2335) **assignment_expression** `NetMsgFB.emFB = EMPET_USECARD_FB_INVALIDCARD`
- [L2336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2336) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2337) **return_statement** `return;`
- [L2342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2342) **call_expression** `GetByMapID ( pOwner->m_sMapID )`
- [L2342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2342) **init_declarator** `* pLandMan = GetByMapID ( pOwner->m_sMapID )`
- [L2343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2343) **if_statement** `if ( !pLandMan )`
- [L2343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2343) **return_statement** `return;`
- [L2343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2343) **unary_expression** `!pLandMan`
- [L2344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2344) **call_expression** `pLandMan->IsPetActivity ()`
- [L2344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2344) **if_statement** `if ( !pLandMan->IsPetActivity () )`
- [L2344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2344) **unary_expression** `!pLandMan->IsPetActivity ()`
- [L2346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2346) **assignment_expression** `pInvenItem->sItemCustom.dwPetID = pNetMsg->dwPetID`
- [L2348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2348) **assignment_expression** `NetMsgFB.emFB = EMPET_USECARD_FB_INVALIDZONE`
- [L2349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2349) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2350) **return_statement** `return;`
- [L2353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2353) **call_expression** `GLCrowDataMan::GetInstance()`
- [L2353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2353) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( pItem->sPet.sPetID )`
- [L2353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2353) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( pItem->sPet.sPetID )`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2354) **if_statement** `if ( !pCrowData )`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2354) **return_statement** `return;`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2354) **unary_expression** `!pCrowData`
- [L2357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2357) **assignment_expression** `pInvenItem->sItemCustom.dwPetID = pNetMsg->dwPetID`
- [L2359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2359) **call_expression** `GLCONST_PET::GetPetData ( pItem->sPet.emPetType )`
- [L2359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2359) **init_declarator** `pPet = GLCONST_PET::GetPetData ( pItem->sPet.emPetType )`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2360) **if_statement** `if ( !pPet )`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2360) **return_statement** `return;`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2360) **unary_expression** `!pPet`
- [L2364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2364) **call_expression** `NewPet.ASSIGN ( *pPet )`
- [L2365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2365) **assignment_expression** `NewPet.m_emTYPE = pItem->sPet.emPetType`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2366) **assignment_expression** `NewPet.m_sPetID = pItem->sPet.sPetID`
- [L2367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2367) **assignment_expression** `NewPet.m_sPetCardID = pInvenItem->sItemCustom.sNativeID`
- [L2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2368) **binary_expression** `PETNAMESIZE+1`
- [L2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2368) **call_expression** `StringCchCopy ( NewPet.m_szName, PETNAMESIZE+1, pCrowData->GetName () )`
- [L2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2368) **call_expression** `pCrowData->GetName ()`
- [L2369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2369) **call_expression** `CreatePET ( &NewPet, dwGaeaID, pNetMsg->dwPetID )`
- [L2369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2369) **init_declarator** `pMyPet = CreatePET ( &NewPet, dwGaeaID, pNetMsg->dwPetID )`
- [L2370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2370) **if_statement** `if ( !pMyPet )`
- [L2370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2370) **return_statement** `return;`
- [L2370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2370) **unary_expression** `!pMyPet`
- [L2381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2381) **assignment_expression** `NetMsg.emTYPE = pMyPet->m_emTYPE`
- [L2382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2382) **assignment_expression** `NetMsg.nFull = pMyPet->m_nFull`
- [L2385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2385) **assignment_expression** `NetMsg.sActiveSkillID_A = pMyPet->m_sActiveSkillID_A`
- [L2386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2386) **assignment_expression** `NetMsg.sActiveSkillID_B = pMyPet->m_sActiveSkillID_B`
- [L2387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2387) **assignment_expression** `NetMsg.bDualSkill = pMyPet->m_bDualSkill`
- [L2389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2389) **assignment_expression** `NetMsg.wSkillNum = static_cast<WORD>(pMyPet->m_ExpSkills.size())`
- [L2389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2389) **call_expression** `pMyPet->m_ExpSkills.size()`
- [L2389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2389) **call_expression** `static_cast<WORD>(pMyPet->m_ExpSkills.size())`
- [L2390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2390) **assignment_expression** `NetMsg.dwPetID = pMyPet->m_dwPetID`
- [L2391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2391) **assignment_expression** `NetMsg.bTrade = false`
- [L2392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2392) **binary_expression** `PETNAMESIZE+1`
- [L2392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2392) **call_expression** `StringCchCopy ( NetMsg.szName, PETNAMESIZE+1, pMyPet->m_szName )`
- [L2394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2394) **call_expression** `pMyPet->m_ExpSkills.begin()`
- [L2394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2394) **init_declarator** `iter = pMyPet->m_ExpSkills.begin()`
- [L2395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2395) **call_expression** `pMyPet->m_ExpSkills.end()`
- [L2395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2395) **init_declarator** `iter_end = pMyPet->m_ExpSkills.end()`
- [L2396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2396) **init_declarator** `i(0)`
- [L2397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2397) **binary_expression** `iter != iter_end`
- [L2397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2397) **for_statement** `for ( ;iter != iter_end; ++iter )`
- [L2397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2397) **update_expression** `++iter`
- [L2399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2399) **assignment_expression** `NetMsg.Skills[i++] = (*iter).second`
- [L2399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2399) **update_expression** `i++`
- [L2402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2402) **binary_expression** `i < PET_ACCETYPE_SIZE`
- [L2402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2402) **for_statement** `for ( WORD i = 0; i < PET_ACCETYPE_SIZE; ++i )`
- [L2402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2402) **init_declarator** `i = 0`
- [L2402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2402) **update_expression** `++i`
- [L2404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2404) **assignment_expression** `NetMsg.PutOnItems[i] = pMyPet->m_PutOnItems[i]`
- [L2407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2407) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsg )`
- [L2410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2410) **call_expression** `GLITEMLMT::GetInstance()`
- [L2410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2410) **call_expression** `GLITEMLMT::GetInstance().ReqItemRoute ( pInvenItem->sItemCustom, ID_CHAR, pOwner->m_dwCharID, ID_CHAR, 0, EMITEM_ROUTE_PETCARD, 1 )`


### GLGaeaServer::GetPETInfoFromDB — [L2413–2515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2413-L2515)

`void GLGaeaServer::GetPETInfoFromDB ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNETPET_GETPET_FROMDB_FB* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2419) **call_expression** `GetChar ( dwGaeaID )`
- [L2419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2419) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L2420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2420) **if_statement** `if ( !pChar )`
- [L2420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2420) **unary_expression** `!pChar`
- [L2422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2422) **call_expression** `SAFE_DELETE ( pNetMsg->pPet )`
- [L2423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2423) **return_statement** `return;`
- [L2427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2427) **binary_expression** `pNetMsg->pPet->m_emTYPE == PET_TYPE_NONE`
- [L2427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2427) **if_statement** `if ( pNetMsg->pPet->m_emTYPE == PET_TYPE_NONE )`
- [L2429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2429) **call_expression** `SAFE_DELETE ( pNetMsg->pPet )`
- [L2430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2430) **return_statement** `return;`
- [L2435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2435) **binary_expression** `pNetMsg->bTrade \|\| pNetMsg->bCardInfo`
- [L2435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2435) **if_statement** `if ( pNetMsg->bTrade \|\| pNetMsg->bCardInfo )`
- [L2439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2439) **assignment_expression** `NetMsgFB.emTYPE = pNetMsg->pPet->m_emTYPE`
- [L2440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2440) **assignment_expression** `NetMsgFB.nFull = pNetMsg->pPet->m_nFull`
- [L2443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2443) **assignment_expression** `NetMsgFB.sActiveSkillID_A = pNetMsg->pPet->m_sActiveSkillID_A`
- [L2444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2444) **assignment_expression** `NetMsgFB.sActiveSkillID_B = pNetMsg->pPet->m_sActiveSkillID_B`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2445) **assignment_expression** `NetMsgFB.bDualSkill = pNetMsg->pPet->m_bDualSkill`
- [L2447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2447) **assignment_expression** `NetMsgFB.wSkillNum = static_cast<WORD>(pNetMsg->pPet->m_ExpSkills.size())`
- [L2447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2447) **call_expression** `pNetMsg->pPet->m_ExpSkills.size()`
- [L2447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2447) **call_expression** `static_cast<WORD>(pNetMsg->pPet->m_ExpSkills.size())`
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2448) **assignment_expression** `NetMsgFB.dwPetID = pNetMsg->dwPetID`
- [L2449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2449) **assignment_expression** `NetMsgFB.bTrade = pNetMsg->bTrade`
- [L2450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2450) **call_expression** `pNetMsg->pPet->m_ExpSkills.begin()`
- [L2450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2450) **init_declarator** `iter = pNetMsg->pPet->m_ExpSkills.begin()`
- [L2451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2451) **call_expression** `pNetMsg->pPet->m_ExpSkills.end()`
- [L2451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2451) **init_declarator** `iter_end = pNetMsg->pPet->m_ExpSkills.end()`
- [L2452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2452) **binary_expression** `PETNAMESIZE+1`
- [L2452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2452) **call_expression** `StringCchCopy ( NetMsgFB.szName, PETNAMESIZE+1, pNetMsg->pPet->m_szName )`
- [L2453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2453) **init_declarator** `i(0)`
- [L2454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2454) **assignment_expression** `NetMsgFB.Skills[i++] = (*iter).second`
- [L2454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2454) **binary_expression** `iter != iter_end`
- [L2454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2454) **for_statement** `for ( ;iter != iter_end; ++iter )`
- [L2454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2454) **update_expression** `++iter`
- [L2454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2454) **update_expression** `i++`
- [L2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2455) **assignment_expression** `NetMsgFB.PutOnItems[i] = pNetMsg->pPet->m_PutOnItems[i]`
- [L2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2455) **binary_expression** `i < PET_ACCETYPE_SIZE`
- [L2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2455) **for_statement** `for ( WORD i = 0; i < PET_ACCETYPE_SIZE; ++i )`
- [L2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2455) **init_declarator** `i = 0`
- [L2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2455) **update_expression** `++i`
- [L2457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2457) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2460) **if_statement** `if ( pNetMsg->bLMTItemCheck )`
- [L2463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2463) **if_statement** `if ( pChar )`
- [L2466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2466) **call_expression** `pNetMsg->pPet->UpdateTimeLmtItem ( pChar )`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2469) **binary_expression** `i < PET_ACCETYPE_SIZE`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2469) **for_statement** `for ( WORD i = 0; i < PET_ACCETYPE_SIZE; ++i )`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2469) **init_declarator** `i = 0`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2469) **update_expression** `++i`
- [L2472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2472) **assignment_expression** `cDropItem.sItemCustom = pNetMsg->pPet->m_PutOnItems[i]`
- [L2473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2473) **call_expression** `pChar->IsInsertToInven ( &cDropItem )`
- [L2473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2473) **if_statement** `if ( pChar->IsInsertToInven ( &cDropItem ) )`
- [L2475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2475) **call_expression** `pChar->InsertToInven ( &cDropItem )`
- [L2479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2479) **if_statement** `if ( pChar->m_pLandMan )`
- [L2481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2481) **call_expression** `pChar->m_pLandMan->DropItem ( pChar->m_vPos, &(cDropItem.sItemCustom), EMGROUP_ONE, pChar->m_dwGaeaID )`
- [L2486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2486) **init_declarator** `* pDbAction = new CDeletePet ( pChar->m_dwCharID, pNetMsg->dwPetID )`
- [L2486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2486) **new_expression** `new CDeletePet ( pChar->m_dwCharID, pNetMsg->dwPetID )`
- [L2487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2487) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L2487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2487) **if_statement** `if ( m_pDBMan )`
- [L2490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2490) **init_declarator** `*pDbAction1 = new CGetRestorePetList ( pChar->m_dwCharID, pChar->m_dwClientID )`
- [L2490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2490) **new_expression** `new CGetRestorePetList ( pChar->m_dwCharID, pChar->m_dwClientID )`
- [L2491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2491) **call_expression** `m_pDBMan->AddJob ( pDbAction1 )`
- [L2491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2491) **if_statement** `if ( m_pDBMan )`
- [L2498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2498) **call_expression** `GetByMapID ( pChar->m_sMapID )`
- [L2498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2498) **init_declarator** `* pLandMan = GetByMapID ( pChar->m_sMapID )`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2499) **binary_expression** `!pLandMan \|\| !pLandMan->IsPetActivity ()`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2499) **call_expression** `pLandMan->IsPetActivity ()`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2499) **if_statement** `if ( !pLandMan \|\| !pLandMan->IsPetActivity () )`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2499) **unary_expression** `!pLandMan`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2499) **unary_expression** `!pLandMan->IsPetActivity ()`
- [L2501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2501) **call_expression** `SAFE_DELETE ( pNetMsg->pPet )`
- [L2502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2502) **assignment_expression** `pChar->m_bGetPetFromDB = false`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2504) **assignment_expression** `NetMsgFB.emFB = EMPET_USECARD_FB_INVALIDZONE`
- [L2505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2505) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2506) **return_statement** `return;`
- [L2510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2510) **call_expression** `CreatePET ( pNetMsg->pPet, dwGaeaID, pNetMsg->dwPetID )`
- [L2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2511) **assignment_expression** `pChar->m_bGetPetFromDB = false`
- [L2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2511) **if_statement** `if ( pChar )`
- [L2514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2514) **call_expression** `SAFE_DELETE ( pNetMsg->pPet )`


### GLGaeaServer::GetPETInfoFromDBError — [L2517–2541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2517-L2541)

`void GLGaeaServer::GetPETInfoFromDBError( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNETPET_GETPET_FROMDB_ERROR* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2521) **call_expression** `GetChar ( dwGaeaID )`
- [L2521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2521) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L2522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2522) **if_statement** `if ( !pChar )`
- [L2522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2522) **unary_expression** `!pChar`
- [L2524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2524) **return_statement** `return;`
- [L2528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2528) **binary_expression** `pNetMsg->bTrade \|\| pNetMsg->bCardInfo`
- [L2528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2528) **binary_expression** `pNetMsg->bTrade \|\| pNetMsg->bCardInfo \|\| pNetMsg->bLMTItemCheck`
- [L2528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2528) **if_statement** `if ( pNetMsg->bTrade \|\| pNetMsg->bCardInfo \|\| pNetMsg->bLMTItemCheck )`
- [L2530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2530) **return_statement** `return;`
- [L2533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2533) **call_expression** `pChar->m_cInventory.FindPosItem ( pNetMsg->wPosX, pNetMsg->wPosY )`
- [L2533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2533) **init_declarator** `* pInvenItem = pChar->m_cInventory.FindPosItem ( pNetMsg->wPosX, pNetMsg->wPosY )`
- [L2534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2534) **assignment_expression** `pInvenItem->sItemCustom.dwPetID = 0`
- [L2534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2534) **if_statement** `if ( pInvenItem )`
- [L2536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2536) **assignment_expression** `pChar->m_bGetPetFromDB = false`
- [L2538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2538) **assignment_expression** `NetMsgFB.emFB = EMPET_USECARD_FB_NODATA`
- [L2539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2539) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`


### GLGaeaServer::ReserveMessage — [L2543–2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2543-L2559)

`void GLGaeaServer::ReserveMessage( DWORD dwClientID, DWORD dwGaeaID, CTime time, LPVOID nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2546) **cast_expression** `(NET_MSG_GENERIC*) nmg`
- [L2546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2546) **init_declarator** `* pNmg = (NET_MSG_GENERIC*) nmg`
- [L2547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2547) **if_statement** `if( !pNmg )`
- [L2547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2547) **return_statement** `return;`
- [L2547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2547) **unary_expression** `!pNmg`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2548) **call_expression** `GetChar(dwGaeaID)`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2548) **init_declarator** `pChar = GetChar(dwGaeaID)`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2549) **if_statement** `if( !pChar )`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2549) **return_statement** `return;`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2549) **unary_expression** `!pChar`
- [L2551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2551) **init_declarator** `dwSize = pNmg->dwSize`
- [L2554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2554) **assignment_expression** `reserveMsg.sendTime = time`
- [L2555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2555) **assignment_expression** `reserveMsg.dwClientID = dwClientID`
- [L2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2556) **assignment_expression** `reserveMsg.dwGaeaID = dwGaeaID`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2557) **call_expression** `memcpy( reserveMsg.sendMsg, nmg, dwSize )`
- [L2558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2558) **call_expression** `m_listReserveMsg.push_back(reserveMsg)`


### GLGaeaServer::ReserveMessage — [L2561–2578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2561-L2578)

`void GLGaeaServer::ReserveMessage( DWORD dwClientID, DWORD dwGaeaID, DWORD dwLatterSec, LPVOID nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2563) **cast_expression** `(NET_MSG_GENERIC*) nmg`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2563) **init_declarator** `* pNmg = (NET_MSG_GENERIC*) nmg`
- [L2564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2564) **if_statement** `if( !pNmg )`
- [L2564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2564) **return_statement** `return;`
- [L2564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2564) **unary_expression** `!pNmg`
- [L2565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2565) **call_expression** `GetChar(dwGaeaID)`
- [L2565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2565) **init_declarator** `pChar = GetChar(dwGaeaID)`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2566) **if_statement** `if( !pChar )`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2566) **return_statement** `return;`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2566) **unary_expression** `!pChar`
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2568) **init_declarator** `dwSize = pNmg->dwSize`
- [L2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2571) **call_expression** `CTime::GetCurrentTime()`
- [L2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2571) **init_declarator** `curTime = CTime::GetCurrentTime()`
- [L2572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2572) **init_declarator** `timeSpan( 0, 0, 0, dwLatterSec )`
- [L2573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2573) **assignment_expression** `reserveMsg.sendTime = curTime + timeSpan`
- [L2573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2573) **binary_expression** `curTime + timeSpan`
- [L2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2574) **assignment_expression** `reserveMsg.dwClientID = dwClientID`
- [L2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2575) **assignment_expression** `reserveMsg.dwGaeaID = dwGaeaID`
- [L2576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2576) **call_expression** `memcpy( reserveMsg.sendMsg, nmg, dwSize )`
- [L2577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2577) **call_expression** `m_listReserveMsg.push_back(reserveMsg)`


### GLGaeaServer::ReserveMessageProcess — [L2580–2602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2580-L2602)

`void GLGaeaServer::ReserveMessageProcess()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2582) **binary_expression** `m_listReserveMsg.size() == 0`
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2582) **call_expression** `m_listReserveMsg.size()`
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2582) **if_statement** `if( m_listReserveMsg.size() == 0 )`
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2582) **return_statement** `return;`
- [L2584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2584) **call_expression** `m_listReserveMsg.begin()`
- [L2584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2584) **init_declarator** `iter = m_listReserveMsg.begin()`
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2586) **call_expression** `CTime::GetCurrentTime()`
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2586) **init_declarator** `curTime = CTime::GetCurrentTime()`
- [L2587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2587) **binary_expression** `iter != m_listReserveMsg.end()`
- [L2587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2587) **call_expression** `m_listReserveMsg.end()`
- [L2587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2587) **for_statement** `for( ; iter != m_listReserveMsg.end(); ++iter )`
- [L2587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2587) **update_expression** `++iter`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2589) **assignment_expression** `reserveMsg = *iter`
- [L2590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2590) **binary_expression** `reserveMsg.sendTime == curTime`
- [L2590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2590) **if_statement** `if( reserveMsg.sendTime == curTime \|\| reserveMsg.sendTime < curTime )`
- [L2590–2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2590-L2591) **binary_expression** `reserveMsg.sendTime == curTime \|\| reserveMsg.sendTime < curTime`
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2591) **binary_expression** `reserveMsg.sendTime < curTime`
- [L2593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2593) **call_expression** `GetChar(reserveMsg.dwGaeaID)`
- [L2593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2593) **init_declarator** `pChar = GetChar(reserveMsg.dwGaeaID)`
- [L2594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2594) **binary_expression** `pChar && pChar->m_dwClientID == reserveMsg.dwClientID`
- [L2594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2594) **binary_expression** `pChar->m_dwClientID == reserveMsg.dwClientID`
- [L2594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2594) **if_statement** `if( pChar && pChar->m_dwClientID == reserveMsg.dwClientID )`
- [L2596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2596) **call_expression** `SENDTOCLIENT( reserveMsg.dwClientID, reserveMsg.sendMsg )`
- [L2598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2598) **call_expression** `m_listReserveMsg.erase( iter-- )`
- [L2598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2598) **update_expression** `iter--`


### GLGaeaServer::ClearReserveDropOutPet — [L2605–2617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2605-L2617)

`void GLGaeaServer::ClearReserveDropOutPet ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2607) **binary_expression** `m_reqDropOutPet.size() == 0`
- [L2607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2607) **call_expression** `m_reqDropOutPet.size()`
- [L2607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2607) **if_statement** `if( m_reqDropOutPet.size() == 0 )`
- [L2607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2607) **return_statement** `return;`
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2609) **call_expression** `m_reqDropOutPet.begin()`
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2609) **init_declarator** `iter = m_reqDropOutPet.begin()`
- [L2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2610) **binary_expression** `iter != m_reqDropOutPet.end()`
- [L2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2610) **call_expression** `m_reqDropOutPet.end()`
- [L2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2610) **for_statement** `for ( ; iter != m_reqDropOutPet.end(); ++iter )`
- [L2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2610) **update_expression** `++iter`
- [L2612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2612) **init_declarator** `sDropoutPetInfo= *(iter)`
- [L2613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2613) **call_expression** `DropOutPET ( sDropoutPetInfo.dwPetGuid, sDropoutPetInfo.bLeaveFieldServer, sDropoutPetInfo.bMoveMap )`
- [L2616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2616) **call_expression** `m_reqDropOutPet.clear()`


### GLGaeaServer::CreateInstantMap — [L2619–2660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2619-L2660)

`HRESULT GLGaeaServer::CreateInstantMap( SNATIVEID sDestMapID, SNATIVEID sInstantMapID, DWORD dwGaeaID, DWORD dwPartyID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2621) **binary_expression** `sInstantMapID.wSubID-1`
- [L2621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2621) **init_declarator** `iMapNum = sInstantMapID.wSubID-1`
- [L2623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2623) **call_expression** `NEW_GLLANDMAN()`
- [L2623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2623) **init_declarator** `*pSrcLandMan = /*new GLLandMan;*/NEW_GLLANDMAN()`
- [L2624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2624) **call_expression** `FindMapNode ( sDestMapID )`
- [L2624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2624) **init_declarator** `*pMapNode = FindMapNode ( sDestMapID )`
- [L2625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2625) **call_expression** `GetInstantMapByMapID ( sDestMapID )`
- [L2625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2625) **init_declarator** `*pDestLandMan = GetInstantMapByMapID ( sDestMapID )`
- [L2627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2627) **if_statement** `if( !pMapNode )`
- [L2627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2627) **return_statement** `return E_FAIL;`
- [L2627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2627) **unary_expression** `!pMapNode`
- [L2628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2628) **if_statement** `if( !pDestLandMan )`
- [L2628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2628) **return_statement** `return E_FAIL;`
- [L2628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2628) **unary_expression** `!pDestLandMan`
- [L2631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2631) **assignment_expression** `smap_node = *pMapNode`
- [L2632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2632) **assignment_expression** `smap_node.sLEVEL_REQUIRE = pMapNode->sLEVEL_REQUIRE`
- [L2633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2633) **assignment_expression** `smap_node.sLEVEL_ETC_FUNC = pMapNode->sLEVEL_ETC_FUNC`
- [L2634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2634) **assignment_expression** `smap_node.sNativeID = sInstantMapID`
- [L2635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2635) **call_expression** `InsertMapList( smap_node )`
- [L2635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2635) **init_declarator** `bInsert = InsertMapList( smap_node )`
- [L2636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2636) **if_statement** `if ( bInsert )`
- [L2638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2638) **call_expression** `m_vecInstantMapId.push_back( sInstantMapID.dwID )`
- [L2641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2641) **binary_expression** `pMapNode->bPKZone==TRUE`
- [L2641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2641) **binary_expression** `pMapNode->bPeaceZone!=FALSE`
- [L2641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2641) **call_expression** `pSrcLandMan->SetMapID ( sInstantMapID, pMapNode->bPeaceZone!=FALSE, pMapNode->bPKZone==TRUE )`
- [L2642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2642) **call_expression** `pSrcLandMan->SetInstantMap( TRUE, dwGaeaID, dwPartyID )`
- [L2643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2643) **call_expression** `pSrcLandMan->LoadFileForInstantMap( pSrcLandMan, pDestLandMan )`
- [L2643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2643) **if_statement** `if( !pSrcLandMan->LoadFileForInstantMap( pSrcLandMan, pDestLandMan ) )`
- [L2643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2643) **return_statement** `return E_FAIL;`
- [L2643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2643) **unary_expression** `!pSrcLandMan->LoadFileForInstantMap( pSrcLandMan, pDestLandMan )`
- [L2647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2647) **call_expression** `InsertMap ( pSrcLandMan )`
- [L2648–2649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2648-L2649) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", sInstantMapID.wMainID, sInstantMapID.wSubID )`
- [L2653–2654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2653-L2654) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", sInstantMapID.wMainID, sInstantMapID.wSubID )`
- [L2655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2655) **return_statement** `return E_FAIL;`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2658) **return_statement** `return S_OK;`


### GLGaeaServer::DeleteInstantMap — [L2663–2721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2663-L2721)

`void GLGaeaServer::DeleteInstantMap( const DWORD i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2668) **init_declarator** `* pLanMan = m_vecLandMan[i]`
- [L2669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2669) **binary_expression** `NULL == pLanMan`
- [L2669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2669) **if_statement** `if ( NULL == pLanMan )`
- [L2669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2669) **return_statement** `return;`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2672) **binary_expression** `pLanMan->m_GlobPCList.m_dwAmount != 0`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2672) **if_statement** `if ( pLanMan->m_GlobPCList.m_dwAmount != 0 )`
- [L2674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2674) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", NetMsg.sInstantMapID.wMainID, NetMsg.sInstantMapID.wSubID )`
- [L2676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2676) **init_declarator** `* pCharNode = pLanMan->m_GlobPCList.m_pHead`
- [L2677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2677) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L2677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2677) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L2679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2679) **init_declarator** `pChar = pCharNode->Data`
- [L2680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2680) **continue_statement** `continue;`
- [L2680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2680) **if_statement** `if( !pChar )`
- [L2680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2680) **unary_expression** `!pChar`
- [L2682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2682) **call_expression** `pLanMan->MoveOutInstantMap( pChar )`
- [L2682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2682) **init_declarator** `bMove = pLanMan->MoveOutInstantMap( pChar )`
- [L2683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2683) **if_statement** `if ( !bMove )`
- [L2683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2683) **unary_expression** `!bMove`
- [L2685–2686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2685-L2686) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", pChar->m_dwCharID, pChar->m_szName, pLanMan->GetMapID().wMainID, pLanMan->GetMapID().wSubID )`
- [L2686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2686) **call_expression** `pLanMan->GetMapID()`
- [L2687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2687) **call_expression** `ReserveDropOutPC( pChar->m_dwGaeaID )`
- [L2692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2692) **call_expression** `pLanMan->GetMapID()`
- [L2692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2692) **init_declarator** `sMapID = pLanMan->GetMapID()`
- [L2695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2695) **call_expression** `m_vecLandMan.begin()`
- [L2695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2695) **call_expression** `m_vecLandMan.end()`
- [L2695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2695) **call_expression** `std::find( m_vecLandMan.begin(), m_vecLandMan.end(), pLanMan )`
- [L2695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2695) **init_declarator** `iter = std::find( m_vecLandMan.begin(), m_vecLandMan.end(), pLanMan )`
- [L2696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2696) **call_expression** `m_vecInstantMapId.begin()`
- [L2696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2696) **call_expression** `m_vecInstantMapId.end()`
- [L2696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2696) **call_expression** `std::find( m_vecInstantMapId.begin(), m_vecInstantMapId.end(), sMapID.dwID )`
- [L2696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2696) **init_declarator** `MapID_iter = std::find( m_vecInstantMapId.begin(), m_vecInstantMapId.end(), sMapID.dwID )`
- [L2697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2697) **binary_expression** `iter == m_vecLandMan.end()`
- [L2697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2697) **call_expression** `m_vecLandMan.end()`
- [L2697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2697) **if_statement** `if( iter == m_vecLandMan.end() )`
- [L2697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2697) **return_statement** `return;`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2698) **binary_expression** `MapID_iter != m_vecInstantMapId.end()`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2698) **call_expression** `m_vecInstantMapId.end()`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2698) **call_expression** `m_vecInstantMapId.erase(MapID_iter)`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2698) **if_statement** `if( MapID_iter != m_vecInstantMapId.end() )`
- [L2700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2700) **call_expression** `m_vecLandMan.erase(iter)`
- [L2701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2701) **assignment_expression** `m_pLandMan[sMapID.wMainID][sMapID.wSubID] = NULL`
- [L2704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2704) **call_expression** `RELEASE_GLLANDMAN( pLanMan )`
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2708) **assignment_expression** `NetMsg.sInstantMapID = sMapID`
- [L2709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2709) **binary_expression** `(LPVOID) &NetMsg`
- [L2709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2709) **call_expression** `SENDTOAGENT ( (LPVOID) &NetMsg )`
- [L2711–2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2711-L2712) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", NetMsg.sInstantMapID.wMainID, NetMsg.sInstantMapID.wSubID )`
- [L2714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2714) **call_expression** `EraseMapList( sMapID )`
- [L2714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2714) **init_declarator** `bErase = EraseMapList( sMapID )`
- [L2715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2715) **if_statement** `if ( !bErase )`
- [L2715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2715) **unary_expression** `!bErase`
- [L2716–2717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2716-L2717) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", sMapID.wMainID, sMapID.wSubID )`
- [L2719–2720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2719-L2720) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", sMapID.wMainID, sMapID.wSubID )`


### GLGaeaServer::ReqZoomOutCheatDetected — [L2723–2748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2723-L2748)

`BOOL GLGaeaServer::ReqZoomOutCheatDetected( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNETPC_ZOOMOUT_CHEAT_DETECTED* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2724) **call_expression** `GetChar( dwGaeaID )`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2724) **init_declarator** `pMyChar = GetChar( dwGaeaID )`
- [L2726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2726) **if_statement** `if( !pMyChar )`
- [L2726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2726) **return_statement** `return FALSE;`
- [L2726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2726) **unary_expression** `!pMyChar`
- [L2728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2728) **binary_expression** `pNetMsg->fZoomOutValue > 200.0f`
- [L2728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2728) **if_statement** `if( pNetMsg->fZoomOutValue > 200.0f )`
- [L2730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2730) **init_declarator** `szMsg[MAX_PATH] = {0}`
- [L2731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2731) **call_expression** `StringCchPrintf( szMsg, MAX_PATH, _T("<string>"), pNetMsg->fZoomOutValue)`
- [L2731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2731) **call_expression** `_T("<string>")`
- [L2732–2736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2732-L2736) **init_declarator** `*pDbAction = new CLogHackProgram( pMyChar->GetUserID(), pMyChar->m_dwCharID, 6920, szMsg )`
- [L2732–2736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2732-L2736) **new_expression** `new CLogHackProgram( pMyChar->GetUserID(), pMyChar->m_dwCharID, 6920, szMsg )`
- [L2733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2733) **call_expression** `pMyChar->GetUserID()`
- [L2738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2738) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L2741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2741) **assignment_expression** `DropMsg.dwCHARID = pMyChar->m_dwCharID`
- [L2742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2742) **call_expression** `GLGaeaServer::GetInstance()`
- [L2742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2742) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT(dwClientID, &DropMsg)`
- [L2744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2744) **return_statement** `return TRUE;`
- [L2747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2747) **return_statement** `return FALSE;`


### GLGaeaServer::ReqActiveVehicleConfirm — [L2749–2758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2749-L2758)

`BOOL GLGaeaServer::ReqActiveVehicleConfirm ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNETPC_ACTIVE_VEHICLE_CONFIRM* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2750) **call_expression** `GetChar ( dwGaeaID )`
- [L2750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2750) **init_declarator** `pOwner = GetChar ( dwGaeaID )`
- [L2751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2751) **if_statement** `if ( !pOwner )`
- [L2751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2751) **return_statement** `return FALSE;`
- [L2751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2751) **unary_expression** `!pOwner`
- [L2752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2752) **if_statement** `if( pNetMsg->bActive )`
- [L2753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2753) **assignment_expression** `pOwner->m_bHoverConfirm = TRUE`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2755) **assignment_expression** `pOwner->m_bHoverConfirm = FALSE`
- [L2757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2757) **return_statement** `return TRUE;`


### GLGaeaServer::ReqActiveVehicle — [L2759–2827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2759-L2827)

`BOOL GLGaeaServer::ReqActiveVehicle ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNETPC_ACTIVE_VEHICLE* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2761) **if_statement** `if( m_bEmptyMsg )`
- [L2761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2761) **return_statement** `return TRUE;`
- [L2762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2762) **call_expression** `IsReserveServerStop ()`
- [L2762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2762) **if_statement** `if ( IsReserveServerStop () )`
- [L2762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2762) **return_statement** `return FALSE;`
- [L2766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2766) **call_expression** `GetChar ( dwGaeaID )`
- [L2766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2766) **init_declarator** `pOwner = GetChar ( dwGaeaID )`
- [L2767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2767) **if_statement** `if ( !pOwner )`
- [L2767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2767) **unary_expression** `!pOwner`
- [L2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2769) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2770) **return_statement** `return FALSE;`
- [L2774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2774) **call_expression** `pOwner->m_sVehicle.IsActiveValue()`
- [L2774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2774) **if_statement** `if ( !pOwner->m_sVehicle.IsActiveValue() )`
- [L2774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2774) **unary_expression** `!pOwner->m_sVehicle.IsActiveValue()`
- [L2779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2779) **return_statement** `return E_FAIL;`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2783) **call_expression** `GetByMapID ( pOwner->m_sMapID )`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2783) **init_declarator** `* pLandMan = GetByMapID ( pOwner->m_sMapID )`
- [L2784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2784) **if_statement** `if ( !pLandMan )`
- [L2784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2784) **return_statement** `return FALSE;`
- [L2784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2784) **unary_expression** `!pLandMan`
- [L2785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2785) **binary_expression** `!pLandMan->IsVehicleActivity () && pNetMsg->bActive`
- [L2785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2785) **call_expression** `pLandMan->IsVehicleActivity ()`
- [L2785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2785) **if_statement** `if ( !pLandMan->IsVehicleActivity () && pNetMsg->bActive )`
- [L2785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2785) **unary_expression** `!pLandMan->IsVehicleActivity ()`
- [L2787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2787) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_MAP_FAIL`
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2788) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2789) **return_statement** `return FALSE;`
- [L2792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2792) **init_declarator** `& sItemCostom = pOwner->m_PutOnItems[SLOT_VEHICLE]`
- [L2793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2793) **binary_expression** `sItemCostom.sNativeID == NATIVEID_NULL()`
- [L2793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2793) **call_expression** `NATIVEID_NULL()`
- [L2793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2793) **if_statement** `if ( sItemCostom.sNativeID == NATIVEID_NULL() )`
- [L2795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2795) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_NO_ITEM`
- [L2796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2796) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2798) **return_statement** `return E_FAIL;`
- [L2801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2801) **call_expression** `GLItemMan::GetInstance()`
- [L2801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2801) **call_expression** `GLItemMan::GetInstance().GetItem( sItemCostom.sNativeID )`
- [L2801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2801) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( sItemCostom.sNativeID )`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2802) **binary_expression** `!pItem \|\| pItem->sBasicOp.emItemType != ITEM_VEHICLE`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2802) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_VEHICLE`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2802) **if_statement** `if ( !pItem \|\| pItem->sBasicOp.emItemType != ITEM_VEHICLE )`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2802) **unary_expression** `!pItem`
- [L2804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2804) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_NO_ITEM`
- [L2805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2805) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2806) **return_statement** `return E_FAIL;`
- [L2809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2809) **call_expression** `pOwner->m_sVehicle.IsNotEnoughFull()`
- [L2809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2809) **if_statement** `if ( pOwner->m_sVehicle.IsNotEnoughFull() )`
- [L2811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2811) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_NOTENOUGH_OIL`
- [L2812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2812) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2813) **return_statement** `return E_FAIL;`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2816) **binary_expression** `pOwner->m_sCONFTING.IsCONFRONTING() && pNetMsg->bActive`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2816) **call_expression** `pOwner->m_sCONFTING.IsCONFRONTING()`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2816) **if_statement** `if ( pOwner->m_sCONFTING.IsCONFRONTING() && pNetMsg->bActive )`
- [L2818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2818) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_FAIL`
- [L2819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2819) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2820) **return_statement** `return E_FAIL;`
- [L2824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2824) **call_expression** `pOwner->ActiveVehicle( pNetMsg->bActive, false )`
- [L2826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2826) **return_statement** `return TRUE;`


### GLGaeaServer::SetActiveVehicle — [L2829–2893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2829-L2893)

`void GLGaeaServer::SetActiveVehicle ( DWORD dwClientID, DWORD dwGaeaID, bool bActive )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2831) **call_expression** `IsReserveServerStop ()`
- [L2831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2831) **if_statement** `if ( IsReserveServerStop () )`
- [L2831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2831) **return_statement** `return;`
- [L2835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2835) **call_expression** `GetChar ( dwGaeaID )`
- [L2835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2835) **init_declarator** `pOwner = GetChar ( dwGaeaID )`
- [L2836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2836) **if_statement** `if ( !pOwner )`
- [L2836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2836) **unary_expression** `!pOwner`
- [L2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2838) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2839) **return_statement** `return;`
- [L2842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2842) **call_expression** `pOwner->m_sVehicle.IsActiveValue()`
- [L2842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2842) **if_statement** `if ( !pOwner->m_sVehicle.IsActiveValue() )`
- [L2842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2842) **unary_expression** `!pOwner->m_sVehicle.IsActiveValue()`
- [L2844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2844) **return_statement** `return;`
- [L2848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2848) **call_expression** `GetByMapID ( pOwner->m_sMapID )`
- [L2848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2848) **init_declarator** `* pLandMan = GetByMapID ( pOwner->m_sMapID )`
- [L2849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2849) **if_statement** `if ( !pLandMan )`
- [L2849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2849) **return_statement** `return;`
- [L2849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2849) **unary_expression** `!pLandMan`
- [L2850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2850) **binary_expression** `!pLandMan->IsVehicleActivity () && bActive`
- [L2850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2850) **call_expression** `pLandMan->IsVehicleActivity ()`
- [L2850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2850) **if_statement** `if ( !pLandMan->IsVehicleActivity () && bActive )`
- [L2850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2850) **unary_expression** `!pLandMan->IsVehicleActivity ()`
- [L2852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2852) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_MAP_FAIL`
- [L2853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2853) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2854) **return_statement** `return;`
- [L2857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2857) **init_declarator** `& sItemCostom = pOwner->m_PutOnItems[SLOT_VEHICLE]`
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2858) **binary_expression** `sItemCostom.sNativeID == NATIVEID_NULL()`
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2858) **call_expression** `NATIVEID_NULL()`
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2858) **if_statement** `if ( sItemCostom.sNativeID == NATIVEID_NULL() )`
- [L2860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2860) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_NO_ITEM`
- [L2861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2861) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2863) **return_statement** `return;`
- [L2866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2866) **call_expression** `GLItemMan::GetInstance()`
- [L2866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2866) **call_expression** `GLItemMan::GetInstance().GetItem( sItemCostom.sNativeID )`
- [L2866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2866) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( sItemCostom.sNativeID )`
- [L2867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2867) **binary_expression** `!pItem \|\| pItem->sBasicOp.emItemType != ITEM_VEHICLE`
- [L2867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2867) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_VEHICLE`
- [L2867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2867) **if_statement** `if ( !pItem \|\| pItem->sBasicOp.emItemType != ITEM_VEHICLE )`
- [L2867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2867) **unary_expression** `!pItem`
- [L2869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2869) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_NO_ITEM`
- [L2870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2870) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2871) **return_statement** `return;`
- [L2874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2874) **call_expression** `pOwner->m_sVehicle.IsNotEnoughFull()`
- [L2874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2874) **if_statement** `if ( pOwner->m_sVehicle.IsNotEnoughFull() )`
- [L2876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2876) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_NOTENOUGH_OIL`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2877) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2878) **return_statement** `return;`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2881) **binary_expression** `pOwner->m_sCONFTING.IsCONFRONTING() && bActive`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2881) **call_expression** `pOwner->m_sCONFTING.IsCONFRONTING()`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2881) **if_statement** `if ( pOwner->m_sCONFTING.IsCONFRONTING() && bActive )`
- [L2883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2883) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_SET_FB_FAIL`
- [L2884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2884) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2885) **return_statement** `return;`
- [L2888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2888) **call_expression** `pOwner->ActiveVehicle( bActive, true )`
- [L2890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2890) **return_statement** `return;`


### GLGaeaServer::ReqGetVehicle — [L2895–3029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2895-L3029)

`BOOL GLGaeaServer::ReqGetVehicle( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNETPC_GET_VEHICLE* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2897) **call_expression** `IsReserveServerStop ()`
- [L2897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2897) **if_statement** `if ( IsReserveServerStop () )`
- [L2897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2897) **return_statement** `return FALSE;`
- [L2901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2901) **call_expression** `GetChar ( dwGaeaID )`
- [L2901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2901) **init_declarator** `pOwner = GetChar ( dwGaeaID )`
- [L2902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2902) **if_statement** `if ( !pOwner )`
- [L2902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2902) **unary_expression** `!pOwner`
- [L2904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2904) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2905) **return_statement** `return FALSE;`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2909) **if_statement** `if ( pOwner->m_bVehicle )`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2909) **return_statement** `return FALSE;`
- [L2912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2912) **init_declarator** `& sItemCustom = pOwner->m_PutOnItems[SLOT_VEHICLE]`
- [L2913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2913) **binary_expression** `sItemCustom.sNativeID == NATIVEID_NULL()`
- [L2913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2913) **call_expression** `NATIVEID_NULL()`
- [L2913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2913) **if_statement** `if ( sItemCustom.sNativeID == NATIVEID_NULL() )`
- [L2915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2915) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_GET_FB_NOITEM`
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2916) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2917) **return_statement** `return E_FAIL;`
- [L2921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2921) **binary_expression** `sItemCustom.sNativeID != pNetMsg->nItemID`
- [L2921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2921) **if_statement** `if ( sItemCustom.sNativeID != pNetMsg->nItemID )`
- [L2923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2923) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_GET_FB_NOITEM`
- [L2924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2924) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2925) **return_statement** `return E_FAIL;`
- [L2930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2930) **call_expression** `GLItemMan::GetInstance()`
- [L2930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2930) **call_expression** `GLItemMan::GetInstance().GetItem ( sItemCustom.sNativeID )`
- [L2930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2930) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sItemCustom.sNativeID )`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2931) **if_statement** `if ( !pItem )`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2931) **unary_expression** `!pItem`
- [L2933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2933) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2934) **return_statement** `return E_FAIL;`
- [L2937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2937) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_VEHICLE`
- [L2937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2937) **if_statement** `if ( pItem->sBasicOp.emItemType != ITEM_VEHICLE )`
- [L2939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2939) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_GET_FB_INVALIDITEM`
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2940) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2941) **return_statement** `return E_FAIL;`
- [L2946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2946) **if_statement** `if ( m_bEmulator )`
- [L2948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2948) **call_expression** `GLCONST_VEHICLE::GetVehicleData ( pItem->sVehicle.emVehicleType )`
- [L2948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2948) **init_declarator** `pVehicle = GLCONST_VEHICLE::GetVehicleData ( pItem->sVehicle.emVehicleType )`
- [L2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2949) **if_statement** `if ( !pVehicle )`
- [L2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2949) **unary_expression** `!pVehicle`
- [L2951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2951) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2952) **return_statement** `return E_FAIL;`
- [L2956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2956) **call_expression** `pOwner->m_sVehicle.ASSIGN( *pVehicle )`
- [L2957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2957) **assignment_expression** `pOwner->m_sVehicle.m_dwOwner = pOwner->m_dwCharID`
- [L2958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2958) **assignment_expression** `pOwner->m_sVehicle.m_sVehicleID = sItemCustom.sNativeID`
- [L2961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2961) **binary_expression** `i<BIKE_COLOR_SLOT_PART_SIZE`
- [L2961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2961) **for_statement** `for ( int i=0; i<BIKE_COLOR_SLOT_PART_SIZE; ++i )`
- [L2961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2961) **init_declarator** `i=0`
- [L2961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2961) **update_expression** `++i`
- [L2963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2963) **binary_expression** `i % 2`
- [L2963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2963) **binary_expression** `i % 2 == 0`
- [L2963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2963) **if_statement** `if ( i % 2 == 0 )`
- [L2964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2964) **assignment_expression** `pOwner->m_sVehicle.m_wColor[i] = pItem->sVehicle.wDefaultColor1`
- [L2966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2966) **assignment_expression** `pOwner->m_sVehicle.m_wColor[i] = pItem->sVehicle.wDefaultColor2`
- [L2969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2969) **call_expression** `CreateVehicle( dwClientID, dwGaeaID, sItemCustom.dwVehicleID )`
- [L2971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2971) **return_statement** `return S_OK;`
- [L2975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2975) **binary_expression** `sItemCustom.dwVehicleID == 0`
- [L2975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2975) **if_statement** `if ( sItemCustom.dwVehicleID == 0 )`
- [L2977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2977) **call_expression** `GLCONST_VEHICLE::GetVehicleData ( pItem->sVehicle.emVehicleType )`
- [L2977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2977) **init_declarator** `pVehicle = GLCONST_VEHICLE::GetVehicleData ( pItem->sVehicle.emVehicleType )`
- [L2978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2978) **if_statement** `if ( !pVehicle )`
- [L2978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2978) **unary_expression** `!pVehicle`
- [L2980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2980) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2981) **return_statement** `return E_FAIL;`
- [L2984–2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2984-L2988) **init_declarator** `* pDbAction = new CCreateVehicle ( dwClientID, pOwner->m_dwCharID , pItem->GetName(), (int)pItem->sVehicle.emVehicleType, (int)sItemCustom.sNativeID.wMainID, (int)sItemCustom.sNativeID.wSubID )`
- [L2984–2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2984-L2988) **new_expression** `new CCreateVehicle ( dwClientID, pOwner->m_dwCharID , pItem->GetName(), (int)pItem->sVehicle.emVehicleType, (int)sItemCustom.sNativeID.wMainID, (int)sItemCustom.sNativeID.wSubID )`
- [L2985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2985) **call_expression** `pItem->GetName()`
- [L2986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2986) **cast_expression** `(int)pItem->sVehicle.emVehicleType`
- [L2987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2987) **cast_expression** `(int)sItemCustom.sNativeID.wMainID`
- [L2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2988) **cast_expression** `(int)sItemCustom.sNativeID.wSubID`
- [L2991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2991) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L2994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2994) **assignment_expression** `sItemCustom.dwVehicleID = UINT_MAX`
- [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L2996) **assignment_expression** `pOwner->m_bGetVehicleFromDB = true`
- [L3002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3002) **if_statement** `if ( pOwner->m_bGetVehicleFromDB )`
- [L3002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3002) **return_statement** `return TRUE;`
- [L3005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3005) **binary_expression** `pOwner->m_sVehicle.m_dwGUID == sItemCustom.dwVehicleID`
- [L3005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3005) **if_statement** `if ( pOwner->m_sVehicle.m_dwGUID == sItemCustom.dwVehicleID )`
- [L3007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3007) **call_expression** `CreateVehicle ( dwClientID, dwGaeaID, sItemCustom.dwVehicleID )`
- [L3008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3008) **return_statement** `return TRUE;`
- [L3011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3011) **call_expression** `GLCONST_VEHICLE::GetVehicleData ( pItem->sVehicle.emVehicleType )`
- [L3011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3011) **init_declarator** `pVehicle = GLCONST_VEHICLE::GetVehicleData ( pItem->sVehicle.emVehicleType )`
- [L3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3012) **if_statement** `if ( !pVehicle )`
- [L3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3012) **unary_expression** `!pVehicle`
- [L3014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3014) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3015) **return_statement** `return E_FAIL;`
- [L3018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3018) **init_declarator** `pNewVehicle = new GLVEHICLE ()`
- [L3018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3018) **new_expression** `new GLVEHICLE ()`
- [L3019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3019) **call_expression** `pNewVehicle->ASSIGN ( *pVehicle )`
- [L3022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3022) **init_declarator** `* pDbAction = new CGetVehicle ( pNewVehicle, sItemCustom.dwVehicleID, dwClientID,pOwner->m_dwCharID )`
- [L3022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3022) **new_expression** `new CGetVehicle ( pNewVehicle, sItemCustom.dwVehicleID, dwClientID,pOwner->m_dwCharID )`
- [L3023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3023) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L3025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3025) **assignment_expression** `pOwner->m_bGetVehicleFromDB = true`
- [L3028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3028) **return_statement** `return TRUE;`


### GLGaeaServer::CreateVehicle — [L3031–3188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3031-L3188)

`BOOL GLGaeaServer::CreateVehicle( DWORD dwClientID, DWORD dwGaeaID, DWORD dwVehicleID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3037) **call_expression** `GetChar ( dwGaeaID )`
- [L3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3037) **init_declarator** `pOwner = GetChar ( dwGaeaID )`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3038) **if_statement** `if ( !pOwner )`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3038) **return_statement** `return FALSE;`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3038) **unary_expression** `!pOwner`
- [L3040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3040) **call_expression** `CTime::GetCurrentTime()`
- [L3040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3040) **init_declarator** `cTIME_CUR = CTime::GetCurrentTime()`
- [L3043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3043) **init_declarator** `sCUSTOM = pOwner->m_PutOnItems[SLOT_VEHICLE]`
- [L3044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3044) **binary_expression** `sCUSTOM.sNativeID == NATIVEID_NULL()`
- [L3044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3044) **call_expression** `NATIVEID_NULL()`
- [L3044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3044) **if_statement** `if ( sCUSTOM.sNativeID == NATIVEID_NULL() )`
- [L3044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3044) **return_statement** `return FALSE;`
- [L3045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3045) **call_expression** `GLItemMan::GetInstance()`
- [L3045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3045) **call_expression** `GLItemMan::GetInstance().GetItem ( sCUSTOM.sNativeID )`
- [L3045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3045) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( sCUSTOM.sNativeID )`
- [L3046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3046) **if_statement** `if ( !pITEM )`
- [L3046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3046) **return_statement** `return FALSE;`
- [L3046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3046) **unary_expression** `!pITEM`
- [L3048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3048) **call_expression** `pITEM->IsTIMELMT()`
- [L3048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3048) **if_statement** `if ( pITEM->IsTIMELMT() )`
- [L3050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3050) **init_declarator** `cSPAN(pITEM->sDrugOp.tTIME_LMT)`
- [L3051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3051) **init_declarator** `cTIME_LMT(sCUSTOM.tBORNTIME)`
- [L3052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3052) **assignment_expression** `cTIME_LMT += cSPAN`
- [L3054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3054) **binary_expression** `cTIME_CUR > cTIME_LMT`
- [L3054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3054) **if_statement** `if ( cTIME_CUR > cTIME_LMT )`
- [L3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3057) **call_expression** `GLITEMLMT::GetInstance()`
- [L3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3057) **call_expression** `GLITEMLMT::GetInstance().ReqItemRoute ( sCUSTOM, ID_CHAR, pOwner->m_dwCharID, ID_CHAR, 0, EMITEM_ROUTE_DELETE, sCUSTOM.wTurnNum )`
- [L3061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3061) **assignment_expression** `NetMsgInvenDelTimeLmt.nidITEM = sCUSTOM.sNativeID`
- [L3062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3062) **call_expression** `SENDTOCLIENT(dwClientID,&NetMsgInvenDelTimeLmt)`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3064) **binary_expression** `pITEM->sBasicOp.emItemType == ITEM_VEHICLE`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3064) **binary_expression** `pITEM->sBasicOp.emItemType == ITEM_VEHICLE && sCUSTOM.dwVehicleID != 0`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3064) **binary_expression** `sCUSTOM.dwVehicleID != 0`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3064) **if_statement** `if ( pITEM->sBasicOp.emItemType == ITEM_VEHICLE && sCUSTOM.dwVehicleID != 0 )`
- [L3066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3066) **call_expression** `SaveVehicle( dwClientID, dwGaeaID, false )`
- [L3069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3069) **call_expression** `pOwner->m_sVehicle.UpdateTimeLmtItem ( pOwner )`
- [L3072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3072) **binary_expression** `i < VEHICLE_ACCETYPE_SIZE`
- [L3072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3072) **for_statement** `for ( WORD i = 0; i < VEHICLE_ACCETYPE_SIZE; ++i )`
- [L3072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3072) **init_declarator** `i = 0`
- [L3072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3072) **update_expression** `++i`
- [L3075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3075) **assignment_expression** `cDropItem.sItemCustom = pOwner->m_sVehicle.m_PutOnItems[i]`
- [L3076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3076) **call_expression** `pOwner->InsertToInven ( &cDropItem )`
- [L3076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3076) **call_expression** `pOwner->IsInsertToInven ( &cDropItem )`
- [L3076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3076) **if_statement** `if ( pOwner->IsInsertToInven ( &cDropItem ) )`
- [L3079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3079) **if_statement** `if ( pOwner->m_pLandMan )`
- [L3081–3084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3081-L3084) **call_expression** `pOwner->m_pLandMan->DropItem ( pOwner->m_vPos, &(cDropItem.sItemCustom), EMGROUP_ONE, dwGaeaID )`
- [L3089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3089) **init_declarator** `* pDeleteVehicle = new CDeleteVehicle ( pOwner->m_dwClientID, pOwner->m_dwCharID, sCUSTOM.dwVehicleID )`
- [L3089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3089) **new_expression** `new CDeleteVehicle ( pOwner->m_dwClientID, pOwner->m_dwCharID, sCUSTOM.dwVehicleID )`
- [L3090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3090) **call_expression** `GetDBMan ()`
- [L3090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3090) **init_declarator** `* pDBMan = GetDBMan ()`
- [L3091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3091) **call_expression** `pDBMan->AddJob ( pDeleteVehicle )`
- [L3091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3091) **if_statement** `if ( pDBMan )`
- [L3095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3095) **call_expression** `pOwner->RELEASE_SLOT_ITEM ( SLOT_VEHICLE )`
- [L3099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3099) **call_expression** `SENDTOCLIENT(dwClientID,&NetMsg_Release)`
- [L3103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3103) **assignment_expression** `NetMsgReleaseBrd.dwGaeaID = dwGaeaID`
- [L3104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3104) **assignment_expression** `NetMsgReleaseBrd.emSlot = SLOT_VEHICLE`
- [L3105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3105) **call_expression** `pOwner->SendMsgViewAround ( reinterpret_cast<NET_MSG_GENERIC*>(&NetMsgReleaseBrd) )`
- [L3105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3105) **call_expression** `reinterpret_cast<NET_MSG_GENERIC*>(&NetMsgReleaseBrd)`
- [L3108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3108) **return_statement** `return FALSE;`
- [L3114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3114) **call_expression** `pOwner->m_sVehicle.SetActiveValue( true )`
- [L3116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3116) **assignment_expression** `NetMsg.emFB = EMVEHICLE_GET_FB_OK`
- [L3117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3117) **assignment_expression** `NetMsg.dwGUID = pOwner->m_sVehicle.m_dwGUID`
- [L3118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3118) **assignment_expression** `NetMsg.dwOwner = pOwner->m_sVehicle.m_dwOwner`
- [L3119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3119) **assignment_expression** `NetMsg.emTYPE = pOwner->m_sVehicle.m_emTYPE`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3120) **assignment_expression** `NetMsg.nFull = pOwner->m_sVehicle.m_nFull`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3121) **assignment_expression** `NetMsg.sVehicleID = pOwner->m_sVehicle.m_sVehicleID`
- [L3122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3122) **assignment_expression** `NetMsg.bBooster = pOwner->m_sVehicle.m_bBooster`
- [L3126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3126) **binary_expression** `i<BIKE_COLOR_SLOT_PART_SIZE`
- [L3126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3126) **for_statement** `for( WORD i=0; i<BIKE_COLOR_SLOT_PART_SIZE; ++i )`
- [L3126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3126) **init_declarator** `i=0`
- [L3126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3126) **update_expression** `++i`
- [L3127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3127) **assignment_expression** `NetMsg.wColor[i] = pOwner->m_sVehicle.m_wColor[i]`
- [L3130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3130) **binary_expression** `i < VEHICLE_ACCETYPE_SIZE`
- [L3130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3130) **for_statement** `for ( WORD i = 0; i < VEHICLE_ACCETYPE_SIZE; ++i )`
- [L3130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3130) **init_declarator** `i = 0`
- [L3130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3130) **update_expression** `++i`
- [L3132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3132) **init_declarator** `sVehicleItem = pOwner->m_sVehicle.m_PutOnItems[i]`
- [L3133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3133) **binary_expression** `sVehicleItem.sNativeID == NATIVEID_NULL ()`
- [L3133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3133) **call_expression** `NATIVEID_NULL ()`
- [L3133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3133) **continue_statement** `continue;`
- [L3133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3133) **if_statement** `if ( sVehicleItem.sNativeID == NATIVEID_NULL () )`
- [L3135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3135) **call_expression** `GLItemMan::GetInstance()`
- [L3135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3135) **call_expression** `GLItemMan::GetInstance().GetItem ( sVehicleItem.sNativeID )`
- [L3135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3135) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( sVehicleItem.sNativeID )`
- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3136) **continue_statement** `continue;`
- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3136) **if_statement** `if ( !pITEM )`
- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3136) **unary_expression** `!pITEM`
- [L3139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3139) **call_expression** `pITEM->IsTIMELMT()`
- [L3139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3139) **if_statement** `if ( pITEM->IsTIMELMT() )`
- [L3141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3141) **init_declarator** `cSPAN(pITEM->sDrugOp.tTIME_LMT)`
- [L3142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3142) **init_declarator** `cTIME_LMT(sVehicleItem.tBORNTIME)`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3143) **assignment_expression** `cTIME_LMT += cSPAN`
- [L3145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3145) **binary_expression** `cTIME_CUR > cTIME_LMT`
- [L3145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3145) **if_statement** `if ( cTIME_CUR > cTIME_LMT )`
- [L3148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3148) **call_expression** `GLITEMLMT::GetInstance()`
- [L3148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3148) **call_expression** `GLITEMLMT::GetInstance().ReqItemRoute ( sVehicleItem, ID_CHAR, pOwner->m_dwCharID, ID_CHAR, 0, EMITEM_ROUTE_DELETE, 0 )`
- [L3151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3151) **assignment_expression** `pOwner->m_sVehicle.m_PutOnItems[i] = SITEMCUSTOM ()`
- [L3151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3151) **call_expression** `SITEMCUSTOM ()`
- [L3155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3155) **assignment_expression** `NetMsgInvenDelTimeLmt.nidITEM = sVehicleItem.sNativeID`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3156) **call_expression** `SENDTOCLIENT(pOwner->m_dwClientID,&NetMsgInvenDelTimeLmt)`
- [L3159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3159) **assignment_expression** `NetMsg.PutOnItems[i] = pOwner->m_sVehicle.m_PutOnItems[i]`
- [L3162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3162) **call_expression** `pOwner->m_sVehicle.ITEM_UPDATE()`
- [L3163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3163) **assignment_expression** `pOwner->m_fVehicleSpeedRate = pOwner->m_sVehicle.GetSpeedRate()`
- [L3163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3163) **call_expression** `pOwner->m_sVehicle.GetSpeedRate()`
- [L3164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3164) **assignment_expression** `pOwner->m_fVehicleSpeedVol = pOwner->m_sVehicle.GetSpeedVol()`
- [L3164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3164) **call_expression** `pOwner->m_sVehicle.GetSpeedVol()`
- [L3165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3165) **call_expression** `pOwner->INIT_DATA( FALSE, FALSE )`
- [L3167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3167) **call_expression** `SENDTOCLIENT ( pOwner->m_dwClientID, &NetMsg )`
- [L3171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3171) **assignment_expression** `NetMsgBrd.dwGaeaID = pOwner->m_dwGaeaID`
- [L3172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3172) **assignment_expression** `NetMsgBrd.emTYPE = pOwner->m_sVehicle.m_emTYPE`
- [L3173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3173) **assignment_expression** `NetMsgBrd.dwGUID = pOwner->m_sVehicle.m_dwGUID`
- [L3174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3174) **assignment_expression** `NetMsgBrd.sVehicleID = pOwner->m_sVehicle.m_sVehicleID`
- [L3176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3176) **binary_expression** `i < VEHICLE_ACCETYPE_SIZE`
- [L3176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3176) **for_statement** `for ( int i = 0; i < VEHICLE_ACCETYPE_SIZE; ++i )`
- [L3176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3176) **init_declarator** `i = 0`
- [L3176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3176) **update_expression** `++i`
- [L3178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3178) **assignment_expression** `NetMsgBrd.PutOnItems[i] = pOwner->m_sVehicle.m_PutOnItems[i]`
- [L3182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3182) **binary_expression** `i<BIKE_COLOR_SLOT_PART_SIZE`
- [L3182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3182) **for_statement** `for( WORD i=0; i<BIKE_COLOR_SLOT_PART_SIZE; ++i )`
- [L3182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3182) **init_declarator** `i=0`
- [L3182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3182) **update_expression** `++i`
- [L3183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3183) **assignment_expression** `NetMsgBrd.wColor[i] = pOwner->m_sVehicle.m_wColor[i]`
- [L3185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3185) **call_expression** `pOwner->SendMsgViewAround ( ( NET_MSG_GENERIC* )&NetMsgBrd )`
- [L3185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3185) **cast_expression** `( NET_MSG_GENERIC* )&NetMsgBrd`
- [L3187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3187) **return_statement** `return TRUE;`


### GLGaeaServer::CreateVehicleOnDB — [L3190–3271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3190-L3271)

`void GLGaeaServer::CreateVehicleOnDB ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_VEHICLE_CREATE_FROMDB_FB* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3194) **call_expression** `GetChar ( dwGaeaID )`
- [L3194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3194) **init_declarator** `pOwner = GetChar ( dwGaeaID )`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3195) **if_statement** `if ( !pOwner )`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3195) **return_statement** `return;`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3195) **unary_expression** `!pOwner`
- [L3197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3197) **assignment_expression** `pOwner->m_bGetVehicleFromDB = false`
- [L3199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3199) **init_declarator** `& sItemCustom = pOwner->m_PutOnItems[SLOT_VEHICLE]`
- [L3200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3200) **binary_expression** `sItemCustom.sNativeID == NATIVEID_NULL()`
- [L3200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3200) **call_expression** `NATIVEID_NULL()`
- [L3200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3200) **if_statement** `if ( sItemCustom.sNativeID == NATIVEID_NULL() \|\| sItemCustom.sNativeID != pNetMsg->sVehicleID )`
- [L3200–3201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3200-L3201) **binary_expression** `sItemCustom.sNativeID == NATIVEID_NULL() \|\| sItemCustom.sNativeID != pNetMsg->sVehicleID`
- [L3201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3201) **binary_expression** `sItemCustom.sNativeID != pNetMsg->sVehicleID`
- [L3203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3203) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_GET_FB_NOITEM`
- [L3204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3204) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3205) **return_statement** `return;`
- [L3208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3208) **call_expression** `GLItemMan::GetInstance()`
- [L3208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3208) **call_expression** `GLItemMan::GetInstance().GetItem ( sItemCustom.sNativeID )`
- [L3208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3208) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sItemCustom.sNativeID )`
- [L3209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3209) **if_statement** `if ( !pItem )`
- [L3209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3209) **unary_expression** `!pItem`
- [L3211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3211) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_GET_FB_FAIL`
- [L3212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3212) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3213) **return_statement** `return;`
- [L3216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3216) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_VEHICLE`
- [L3216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3216) **if_statement** `if ( pItem->sBasicOp.emItemType != ITEM_VEHICLE )`
- [L3218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3218) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_GET_FB_INVALIDITEM`
- [L3219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3219) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3220) **return_statement** `return;`
- [L3224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3224) **assignment_expression** `sItemCustom.dwVehicleID = pNetMsg->dwVehicleID`
- [L3226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3226) **call_expression** `GLCONST_VEHICLE::GetVehicleData ( pItem->sVehicle.emVehicleType )`
- [L3226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3226) **init_declarator** `pVehicle = GLCONST_VEHICLE::GetVehicleData ( pItem->sVehicle.emVehicleType )`
- [L3227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3227) **if_statement** `if ( !pVehicle )`
- [L3227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3227) **return_statement** `return;`
- [L3227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3227) **unary_expression** `!pVehicle`
- [L3229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3229) **call_expression** `pOwner->m_sVehicle.ASSIGN( *pVehicle )`
