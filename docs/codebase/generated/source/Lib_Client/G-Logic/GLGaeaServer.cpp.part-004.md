# RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp — part 4

[Back to file index](GLGaeaServer.cpp.md)

- [L3230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3230) **assignment_expression** `pOwner->m_sVehicle.m_emTYPE = pItem->sVehicle.emVehicleType`
- [L3231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3231) **assignment_expression** `pOwner->m_sVehicle.m_dwGUID = pNetMsg->dwVehicleID`
- [L3232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3232) **assignment_expression** `pOwner->m_sVehicle.m_dwOwner = dwClientID`
- [L3233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3233) **assignment_expression** `pOwner->m_sVehicle.m_sVehicleID = pNetMsg->sVehicleID`
- [L3234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3234) **call_expression** `pOwner->m_sVehicle.SetActiveValue( true )`
- [L3237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3237) **binary_expression** `i<BIKE_COLOR_SLOT_PART_SIZE`
- [L3237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3237) **for_statement** `for ( int i=0; i<BIKE_COLOR_SLOT_PART_SIZE; ++i )`
- [L3237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3237) **init_declarator** `i=0`
- [L3237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3237) **update_expression** `++i`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3239) **binary_expression** `i % 2`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3239) **binary_expression** `i % 2 == 0`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3239) **if_statement** `if ( i % 2 == 0 )`
- [L3240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3240) **assignment_expression** `pOwner->m_sVehicle.m_wColor[i] = pItem->sVehicle.wDefaultColor1`
- [L3242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3242) **assignment_expression** `pOwner->m_sVehicle.m_wColor[i] = pItem->sVehicle.wDefaultColor2`
- [L3246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3246) **call_expression** `CreateVehicle ( dwClientID, dwGaeaID, pNetMsg->dwVehicleID )`
- [L3252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3252) **assignment_expression** `NetMsg.emTYPE = pOwner->m_sVehicle.m_emTYPE`
- [L3253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3253) **assignment_expression** `NetMsg.nFull = pOwner->m_sVehicle.m_nFull`
- [L3254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3254) **assignment_expression** `NetMsg.dwVehicleID = pOwner->m_sVehicle.m_dwGUID`
- [L3255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3255) **assignment_expression** `NetMsg.bTrade = false`
- [L3256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3256) **assignment_expression** `NetMsg.bBooster = pOwner->m_sVehicle.m_bBooster`
- [L3258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3258) **binary_expression** `i < VEHICLE_ACCETYPE_SIZE`
- [L3258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3258) **for_statement** `for ( WORD i = 0; i < VEHICLE_ACCETYPE_SIZE; ++i )`
- [L3258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3258) **init_declarator** `i = 0`
- [L3258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3258) **update_expression** `++i`
- [L3260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3260) **assignment_expression** `NetMsg.PutOnItems[i] = pOwner->m_sVehicle.m_PutOnItems[i]`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3264) **binary_expression** `i<BIKE_COLOR_SLOT_PART_SIZE`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3264) **for_statement** `for( WORD i=0; i<BIKE_COLOR_SLOT_PART_SIZE; ++i )`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3264) **init_declarator** `i=0`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3264) **update_expression** `++i`
- [L3265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3265) **assignment_expression** `NetMsg.wColor[i] = pOwner->m_sVehicle.m_wColor[i]`
- [L3267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3267) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsg )`
- [L3270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3270) **call_expression** `GLITEMLMT::GetInstance()`
- [L3270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3270) **call_expression** `GLITEMLMT::GetInstance().ReqItemRoute ( sItemCustom, ID_CHAR, pOwner->m_dwCharID, ID_CHAR, 0, EMITEM_ROUTE_VEHICLE, 1 )`


### GLGaeaServer::GetVehicleInfoFromDB — [L3273–3352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3273-L3352)

`void GLGaeaServer::GetVehicleInfoFromDB ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_VEHICLE_GET_FROMDB_FB* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3276) **binary_expression** `pNetMsg->pVehicle->m_emTYPE == VEHICLE_TYPE_NONE`
- [L3276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3276) **if_statement** `if ( pNetMsg->pVehicle->m_emTYPE == VEHICLE_TYPE_NONE )`
- [L3278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3278) **call_expression** `SAFE_DELETE ( pNetMsg->pVehicle )`
- [L3279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3279) **return_statement** `return;`
- [L3284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3284) **if_statement** `if ( pNetMsg->bCardInfo )`
- [L3289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3289) **assignment_expression** `NetMsgFB.emTYPE = pNetMsg->pVehicle->m_emTYPE`
- [L3290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3290) **assignment_expression** `NetMsgFB.nFull = pNetMsg->pVehicle->m_nFull`
- [L3291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3291) **assignment_expression** `NetMsgFB.dwVehicleID = pNetMsg->dwVehicleNum`
- [L3292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3292) **assignment_expression** `NetMsgFB.bTrade = pNetMsg->bTrade`
- [L3293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3293) **assignment_expression** `NetMsgFB.bBooster = pNetMsg->pVehicle->m_bBooster`
- [L3295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3295) **binary_expression** `i < VEHICLE_ACCETYPE_SIZE`
- [L3295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3295) **for_statement** `for ( WORD i = 0; i < VEHICLE_ACCETYPE_SIZE; ++i )`
- [L3295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3295) **init_declarator** `i = 0`
- [L3295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3295) **update_expression** `++i`
- [L3296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3296) **assignment_expression** `NetMsgFB.PutOnItems[i] = pNetMsg->pVehicle->m_PutOnItems[i]`
- [L3299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3299) **binary_expression** `i<BIKE_COLOR_SLOT_PART_SIZE`
- [L3299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3299) **for_statement** `for( WORD i=0; i<BIKE_COLOR_SLOT_PART_SIZE; ++i )`
- [L3299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3299) **init_declarator** `i=0`
- [L3299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3299) **update_expression** `++i`
- [L3300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3300) **assignment_expression** `NetMsgFB.wColor[i] = pNetMsg->pVehicle->m_wColor[i]`
- [L3302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3302) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L3306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3306) **if_statement** `if ( pNetMsg->bLMTItemCheck )`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3309) **call_expression** `GetChar ( dwGaeaID )`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3309) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L3310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3310) **if_statement** `if ( pChar )`
- [L3312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3312) **assignment_expression** `pNetMsg->pVehicle->m_dwGUID = pNetMsg->dwVehicleNum`
- [L3314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3314) **call_expression** `pNetMsg->pVehicle->UpdateTimeLmtItem ( pChar )`
- [L3317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3317) **binary_expression** `i < VEHICLE_ACCETYPE_SIZE`
- [L3317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3317) **for_statement** `for ( WORD i = 0; i < VEHICLE_ACCETYPE_SIZE; ++i )`
- [L3317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3317) **init_declarator** `i = 0`
- [L3317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3317) **update_expression** `++i`
- [L3320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3320) **assignment_expression** `cDropItem.sItemCustom = pNetMsg->pVehicle->m_PutOnItems[i]`
- [L3321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3321) **call_expression** `pChar->IsInsertToInven ( &cDropItem )`
- [L3321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3321) **if_statement** `if ( pChar->IsInsertToInven ( &cDropItem ) )`
- [L3323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3323) **call_expression** `pChar->InsertToInven ( &cDropItem )`
- [L3327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3327) **if_statement** `if ( pChar->m_pLandMan )`
- [L3329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3329) **call_expression** `pChar->m_pLandMan->DropItem ( pChar->m_vPos, &(cDropItem.sItemCustom), EMGROUP_ONE, pChar->m_dwGaeaID )`
- [L3334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3334) **init_declarator** `* pDbAction = new CDeleteVehicle ( dwClientID, pChar->m_dwCharID, pNetMsg->dwVehicleNum )`
- [L3334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3334) **new_expression** `new CDeleteVehicle ( dwClientID, pChar->m_dwCharID, pNetMsg->dwVehicleNum )`
- [L3335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3335) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L3335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3335) **if_statement** `if ( m_pDBMan )`
- [L3342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3342) **call_expression** `GetChar ( dwGaeaID )`
- [L3342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3342) **init_declarator** `pOwner = GetChar ( dwGaeaID )`
- [L3343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3343) **if_statement** `if ( !pOwner )`
- [L3343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3343) **return_statement** `return;`
- [L3343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3343) **unary_expression** `!pOwner`
- [L3345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3345) **call_expression** `pOwner->m_sVehicle.ASSIGN( *pNetMsg->pVehicle )`
- [L3346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3346) **assignment_expression** `pOwner->m_sVehicle.m_dwGUID = pNetMsg->dwVehicleNum`
- [L3347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3347) **call_expression** `CreateVehicle ( dwClientID, dwGaeaID, pNetMsg->dwVehicleNum )`
- [L3348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3348) **assignment_expression** `pOwner->m_bGetVehicleFromDB = false`
- [L3351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3351) **call_expression** `SAFE_DELETE ( pNetMsg->pVehicle )`


### GLGaeaServer::GetVehicleInfoFromDBError — [L3354–3374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3354-L3374)

`void GLGaeaServer::GetVehicleInfoFromDBError( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_VEHICLE_GET_FROMDB_ERROR* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3359) **call_expression** `GetChar ( dwGaeaID )`
- [L3359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3359) **init_declarator** `pOwner = GetChar ( dwGaeaID )`
- [L3360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3360) **if_statement** `if ( !pOwner )`
- [L3360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3360) **return_statement** `return;`
- [L3360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3360) **unary_expression** `!pOwner`
- [L3362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3362) **binary_expression** `pNetMsg->bTrade \|\| pNetMsg->bCardInfo`
- [L3362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3362) **binary_expression** `pNetMsg->bTrade \|\| pNetMsg->bCardInfo \|\| pNetMsg->bLMTItemCheck`
- [L3362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3362) **if_statement** `if ( pNetMsg->bTrade \|\| pNetMsg->bCardInfo \|\| pNetMsg->bLMTItemCheck )`
- [L3364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3364) **return_statement** `return;`
- [L3367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3367) **init_declarator** `& sItemCustom = pOwner->m_PutOnItems[SLOT_VEHICLE]`
- [L3368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3368) **assignment_expression** `sItemCustom.dwVehicleID = 0`
- [L3368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3368) **binary_expression** `sItemCustom.sNativeID != NATIVEID_NULL()`
- [L3368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3368) **call_expression** `NATIVEID_NULL()`
- [L3368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3368) **if_statement** `if ( sItemCustom.sNativeID != NATIVEID_NULL() )`
- [L3370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3370) **assignment_expression** `pOwner->m_bGetVehicleFromDB = false`
- [L3372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3372) **assignment_expression** `NetMsgFB.emFB = EMVEHICLE_GET_FB_NODATA`
- [L3373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3373) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`


### GLGaeaServer::SaveVehicle — [L3377–3430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3377-L3430)

`void GLGaeaServer::SaveVehicle( DWORD dwClientID, DWORD dwGaeaID, bool bLeaveFieldServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3380) **call_expression** `GetChar ( dwGaeaID )`
- [L3380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3380) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L3381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3381) **if_statement** `if ( !pChar )`
- [L3381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3381) **unary_expression** `!pChar`
- [L3383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3383) **call_expression** `GetConsoleMsg()`
- [L3383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3383) **call_expression** `GetConsoleMsg()->Write ( "<string>", dwClientID )`
- [L3384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3384) **return_statement** `return;`
- [L3387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3387) **init_declarator** `dwVehicleGUID = pChar->m_sVehicle.m_dwGUID`
- [L3388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3388) **init_declarator** `dwOwnerID = pChar->m_sVehicle.m_dwOwner`
- [L3390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3390) **call_expression** `pChar->m_sVehicle.IsActiveValue()`
- [L3390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3390) **if_statement** `if ( !pChar->m_sVehicle.IsActiveValue() )`
- [L3390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3390) **return_statement** `return;`
- [L3390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3390) **unary_expression** `!pChar->m_sVehicle.IsActiveValue()`
- [L3392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3392) **binary_expression** `dwOwnerID <= 0`
- [L3392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3392) **binary_expression** `dwVehicleGUID <= 0`
- [L3392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3392) **binary_expression** `dwVehicleGUID <= 0 \|\| dwOwnerID <= 0`
- [L3392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3392) **if_statement** `if ( dwVehicleGUID <= 0 \|\| dwOwnerID <= 0 )`
- [L3394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3394) **call_expression** `GetConsoleMsg()`
- [L3394–3395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3394-L3395) **call_expression** `GetConsoleMsg()->Write ( "<string>", pChar->m_PutOnItems[SLOT_VEHICLE].sNativeID,dwVehicleGUID,dwOwnerID, pChar->m_dwCharID )`
- [L3397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3397) **call_expression** `pChar->m_sVehicle.SetActiveValue( false )`
- [L3399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3399) **return_statement** `return;`
- [L3404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3404) **if_statement** `if ( pChar->m_bVehicle )`
- [L3406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3406) **call_expression** `pChar->ActiveVehicle( false, bLeaveFieldServer )`
- [L3410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3410) **init_declarator** `* pSaveDB = new CSetVehicleBattery( dwClientID, pChar->m_dwCharID, dwVehicleGUID, pChar->m_sVehicle.m_nFull )`
- [L3410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3410) **new_expression** `new CSetVehicleBattery( dwClientID, pChar->m_dwCharID, dwVehicleGUID, pChar->m_sVehicle.m_nFull )`
- [L3411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3411) **call_expression** `m_pDBMan->AddJob ( pSaveDB )`
- [L3411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3411) **if_statement** `if ( m_pDBMan )`
- [L3413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3413) **init_declarator** `* pSaveInven = new CSetVehicleInven ( dwClientID, pChar->m_dwCharID, dwVehicleGUID, &pChar->m_sVehicle )`
- [L3413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3413) **new_expression** `new CSetVehicleInven ( dwClientID, pChar->m_dwCharID, dwVehicleGUID, &pChar->m_sVehicle )`
- [L3414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3414) **call_expression** `m_pDBMan->AddJob ( pSaveInven )`
- [L3414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3414) **if_statement** `if ( m_pDBMan )`
- [L3417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3417) **init_declarator** `* pSaveColor = new CSetVehicleColor ( dwClientID, pChar->m_dwCharID, dwVehicleGUID, &pChar->m_sVehicle )`
- [L3417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3417) **new_expression** `new CSetVehicleColor ( dwClientID, pChar->m_dwCharID, dwVehicleGUID, &pChar->m_sVehicle )`
- [L3418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3418) **call_expression** `m_pDBMan->AddJob ( pSaveColor )`
- [L3418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3418) **if_statement** `if ( m_pDBMan )`
- [L3420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3420) **call_expression** `pChar->m_sVehicle.SetActiveValue( false )`
- [L3423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3423) **call_expression** `SENDTOCLIENT ( dwClientID, &NetFB )`
- [L3426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3426) **assignment_expression** `NetBRD.dwGaeaID = pChar->m_dwGaeaID`
- [L3427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3427) **call_expression** `pChar->SendMsgViewAround ( ( NET_MSG_GENERIC* )&NetBRD )`
- [L3427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3427) **cast_expression** `( NET_MSG_GENERIC* )&NetBRD`
- [L3429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3429) **return_statement** `return;`


### GLGaeaServer::GerberSecDetSpdHack — [L3432–3454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3432-L3454)

`void GLGaeaServer::GerberSecDetSpdHack ( DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3434) **call_expression** `GetChar ( dwGaeaID )`
- [L3434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3434) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L3435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3435) **if_statement** `if ( !pChar )`
- [L3435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3435) **return_statement** `return;`
- [L3435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3435) **unary_expression** `!pChar`
- [L3437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3437) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", pChar->m_dwCharID, pChar->m_szName )`
- [L3439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3439) **init_declarator** `strTextGen = "<string>"`
- [L3441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3441) **call_expression** `strTextGen.Format( "<string>", pChar->m_szName )`
- [L3442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3442) **call_expression** `NetMsgGen.SETTEXT ( strTextGen.GetString() )`
- [L3442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3442) **call_expression** `strTextGen.GetString()`
- [L3443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3443) **assignment_expression** `NetMsgGen.bNotify = true`
- [L3444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3444) **assignment_expression** `NetMsgGen.iColor = 5`
- [L3445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3445) **call_expression** `GLGaeaServer::GetInstance()`
- [L3445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3445) **call_expression** `GLGaeaServer::GetInstance().SENDTOALLCLIENT( &NetMsgGen )`
- [L3446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3446) **assignment_expression** `strTextGen = "<string>"`
- [L3448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3448) **call_expression** `GLITEMLMT::GetInstance()`
- [L3448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3448) **call_expression** `GLITEMLMT::GetInstance().ReqAction(pChar->m_dwCharID,EMLOGACT_CHEATER_BAN,ID_CHAR, 1,0,0,0,0)`
- [L3451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3451) **assignment_expression** `DropMsg.dwCHARID = pChar->m_dwCharID`
- [L3452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3452) **call_expression** `GLGaeaServer::GetInstance()`
- [L3452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3452) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT(dwClientID, &DropMsg)`
- [L3453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3453) **return_statement** `return;`


### GLGaeaServer::GetVehicleItemInfo — [L3455–3481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3455-L3481)

`void GLGaeaServer::GetVehicleItemInfo ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_VEHICLE_REQ_ITEM_INFO* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3457) **call_expression** `GetChar ( dwGaeaID )`
- [L3457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3457) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L3458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3458) **if_statement** `if ( !pChar )`
- [L3458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3458) **return_statement** `return;`
- [L3458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3458) **unary_expression** `!pChar`
- [L3461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3461) **binary_expression** `pNetMsg->dwVehicleID == 0`
- [L3461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3461) **if_statement** `if ( pNetMsg->dwVehicleID == 0 )`
- [L3461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3461) **return_statement** `return;`
- [L3464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3464) **if_statement** `if ( pNetMsg->bTrade )`
- [L3466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3466) **init_declarator** `pVehicleInfo = new GLVEHICLE ()`
- [L3466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3466) **new_expression** `new GLVEHICLE ()`
- [L3469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3469) **init_declarator** `* pDbAction = new CGetVehicle ( pVehicleInfo, pNetMsg->dwVehicleID, dwClientID, pChar->m_dwCharID, false, false, true )`
- [L3469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3469) **new_expression** `new CGetVehicle ( pVehicleInfo, pNetMsg->dwVehicleID, dwClientID, pChar->m_dwCharID, false, false, true )`
- [L3470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3470) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L3475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3475) **init_declarator** `pVehicleInfo = new GLVEHICLE ()`
- [L3475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3475) **new_expression** `new GLVEHICLE ()`
- [L3478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3478) **init_declarator** `* pDbAction = new CGetVehicle ( pVehicleInfo, pNetMsg->dwVehicleID, dwClientID, pChar->m_dwCharID, false, true )`
- [L3478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3478) **new_expression** `new CGetVehicle ( pVehicleInfo, pNetMsg->dwVehicleID, dwClientID, pChar->m_dwCharID, false, true )`
- [L3479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3479) **call_expression** `m_pDBMan->AddJob ( pDbAction )`


### GLGaeaServer::SetNonRebirth — [L3483–3489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3483-L3489)

`void GLGaeaServer::SetNonRebirth ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_NON_REBIRTH_REQ* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3485) **call_expression** `GetChar ( dwGaeaID )`
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3485) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3486) **if_statement** `if ( !pChar )`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3486) **return_statement** `return;`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3486) **unary_expression** `!pChar`
- [L3488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3488) **assignment_expression** `pChar->m_bNon_Rebirth = pNetMsg->bNon_Rebirth`


### GLGaeaServer::ReqQBoxEnable — [L3491–3504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3491-L3504)

`void GLGaeaServer::ReqQBoxEnable ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_QBOX_OPTION_REQ_FLD* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3495) **assignment_expression** `NetMsg.bQBoxEnable = pNetMsg->bQBoxEnable`
- [L3497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3497) **call_expression** `GetPartyMan()`
- [L3497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3497) **init_declarator** `& sPartyFieldMan = GetPartyMan()`
- [L3498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3498) **call_expression** `sPartyFieldMan.GetParty ( pNetMsg->dwPartyID )`
- [L3498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3498) **init_declarator** `*pParty = sPartyFieldMan.GetParty ( pNetMsg->dwPartyID )`
- [L3499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3499) **if_statement** `if ( pParty )`
- [L3501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3501) **assignment_expression** `pParty->m_bQBoxEnable = (bool)pNetMsg->bQBoxEnable`
- [L3501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3501) **cast_expression** `(bool)pNetMsg->bQBoxEnable`
- [L3502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3502) **call_expression** `sPartyFieldMan.SendMsgToMember ( pNetMsg->dwPartyID, (NET_MSG_GENERIC*) &NetMsg )`
- [L3502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3502) **cast_expression** `(NET_MSG_GENERIC*) &NetMsg`


### GLGaeaServer::SetPrivateStats — [L3507–3513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3507-L3513)

`void GLGaeaServer::SetPrivateStats ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_PRIVATE_STATS_REQ* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3509) **call_expression** `GetChar ( dwGaeaID )`
- [L3509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3509) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L3510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3510) **if_statement** `if ( !pChar )`
- [L3510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3510) **return_statement** `return;`
- [L3510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3510) **unary_expression** `!pChar`
- [L3512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3512) **assignment_expression** `pChar->m_bPrivateStats = pNetMsg->bPrivateStats`


### GLGaeaServer::SetDisTrade — [L3515–3521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3515-L3521)

`void GLGaeaServer::SetDisTrade ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_DISTRADE_REQ* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3517) **call_expression** `GetChar ( dwGaeaID )`
- [L3517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3517) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L3518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3518) **if_statement** `if ( !pChar )`
- [L3518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3518) **return_statement** `return;`
- [L3518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3518) **unary_expression** `!pChar`
- [L3520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3520) **assignment_expression** `pChar->m_bDisTrade = pNetMsg->bDisTrade`


### GLGaeaServer::InsertSearchShop — [L3523–3526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3523-L3526)

`void GLGaeaServer::InsertSearchShop( DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3525) **call_expression** `m_listSearchShop.push_back( dwGaeaID )`


### GLGaeaServer::EraseSearchShop — [L3528–3539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3528-L3539)

`void GLGaeaServer::EraseSearchShop( DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3530) **call_expression** `m_listSearchShop.begin()`
- [L3530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3530) **init_declarator** `iter = m_listSearchShop.begin()`
- [L3531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3531) **binary_expression** `iter != m_listSearchShop.end()`
- [L3531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3531) **call_expression** `m_listSearchShop.end()`
- [L3531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3531) **for_statement** `for( ; iter != m_listSearchShop.end(); ++iter )`
- [L3531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3531) **update_expression** `++iter`
- [L3533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3533) **binary_expression** `*iter == dwGaeaID`
- [L3533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3533) **if_statement** `if( *iter == dwGaeaID )`
- [L3535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3535) **call_expression** `m_listSearchShop.erase(iter)`
- [L3536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3536) **return_statement** `return;`


### GLGaeaServer::FindSearchShop — [L3541–3552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3541-L3552)

`bool GLGaeaServer::FindSearchShop( DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3543) **call_expression** `m_listSearchShop.begin()`
- [L3543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3543) **init_declarator** `iter = m_listSearchShop.begin()`
- [L3544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3544) **binary_expression** `iter != m_listSearchShop.end()`
- [L3544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3544) **call_expression** `m_listSearchShop.end()`
- [L3544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3544) **for_statement** `for( ; iter != m_listSearchShop.end(); ++iter )`
- [L3544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3544) **update_expression** `++iter`
- [L3546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3546) **binary_expression** `*iter == dwGaeaID`
- [L3546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3546) **if_statement** `if( *iter == dwGaeaID )`
- [L3548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3548) **return_statement** `return TRUE;`
- [L3551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3551) **return_statement** `return FALSE;`


### GLGaeaServer::ReqSearchShopItem — [L3555–3618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3555-L3618)

`BOOL GLGaeaServer::ReqSearchShopItem ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNETPC_PMARKET_SEARCH_ITEM* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3557) **call_expression** `m_listSearchShop.begin()`
- [L3557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3557) **init_declarator** `iter = m_listSearchShop.begin()`
- [L3558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3558) **call_expression** `m_listSearchShop.end()`
- [L3558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3558) **init_declarator** `iter_end = m_listSearchShop.end()`
- [L3563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3563) **call_expression** `GetChar ( dwGaeaID )`
- [L3563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3563) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3564) **binary_expression** `pMyChar == NULL`
- [L3564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3564) **if_statement** `if( pMyChar == NULL )`
- [L3564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3564) **return_statement** `return TRUE;`
- [L3566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3566) **call_expression** `pMyChar->m_vecSearchResult.clear()`
- [L3568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3568) **binary_expression** `pNetMsg->sSearchData.dwReqCharClass != 0`
- [L3568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3568) **binary_expression** `pNetMsg->sSearchData.dwReqCharClass != 0 && pNetMsg->sSearchData.dwSuitType != 0`
- [L3568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3568) **binary_expression** `pNetMsg->sSearchData.dwSuitType != 0`
- [L3568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3568) **if_statement** `if( pNetMsg->sSearchData.dwReqCharClass != 0 && pNetMsg->sSearchData.dwSuitType != 0 && pNetMsg->sSearchData.wReqLevel != 0 && !pNetMsg->sSearchData.sReqStats.IsZERO() && strlen(pNetMsg->sSearchData.szItemName) == 0 )`
- [L3568–3569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3568-L3569) **binary_expression** `pNetMsg->sSearchData.dwReqCharClass != 0 && pNetMsg->sSearchData.dwSuitType != 0 && pNetMsg->sSearchData.wReqLevel != 0`
- [L3568–3569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3568-L3569) **binary_expression** `pNetMsg->sSearchData.dwReqCharClass != 0 && pNetMsg->sSearchData.dwSuitType != 0 && pNetMsg->sSearchData.wReqLevel != 0 && !pNetMsg->sSearchData.sReqStats.IsZERO()`
- [L3568–3570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3568-L3570) **binary_expression** `pNetMsg->sSearchData.dwReqCharClass != 0 && pNetMsg->sSearchData.dwSuitType != 0 && pNetMsg->sSearchData.wReqLevel != 0 && !pNetMsg->sSearchData.sReqStats.IsZERO() && strlen(pNetMsg->sSearchData.szItemName) == 0`
- [L3569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3569) **binary_expression** `pNetMsg->sSearchData.wReqLevel != 0`
- [L3569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3569) **call_expression** `pNetMsg->sSearchData.sReqStats.IsZERO()`
- [L3569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3569) **unary_expression** `!pNetMsg->sSearchData.sReqStats.IsZERO()`
- [L3570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3570) **binary_expression** `strlen(pNetMsg->sSearchData.szItemName) == 0`
- [L3570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3570) **call_expression** `strlen(pNetMsg->sSearchData.szItemName)`
- [L3572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3572) **call_expression** `SENDTOCLIENT ( dwClientID, &NetResultMsg )`
- [L3573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3573) **return_statement** `return TRUE;`
- [L3578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3578) **binary_expression** `iter != iter_end`
- [L3578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3578) **for_statement** `for( ; iter != iter_end; )`
- [L3580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3580) **assignment_expression** `iter_cur = iter++`
- [L3580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3580) **update_expression** `iter++`
- [L3581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3581) **call_expression** `GetChar ( *iter_cur )`
- [L3581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3581) **init_declarator** `pChar = GetChar ( *iter_cur )`
- [L3582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3582) **binary_expression** `pChar == NULL`
- [L3582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3582) **binary_expression** `pChar == NULL \|\| pChar->m_sPMarket.IsOpen() == FALSE`
- [L3582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3582) **binary_expression** `pChar == NULL \|\| pChar->m_sPMarket.IsOpen() == FALSE \|\| pChar->m_sMapID.wMainID != 22`
- [L3582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3582) **binary_expression** `pChar == NULL \|\| pChar->m_sPMarket.IsOpen() == FALSE \|\| pChar->m_sMapID.wMainID != 22 \|\| pChar->m_sMapID.wSubID != 0`
- [L3582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3582) **binary_expression** `pChar->m_sMapID.wMainID != 22`
- [L3582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3582) **binary_expression** `pChar->m_sMapID.wSubID != 0`
- [L3582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3582) **binary_expression** `pChar->m_sPMarket.IsOpen() == FALSE`
- [L3582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3582) **call_expression** `pChar->m_sPMarket.IsOpen()`
- [L3582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3582) **if_statement** `if( pChar == NULL \|\| pChar->m_sPMarket.IsOpen() == FALSE \|\| pChar->m_sMapID.wMainID != 22 \|\| pChar->m_sMapID.wSubID != 0 )`
- [L3584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3584) **call_expression** `m_listSearchShop.erase( iter_cur )`
- [L3585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3585) **continue_statement** `continue;`
- [L3589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3589) **assignment_expression** `vecFindResult = pChar->m_sPMarket.FindItem( pNetMsg->sSearchData )`
- [L3589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3589) **call_expression** `pChar->m_sPMarket.FindItem( pNetMsg->sSearchData )`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3591) **binary_expression** `vecFindResult.size() == 0`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3591) **call_expression** `vecFindResult.size()`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3591) **continue_statement** `continue;`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3591) **if_statement** `if( vecFindResult.size() == 0 )`
- [L3593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3593) **assignment_expression** `i = 0`
- [L3593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3593) **binary_expression** `i < vecFindResult.size()`
- [L3593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3593) **call_expression** `vecFindResult.size()`
- [L3593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3593) **for_statement** `for( i = 0; i < vecFindResult.size(); i++ )`
- [L3593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3593) **update_expression** `i++`
- [L3596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3596) **assignment_expression** `searchResult.vShopPos = pChar->m_vPos`
- [L3597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3597) **call_expression** `StringCbCopy( searchResult.szShopName, MAP_NAME_LENGTH, pChar->m_sPMarket.GetTitle().c_str() )`
- [L3597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3597) **call_expression** `pChar->m_sPMarket.GetTitle()`
- [L3597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3597) **call_expression** `pChar->m_sPMarket.GetTitle().c_str()`
- [L3598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3598) **assignment_expression** `searchResult.nSearchItemID = vecFindResult[i].sSaleItemID`
- [L3599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3599) **assignment_expression** `searchResult.llPRICE = vecFindResult[i].llPRICE`
- [L3600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3600) **call_expression** `pMyChar->m_vecSearchResult.push_back( searchResult )`
- [L3605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3605) **assignment_expression** `i = 0`
- [L3605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3605) **binary_expression** `i < pMyChar->m_vecSearchResult.size()`
- [L3605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3605) **call_expression** `pMyChar->m_vecSearchResult.size()`
- [L3605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3605) **for_statement** `for( i = 0; i < pMyChar->m_vecSearchResult.size(); i++ )`
- [L3605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3605) **update_expression** `i++`
- [L3607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3607) **binary_expression** `i >= MAX_SEARCH_RESULT`
- [L3607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3607) **break_statement** `break;`
- [L3607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3607) **if_statement** `if( i >= MAX_SEARCH_RESULT )`
- [L3608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3608) **assignment_expression** `NetResultMsg.sSearchResult[i] = pMyChar->m_vecSearchResult[i]`
- [L3612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3612) **assignment_expression** `NetResultMsg.dwSearchNum = pMyChar->m_vecSearchResult.size()`
- [L3612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3612) **call_expression** `pMyChar->m_vecSearchResult.size()`
- [L3613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3613) **assignment_expression** `NetResultMsg.dwPageNum = 0`
- [L3615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3615) **call_expression** `SENDTOCLIENT ( dwClientID, &NetResultMsg )`
- [L3617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3617) **return_statement** `return TRUE;`


### GLGaeaServer::ReqSearchResultShopItem — [L3620–3646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3620-L3646)

`BOOL GLGaeaServer::ReqSearchResultShopItem ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNETPC_PMARKET_SEARCH_ITEM_RESULT_REQ* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3622) **return_statement** `return TRUE;`
- [L3623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3623) **call_expression** `GetChar ( dwGaeaID )`
- [L3623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3623) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3624) **binary_expression** `pMyChar == NULL`
- [L3624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3624) **if_statement** `if( pMyChar == NULL )`
- [L3624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3624) **return_statement** `return TRUE;`
- [L3625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3625) **binary_expression** `pMyChar->m_vecSearchResult.size() == 0`
- [L3625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3625) **call_expression** `pMyChar->m_vecSearchResult.size()`
- [L3625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3625) **if_statement** `if( pMyChar->m_vecSearchResult.size() == 0 )`
- [L3625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3625) **return_statement** `return TRUE;`
- [L3630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3630) **binary_expression** `pNetMsg->dwPageNum * MAX_SEARCH_RESULT`
- [L3630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3630) **init_declarator** `resultNum = pNetMsg->dwPageNum * MAX_SEARCH_RESULT`
- [L3631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3631) **binary_expression** `pMyChar->m_vecSearchResult.size() - (pNetMsg->dwPageNum * MAX_SEARCH_RESULT)`
- [L3631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3631) **binary_expression** `pNetMsg->dwPageNum * MAX_SEARCH_RESULT`
- [L3631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3631) **call_expression** `pMyChar->m_vecSearchResult.size()`
- [L3631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3631) **init_declarator** `iMaxCount = pMyChar->m_vecSearchResult.size() - (pNetMsg->dwPageNum * MAX_SEARCH_RESULT)`
- [L3632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3632) **assignment_expression** `iMaxCount = MAX_SEARCH_RESULT`
- [L3632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3632) **binary_expression** `iMaxCount > MAX_SEARCH_RESULT`
- [L3632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3632) **if_statement** `if( iMaxCount > MAX_SEARCH_RESULT )`
- [L3634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3634) **assignment_expression** `i = 0`
- [L3634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3634) **binary_expression** `i < iMaxCount`
- [L3634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3634) **for_statement** `for( i = 0; i < iMaxCount; i++ )`
- [L3634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3634) **update_expression** `i++`
- [L3636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3636) **assignment_expression** `NetResultMsg.sSearchResult[i] = pMyChar->m_vecSearchResult[resultNum]`
- [L3637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3637) **update_expression** `resultNum++`
- [L3640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3640) **assignment_expression** `NetResultMsg.dwSearchNum = pMyChar->m_vecSearchResult.size()`
- [L3640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3640) **call_expression** `pMyChar->m_vecSearchResult.size()`
- [L3641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3641) **assignment_expression** `NetResultMsg.dwPageNum = pNetMsg->dwPageNum`
- [L3643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3643) **call_expression** `SENDTOCLIENT ( dwClientID, &NetResultMsg )`
- [L3645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3645) **return_statement** `return TRUE;`


### GLGaeaServer::SaveClubBattle — [L3650–3686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3650-L3686)

`BOOL GLGaeaServer::SaveClubBattle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3652) **call_expression** `EnterCriticalSection(&m_CSPCLock)`
- [L3654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3654) **call_expression** `m_cClubMan.m_mapCLUB.begin()`
- [L3654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3654) **init_declarator** `pos = m_cClubMan.m_mapCLUB.begin()`
- [L3655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3655) **call_expression** `m_cClubMan.m_mapCLUB.end()`
- [L3655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3655) **init_declarator** `end = m_cClubMan.m_mapCLUB.end()`
- [L3657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3657) **binary_expression** `pos!=end`
- [L3657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3657) **for_statement** `for ( ; pos!=end; ++pos )`
- [L3657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3657) **update_expression** `++pos`
- [L3659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3659) **init_declarator** `&cCLUB = (*pos).second`
- [L3661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3661) **binary_expression** `cCLUB.GetBattleNum() > 0`
- [L3661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3661) **call_expression** `cCLUB.GetBattleNum()`
- [L3661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3661) **if_statement** `if ( cCLUB.GetBattleNum() > 0 )`
- [L3663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3663) **call_expression** `cCLUB.m_mapBattle.begin()`
- [L3663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3663) **init_declarator** `pos = cCLUB.m_mapBattle.begin()`
- [L3664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3664) **call_expression** `cCLUB.m_mapBattle.end()`
- [L3664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3664) **init_declarator** `end = cCLUB.m_mapBattle.end()`
- [L3665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3665) **binary_expression** `pos!=end`
- [L3665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3665) **for_statement** `for ( ; pos!=end; ++pos )`
- [L3665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3665) **update_expression** `++pos`
- [L3667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3667) **init_declarator** `&sClubBattle = (*pos).second`
- [L3670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3670) **binary_expression** `cCLUB.m_dwID != cCLUB.m_dwAlliance`
- [L3670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3670) **binary_expression** `sClubBattle.m_bAlliance && cCLUB.m_dwID != cCLUB.m_dwAlliance`
- [L3670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3670) **if_statement** `if ( sClubBattle.m_bAlliance && cCLUB.m_dwID != cCLUB.m_dwAlliance )`
- [L3671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3671) **continue_statement** `continue;`
- [L3674–3677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3674-L3677) **init_declarator** `*pDbAction = new CSaveClubBattle ( cCLUB.m_dwID, sClubBattle.m_dwCLUBID, sClubBattle.m_wKillPointDB + sClubBattle.m_wKillPointTemp, sClubBattle.m_wDeathPointDB + sClubBattle.m_wDeathPointTemp )`
- [L3674–3677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3674-L3677) **new_expression** `new CSaveClubBattle ( cCLUB.m_dwID, sClubBattle.m_dwCLUBID, sClubBattle.m_wKillPointDB + sClubBattle.m_wKillPointTemp, sClubBattle.m_wDeathPointDB + sClubBattle.m_wDeathPointTemp )`
- [L3676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3676) **binary_expression** `sClubBattle.m_wKillPointDB + sClubBattle.m_wKillPointTemp`
- [L3677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3677) **binary_expression** `sClubBattle.m_wDeathPointDB + sClubBattle.m_wDeathPointTemp`
- [L3678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3678) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L3683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3683) **call_expression** `LeaveCriticalSection(&m_CSPCLock)`
- [L3685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3685) **return_statement** `return TRUE;`


### GLGaeaServer::ClearReserveDropOutSummon — [L3688–3700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3688-L3700)

`void GLGaeaServer::ClearReserveDropOutSummon ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3690) **binary_expression** `m_reqDropOutSummon.size() == 0`
- [L3690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3690) **call_expression** `m_reqDropOutSummon.size()`
- [L3690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3690) **if_statement** `if( m_reqDropOutSummon.size() == 0 )`
- [L3690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3690) **return_statement** `return;`
- [L3692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3692) **call_expression** `m_reqDropOutSummon.begin()`
- [L3692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3692) **init_declarator** `iter = m_reqDropOutSummon.begin()`
- [L3693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3693) **binary_expression** `iter != m_reqDropOutSummon.end()`
- [L3693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3693) **call_expression** `m_reqDropOutSummon.end()`
- [L3693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3693) **for_statement** `for ( ; iter != m_reqDropOutSummon.end(); ++iter )`
- [L3693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3693) **update_expression** `++iter`
- [L3695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3695) **init_declarator** `dwguID = *(iter)`
- [L3696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3696) **call_expression** `DropOutSummon ( dwguID )`
- [L3699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3699) **call_expression** `m_reqDropOutSummon.clear()`


### GLGaeaServer::NEW_SUMMON — [L3702–3712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3702-L3712)

`PGLSUMMONFIELD GLGaeaServer::NEW_SUMMON ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3705) **call_expression** `EnterCriticalSection(&m_CSPCLock)`
- [L3707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3707) **call_expression** `m_poolSummon.New()`
- [L3707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3707) **init_declarator** `* returnSummon = m_poolSummon.New()`
- [L3709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3709) **call_expression** `LeaveCriticalSection(&m_CSPCLock)`
- [L3711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3711) **return_statement** `return returnSummon;`


### GLGaeaServer::RELEASE_SUMMON — [L3714–3725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3714-L3725)

`void GLGaeaServer::RELEASE_SUMMON ( PGLSUMMONFIELD pSummon )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3716) **binary_expression** `pSummon && "<string>"`
- [L3716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3716) **call_expression** `GASSERT ( pSummon && "<string>" )`
- [L3717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3717) **if_statement** `if ( !pSummon )`
- [L3717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3717) **return_statement** `return;`
- [L3717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3717) **unary_expression** `!pSummon`
- [L3719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3719) **call_expression** `EnterCriticalSection(&m_CSPCLock)`
- [L3721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3721) **call_expression** `pSummon->CleanUp ()`
- [L3722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3722) **call_expression** `m_poolSummon.ReleaseNonInit ( pSummon )`
- [L3724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3724) **call_expression** `LeaveCriticalSection(&m_CSPCLock)`


### GLGaeaServer::DelPlayHostileClubBattle — [L3727–3749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3727-L3749)

`void GLGaeaServer::DelPlayHostileClubBattle( DWORD dwClub_P, DWORD dwClub_S )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3729) **call_expression** `m_cClubMan.GetClub ( dwClub_P )`
- [L3729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3729) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( dwClub_P )`
- [L3730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3730) **if_statement** `if ( !pCLUB )`
- [L3730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3730) **return_statement** `return;`
- [L3730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3730) **unary_expression** `!pCLUB`
- [L3732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3732) **call_expression** `pCLUB->m_mapMembers.begin()`
- [L3732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3732) **init_declarator** `pos = pCLUB->m_mapMembers.begin()`
- [L3733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3733) **call_expression** `pCLUB->m_mapMembers.end()`
- [L3733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3733) **init_declarator** `end = pCLUB->m_mapMembers.end()`
- [L3735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3735) **init_declarator** `pCHAR = NULL`
- [L3736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3736) **binary_expression** `pos!=end`
- [L3736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3736) **for_statement** `for ( ; pos!=end; ++pos )`
- [L3736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3736) **update_expression** `++pos`
- [L3738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3738) **assignment_expression** `pCHAR = GetCharID ( (*pos).first )`
- [L3738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3738) **call_expression** `GetCharID ( (*pos).first )`
- [L3739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3739) **if_statement** `if ( !pCHAR )`
- [L3739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3739) **unary_expression** `!pCHAR`
- [L3741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3741) **continue_statement** `continue;`
- [L3745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3745) **call_expression** `pCHAR->DelPlayHostileClub( dwClub_S )`
- [L3748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3748) **return_statement** `return;`


### GLGaeaServer::DelPlayHostileAllianceBattle — [L3751–3779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3751-L3779)

`void GLGaeaServer::DelPlayHostileAllianceBattle( DWORD dwClub_P, DWORD dwClub_S )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3753) **call_expression** `m_cClubMan.GetClub ( dwClub_P )`
- [L3753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3753) **init_declarator** `*pCLUB_P = m_cClubMan.GetClub ( dwClub_P )`
- [L3754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3754) **if_statement** `if ( !pCLUB_P )`
- [L3754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3754) **return_statement** `return;`
- [L3754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3754) **unary_expression** `!pCLUB_P`
- [L3756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3756) **call_expression** `m_cClubMan.GetClub ( dwClub_S )`
- [L3756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3756) **init_declarator** `*pCLUB_S = m_cClubMan.GetClub ( dwClub_S )`
- [L3757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3757) **if_statement** `if ( !pCLUB_S )`
- [L3757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3757) **return_statement** `return;`
- [L3757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3757) **unary_expression** `!pCLUB_S`
- [L3760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3760) **call_expression** `pCLUB_P->m_setAlliance.begin()`
- [L3760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3760) **init_declarator** `pos = pCLUB_P->m_setAlliance.begin()`
- [L3761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3761) **call_expression** `pCLUB_P->m_setAlliance.end()`
- [L3761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3761) **init_declarator** `end = pCLUB_P->m_setAlliance.end()`
- [L3762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3762) **binary_expression** `pos!=end`
- [L3762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3762) **for_statement** `for ( ; pos!=end; ++pos )`
- [L3762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3762) **update_expression** `++pos`
- [L3764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3764) **init_declarator** `&sALLIANCE_A = *pos`
- [L3765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3765) **call_expression** `GetClubMan()`
- [L3765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3765) **call_expression** `GetClubMan().GetClub ( sALLIANCE_A.m_dwID )`
- [L3765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3765) **init_declarator** `*pCLUB_A = GetClubMan().GetClub ( sALLIANCE_A.m_dwID )`
- [L3766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3766) **continue_statement** `continue;`
- [L3766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3766) **if_statement** `if ( !pCLUB_A )`
- [L3766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3766) **unary_expression** `!pCLUB_A`
- [L3768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3768) **call_expression** `pCLUB_S->m_setAlliance.begin()`
- [L3768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3768) **init_declarator** `posTar = pCLUB_S->m_setAlliance.begin()`
- [L3769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3769) **call_expression** `pCLUB_S->m_setAlliance.end()`
- [L3769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3769) **init_declarator** `endTar = pCLUB_S->m_setAlliance.end()`
- [L3770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3770) **binary_expression** `posTar!=endTar`
- [L3770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3770) **for_statement** `for ( ; posTar!=endTar; ++posTar )`
- [L3770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3770) **update_expression** `++posTar`
- [L3772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3772) **init_declarator** `&sALLIANCE_B = *pos`
- [L3773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3773) **call_expression** `GetClubMan()`
- [L3773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3773) **call_expression** `GetClubMan().GetClub ( sALLIANCE_B.m_dwID )`
- [L3773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3773) **init_declarator** `*pCLUB_B = GetClubMan().GetClub ( sALLIANCE_B.m_dwID )`
- [L3774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3774) **continue_statement** `continue;`
- [L3774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3774) **if_statement** `if ( !pCLUB_B )`
- [L3774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3774) **unary_expression** `!pCLUB_B`
- [L3776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3776) **call_expression** `DelPlayHostileClubBattle ( pCLUB_A->m_dwID, pCLUB_B->m_dwID )`


### GLGaeaServer::CreateSummon — [L3782–3993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3782-L3993)

`PGLSUMMONFIELD GLGaeaServer::CreateSummon ( SUMMON_DATA_SKILL sdata, DWORD dwOwnerGaeaId )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3784) **call_expression** `IsReserveServerStop ()`
- [L3784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3784) **if_statement** `if ( IsReserveServerStop () )`
- [L3784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3784) **return_statement** `return NULL;`
- [L3786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3786) **call_expression** `GetChar ( dwOwnerGaeaId )`
- [L3786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3786) **init_declarator** `psummon_owner = GetChar ( dwOwnerGaeaId )`
- [L3787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3787) **if_statement** `if ( !psummon_owner )`
- [L3787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3787) **return_statement** `return NULL;`
- [L3787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3787) **unary_expression** `!psummon_owner`
- [L3791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3791) **if_statement** `if ( psummon_owner->m_bVehicle )`
- [L3793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3793) **assignment_expression** `NetMsgFB.emFB = EMUSE_SUMMON_FB_FAIL_VEHICLE`
- [L3794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3794) **call_expression** `SENDTOCLIENT ( psummon_owner->m_dwClientID, &NetMsgFB )`
- [L3795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3795) **return_statement** `return NULL;`
- [L3798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3798) **call_expression** `GLCrowDataMan::GetInstance()`
- [L3798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3798) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( sdata.sidCrow )`
- [L3798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3798) **init_declarator** `psummon_crow_data = GLCrowDataMan::GetInstance().GetCrowData ( sdata.sidCrow )`
- [L3799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3799) **if_statement** `if ( !psummon_crow_data )`
- [L3799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3799) **unary_expression** `!psummon_crow_data`
- [L3801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3801) **assignment_expression** `NetMsgFB.emFB = EMUSE_SUMMON_FB_FAIL_NODATA`
- [L3802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3802) **call_expression** `SENDTOCLIENT ( psummon_owner->m_dwClientID, &NetMsgFB )`
- [L3803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3803) **return_statement** `return NULL;`
- [L3806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3806) **call_expression** `GLSkillMan::GetInstance()`
- [L3806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3806) **call_expression** `GLSkillMan::GetInstance().GetData( sdata.sidSkill )`
- [L3806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3806) **init_declarator** `psummon_skill_data = GLSkillMan::GetInstance().GetData( sdata.sidSkill )`
- [L3807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3807) **if_statement** `if ( !psummon_skill_data )`
- [L3807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3807) **unary_expression** `!psummon_skill_data`
- [L3809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3809) **assignment_expression** `NetMsgFB.emFB = EMUSE_SUMMON_FB_FAIL_NODATA`
- [L3810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3810) **call_expression** `SENDTOCLIENT ( psummon_owner->m_dwClientID, &NetMsgFB )`
- [L3811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3811) **return_statement** `return NULL;`
- [L3814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3814) **call_expression** `GLCONST_SUMMON::GetSummonData ( psummon_crow_data->m_emSummonType )`
- [L3814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3814) **init_declarator** `psummon_base_data = GLCONST_SUMMON::GetSummonData ( psummon_crow_data->m_emSummonType )`
- [L3815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3815) **if_statement** `if ( !psummon_base_data )`
- [L3815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3815) **unary_expression** `!psummon_base_data`
- [L3817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3817) **assignment_expression** `NetMsgFB.emFB = EMUSE_SUMMON_FB_FAIL_NODATA`
- [L3818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3818) **call_expression** `SENDTOCLIENT ( psummon_owner->m_dwClientID, &NetMsgFB )`
- [L3819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3819) **return_statement** `return NULL;`
- [L3822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3822) **call_expression** `psummon_owner->GetFreeSummon()`
- [L3822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3822) **init_declarator** `wNewIndex = psummon_owner->GetFreeSummon()`
- [L3823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3823) **binary_expression** `wNewIndex >= SKILL_SUMMON_MAX_CLIENT_NUM`
- [L3823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3823) **if_statement** `if ( wNewIndex >= SKILL_SUMMON_MAX_CLIENT_NUM )`
- [L3825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3825) **assignment_expression** `NetMsgFB.emFB = EMUSE_SUMMON_FB_FAIL_MAX`
- [L3826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3826) **call_expression** `SENDTOCLIENT ( psummon_owner->m_dwClientID, &NetMsgFB )`
- [L3827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3827) **return_statement** `return NULL;`
- [L3831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3831) **assignment_expression** `sdata.fLife += (float)psummon_owner->m_nSummonTime`
- [L3831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3831) **cast_expression** `(float)psummon_owner->m_nSummonTime`
- [L3832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3832) **assignment_expression** `sdata.fLife += (float)psummon_owner->m_sSUM_PASSIVE.m_nSummonTime`
- [L3832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3832) **cast_expression** `(float)psummon_owner->m_sSUM_PASSIVE.m_nSummonTime`
- [L3834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3834) **init_declarator** `bMaxedSkill = FALSE`
- [L3835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3835) **init_declarator** `bMaxedType = FALSE`
- [L3837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3837) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L3837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3837) **for_statement** `for( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L3837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3837) **init_declarator** `i=0`
- [L3837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3837) **update_expression** `++i`
- [L3839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3839) **init_declarator** `nSummonActiveType = 0`
- [L3840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3840) **init_declarator** `nSummonActiveSkill = 0`
- [L3842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3842) **call_expression** `GLGaeaServer::GetInstance()`
- [L3842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3842) **call_expression** `GLGaeaServer::GetInstance().GetSummon( psummon_owner->m_dwSummonGUID_FLD[i] )`
- [L3842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3842) **init_declarator** `psummon_active = GLGaeaServer::GetInstance().GetSummon( psummon_owner->m_dwSummonGUID_FLD[i] )`
- [L3843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3843) **continue_statement** `continue;`
- [L3843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3843) **if_statement** `if ( !psummon_active )`
- [L3843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3843) **unary_expression** `!psummon_active`
- [L3844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3844) **call_expression** `psummon_active->IsACTION( GLAT_FALLING )`
- [L3844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3844) **continue_statement** `continue;`
- [L3844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3844) **if_statement** `if ( psummon_active->IsACTION( GLAT_FALLING ) )`
- [L3845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3845) **call_expression** `psummon_active->IsACTION( GLAT_DIE )`
- [L3845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3845) **continue_statement** `continue;`
- [L3845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3845) **if_statement** `if ( psummon_active->IsACTION( GLAT_DIE ) )`
- [L3847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3847) **binary_expression** `psummon_crow_data->m_emSummonType == psummon_active->m_emTYPE`
- [L3847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3847) **if_statement** `if ( psummon_crow_data->m_emSummonType == psummon_active->m_emTYPE )`
- [L3847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3847) **update_expression** `nSummonActiveType ++`
- [L3848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3848) **binary_expression** `sdata.sidSkill == psummon_active->m_Summon.sidSkill`
- [L3848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3848) **if_statement** `if ( sdata.sidSkill == psummon_active->m_Summon.sidSkill )`
- [L3848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3848) **update_expression** `nSummonActiveSkill ++`
- [L3850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3850) **assignment_expression** `bMaxedType = TRUE`
- [L3850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3850) **binary_expression** `nSummonActiveType >= GLCONST_SUMMON::GetMaxSummon( psummon_crow_data->m_emSummonType )`
- [L3850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3850) **call_expression** `GLCONST_SUMMON::GetMaxSummon( psummon_crow_data->m_emSummonType )`
- [L3850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3850) **if_statement** `if ( nSummonActiveType >= GLCONST_SUMMON::GetMaxSummon( psummon_crow_data->m_emSummonType ) )`
- [L3851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3851) **assignment_expression** `bMaxedSkill = TRUE`
- [L3851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3851) **binary_expression** `nSummonActiveSkill >= sdata.wMaxSummon`
- [L3851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3851) **if_statement** `if ( nSummonActiveSkill >= sdata.wMaxSummon )`
- [L3854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3854) **if_statement** `if ( bMaxedType )`
- [L3856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3856) **init_declarator** `wReplaceIndex = SKILL_SUMMON_MAX_CLIENT_NUM`
- [L3857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3857) **init_declarator** `fRemainTime = 0.0f`
- [L3858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3858) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L3858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3858) **for_statement** `for( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L3858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3858) **init_declarator** `i=0`
- [L3858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3858) **update_expression** `++i`
- [L3860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3860) **call_expression** `GLGaeaServer::GetInstance()`
- [L3860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3860) **call_expression** `GLGaeaServer::GetInstance().GetSummon( psummon_owner->m_dwSummonGUID_FLD[i] )`
- [L3860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3860) **init_declarator** `psummon_active = GLGaeaServer::GetInstance().GetSummon( psummon_owner->m_dwSummonGUID_FLD[i] )`
- [L3861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3861) **continue_statement** `continue;`
- [L3861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3861) **if_statement** `if ( !psummon_active )`
- [L3861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3861) **unary_expression** `!psummon_active`
- [L3862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3862) **call_expression** `psummon_active->IsSTATE( EM_SUMMONACT_WAITING )`
- [L3862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3862) **continue_statement** `continue;`
- [L3862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3862) **if_statement** `if ( psummon_active->IsSTATE( EM_SUMMONACT_WAITING ) )`
- [L3863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3863) **binary_expression** `psummon_active->m_emTYPE != psummon_crow_data->m_emSummonType`
- [L3863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3863) **continue_statement** `continue;`
- [L3863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3863) **if_statement** `if ( psummon_active->m_emTYPE != psummon_crow_data->m_emSummonType )`
- [L3865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3865) **binary_expression** `psummon_active->m_fSummonLife > fRemainTime`
- [L3865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3865) **if_statement** `if ( psummon_active->m_fSummonLife > fRemainTime )`
- [L3867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3867) **assignment_expression** `wReplaceIndex = i`
- [L3868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3868) **assignment_expression** `fRemainTime = psummon_active->m_fSummonLife`
- [L3872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3872) **binary_expression** `wReplaceIndex != SKILL_SUMMON_MAX_CLIENT_NUM`
- [L3872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3872) **if_statement** `if ( wReplaceIndex != SKILL_SUMMON_MAX_CLIENT_NUM )`
- [L3874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3874) **call_expression** `GLGaeaServer::GetInstance()`
- [L3874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3874) **call_expression** `GLGaeaServer::GetInstance().GetSummon( psummon_owner->m_dwSummonGUID_FLD[wReplaceIndex] )`
- [L3874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3874) **init_declarator** `psummon_active = GLGaeaServer::GetInstance().GetSummon( psummon_owner->m_dwSummonGUID_FLD[wReplaceIndex] )`
- [L3875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3875) **assignment_expression** `psummon_active->m_fSummonLife = psummon_active->m_Summon.fLife`
- [L3875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3875) **if_statement** `if ( psummon_active )`
- [L3876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3876) **assignment_expression** `bMaxedType = FALSE`
- [L3880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3880) **if_statement** `if ( bMaxedSkill )`
- [L3882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3882) **init_declarator** `wReplaceIndex = SKILL_SUMMON_MAX_CLIENT_NUM`
- [L3883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3883) **init_declarator** `fRemainTime = 0.0f`
- [L3884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3884) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L3884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3884) **for_statement** `for( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L3884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3884) **init_declarator** `i=0`
- [L3884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3884) **update_expression** `++i`
- [L3886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3886) **call_expression** `GLGaeaServer::GetInstance()`
- [L3886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3886) **call_expression** `GLGaeaServer::GetInstance().GetSummon( psummon_owner->m_dwSummonGUID_FLD[i] )`
- [L3886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3886) **init_declarator** `psummon_active = GLGaeaServer::GetInstance().GetSummon( psummon_owner->m_dwSummonGUID_FLD[i] )`
- [L3887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3887) **continue_statement** `continue;`
- [L3887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3887) **if_statement** `if ( !psummon_active )`
- [L3887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3887) **unary_expression** `!psummon_active`
- [L3888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3888) **call_expression** `psummon_active->IsSTATE( EM_SUMMONACT_WAITING )`
- [L3888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3888) **continue_statement** `continue;`
- [L3888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3888) **if_statement** `if ( psummon_active->IsSTATE( EM_SUMMONACT_WAITING ) )`
- [L3889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3889) **binary_expression** `psummon_active->m_Summon.sidSkill != sdata.sidSkill`
- [L3889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3889) **continue_statement** `continue;`
- [L3889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3889) **if_statement** `if ( psummon_active->m_Summon.sidSkill != sdata.sidSkill )`
- [L3891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3891) **binary_expression** `psummon_active->m_fSummonLife > fRemainTime`
- [L3891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3891) **if_statement** `if ( psummon_active->m_fSummonLife > fRemainTime )`
- [L3893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3893) **assignment_expression** `wReplaceIndex = i`
- [L3894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3894) **assignment_expression** `fRemainTime = psummon_active->m_fSummonLife`
- [L3898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3898) **binary_expression** `wReplaceIndex != SKILL_SUMMON_MAX_CLIENT_NUM`
- [L3898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3898) **if_statement** `if ( wReplaceIndex != SKILL_SUMMON_MAX_CLIENT_NUM )`
- [L3900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3900) **call_expression** `GLGaeaServer::GetInstance()`
- [L3900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3900) **call_expression** `GLGaeaServer::GetInstance().GetSummon( psummon_owner->m_dwSummonGUID_FLD[wReplaceIndex] )`
- [L3900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3900) **init_declarator** `psummon_active = GLGaeaServer::GetInstance().GetSummon( psummon_owner->m_dwSummonGUID_FLD[wReplaceIndex] )`
- [L3901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3901) **assignment_expression** `psummon_active->m_fSummonLife = psummon_active->m_Summon.fLife`
- [L3901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3901) **if_statement** `if ( psummon_active )`
- [L3902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3902) **assignment_expression** `bMaxedSkill = FALSE`
- [L3906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3906) **binary_expression** `bMaxedType \|\| bMaxedSkill`
- [L3906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3906) **if_statement** `if ( bMaxedType \|\| bMaxedSkill )`
- [L3908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3908) **assignment_expression** `NetMsgFB.emFB = EMUSE_SUMMON_FB_FAIL_MAX_SKILL`
- [L3909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3909) **call_expression** `SENDTOCLIENT ( psummon_owner->m_dwClientID, &NetMsgFB )`
- [L3910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3910) **return_statement** `return NULL;`
- [L3913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3913) **call_expression** `GetByMapID ( psummon_owner->m_sMapID )`
- [L3913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3913) **init_declarator** `* pLandMan = GetByMapID ( psummon_owner->m_sMapID )`
- [L3914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3914) **if_statement** `if ( !pLandMan )`
- [L3914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3914) **unary_expression** `!pLandMan`
- [L3916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3916) **assignment_expression** `NetMsgFB.emFB = EMUSE_SUMMON_FB_FAIL_INVALIDZONE`
- [L3917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3917) **call_expression** `SENDTOCLIENT ( psummon_owner->m_dwClientID, &NetMsgFB )`
- [L3918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3918) **return_statement** `return NULL;`
- [L3922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3922) **call_expression** `psummon_owner->GetPosition()`
- [L3922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3922) **init_declarator** `vtargetpos = psummon_owner->GetPosition()`
- [L3925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3925) **assignment_expression** `starget_id.emCrow = sdata.sTarget.GETCROW()`
- [L3925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3925) **call_expression** `sdata.sTarget.GETCROW()`
- [L3926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3926) **assignment_expression** `starget_id.dwID = sdata.sTarget.GETID()`
- [L3926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3926) **call_expression** `sdata.sTarget.GETID()`
- [L3928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3928) **call_expression** `GetTarget( pLandMan, starget_id )`
- [L3928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3928) **init_declarator** `* pactor = GetTarget( pLandMan, starget_id )`
- [L3929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3929) **assignment_expression** `vtargetpos = pactor->GetPosition()`
- [L3929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3929) **call_expression** `pactor->GetPosition()`
- [L3929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3929) **if_statement** `if ( pactor )`
- [L3931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3931) **init_declarator** `NewSummon(*psummon_base_data)`
- [L3932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3932) **assignment_expression** `NewSummon.m_sSummonID = sdata.sidCrow`
- [L3934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3934) **call_expression** `NEW_SUMMON ()`
- [L3934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3934) **init_declarator** `psummon_new = NEW_SUMMON ()`
- [L3935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3935) **call_expression** `psummon_new->Create ( pLandMan, psummon_owner, &NewSummon, vtargetpos, &sdata )`
- [L3935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3935) **init_declarator** `hr = psummon_new->Create ( pLandMan, psummon_owner, &NewSummon, vtargetpos, &sdata )`
- [L3936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3936) **call_expression** `FAILED ( hr )`
- [L3936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3936) **if_statement** `if ( FAILED ( hr ) )`
- [L3938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3938) **call_expression** `RELEASE_SUMMON ( psummon_new )`
- [L3939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3939) **assignment_expression** `NetMsgFB.emFB = EMUSE_SUMMON_FB_FAIL`
- [L3940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3940) **call_expression** `SENDTOCLIENT ( psummon_owner->m_dwClientID, &NetMsgFB )`
- [L3941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3941) **return_statement** `return NULL;`
- [L3944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3944) **init_declarator** `dwGUID = -1`
- [L3946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3946) **call_expression** `m_FreeSummonGIDs.GetHead ( dwGUID )`
- [L3946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3946) **if_statement** `if ( !m_FreeSummonGIDs.GetHead ( dwGUID ) )`
- [L3946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3946) **unary_expression** `!m_FreeSummonGIDs.GetHead ( dwGUID )`
- [L3948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3948) **call_expression** `RELEASE_SUMMON ( psummon_new )`
- [L3949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3949) **assignment_expression** `NetMsgFB.emFB = EMUSE_SUMMON_FB_FAIL`
- [L3950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3950) **call_expression** `SENDTOCLIENT ( psummon_owner->m_dwClientID, &NetMsgFB )`
- [L3951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3951) **return_statement** `return NULL;`
- [L3954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3954) **call_expression** `m_FreeSummonGIDs.DelHead ()`
- [L3955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3955) **assignment_expression** `psummon_new->m_dwGUID = dwGUID`
- [L3956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3956) **assignment_expression** `psummon_owner->m_dwSummonGUID_FLD[wNewIndex] = psummon_new->m_dwGUID`
- [L3957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3957) **call_expression** `psummon_new->SetArrayIndex( wNewIndex )`
- [L3959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3959) **call_expression** `DropSummon ( psummon_new, psummon_owner->m_sMapID )`
- [L3959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3959) **if_statement** `if ( !DropSummon ( psummon_new, psummon_owner->m_sMapID ) )`
- [L3959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3959) **unary_expression** `!DropSummon ( psummon_new, psummon_owner->m_sMapID )`
- [L3961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3961) **call_expression** `m_FreeSummonGIDs.AddTail ( psummon_new->m_dwGUID )`
- [L3962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3962) **call_expression** `RELEASE_SUMMON ( psummon_new )`
- [L3963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3963) **call_expression** `SENDTOCLIENT ( psummon_owner->m_dwClientID, &NetMsgFB )`
- [L3964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3964) **return_statement** `return NULL;`
- [L3967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3967) **assignment_expression** `psummon_new->m_pOwner = psummon_owner`
- [L3968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3968) **call_expression** `psummon_new->SetValid ()`
- [L3970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3970) **assignment_expression** `NetMsgFB.emFB = EMUSE_SUMMON_FB_OK`
- [L3971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3971) **assignment_expression** `NetMsgFB.emTYPE = psummon_new->m_emTYPE`
- [L3972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3972) **assignment_expression** `NetMsgFB.dwGUID = psummon_new->m_dwGUID`
- [L3973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3973) **assignment_expression** `NetMsgFB.sSummonID = psummon_new->m_sSummonID`
- [L3974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3974) **assignment_expression** `NetMsgFB.dwOwner = psummon_new->m_dwOwner`
- [L3975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3975) **assignment_expression** `NetMsgFB.sMapID = psummon_new->m_sMapID`
- [L3976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3976) **assignment_expression** `NetMsgFB.dwCellID = psummon_new->m_dwCellID`
- [L3977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3977) **assignment_expression** `NetMsgFB.vPos = psummon_new->m_vPos`
- [L3978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3978) **assignment_expression** `NetMsgFB.vDir = psummon_new->m_vDir`
- [L3979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3979) **assignment_expression** `NetMsgFB.dwNowHP = psummon_new->m_dwNowHP`
- [L3980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3980) **assignment_expression** `NetMsgFB.wNowMP = psummon_new->m_wNowMP`
- [L3983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3983) **assignment_expression** `NetMsgFB.wIndex = psummon_new->GetArrayIndex()`
- [L3983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3983) **call_expression** `psummon_new->GetArrayIndex()`
- [L3984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3984) **assignment_expression** `NetMsgFB.sSummon = psummon_new->m_Summon`
- [L3986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3986) **call_expression** `SENDTOCLIENT ( psummon_owner->m_dwClientID, &NetMsgFB )`
- [L3989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3989) **assignment_expression** `NetMsgBrd.Data = psummon_new->ReqNetMsg_Drop ()`
- [L3989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3989) **call_expression** `psummon_new->ReqNetMsg_Drop ()`
- [L3990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3990) **call_expression** `psummon_new->m_pOwner->SendMsgViewAround ( ( NET_MSG_GENERIC* )&NetMsgBrd )`
- [L3990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3990) **cast_expression** `( NET_MSG_GENERIC* )&NetMsgBrd`
- [L3992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3992) **return_statement** `return psummon_new;`


### GLGaeaServer::DropSummon — [L3995–4013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3995-L4013)

`BOOL GLGaeaServer::DropSummon ( PGLSUMMONFIELD pSummon, SNATIVEID sMapID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3997) **if_statement** `if ( !pSummon )`
- [L3997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3997) **return_statement** `return FALSE;`
- [L3997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3997) **unary_expression** `!pSummon`
- [L3999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3999) **call_expression** `GetByMapID ( sMapID )`
- [L3999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L3999) **init_declarator** `* pLandMan = GetByMapID ( sMapID )`
- [L4000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4000) **if_statement** `if ( !pLandMan )`
- [L4000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4000) **return_statement** `return FALSE;`
- [L4000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4000) **unary_expression** `!pLandMan`
- [L4004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4004) **binary_expression** `pSummon->m_dwGUID>=m_dwMaxClient`
- [L4004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4004) **if_statement** `if ( pSummon->m_dwGUID>=m_dwMaxClient )`
- [L4004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4004) **return_statement** `return FALSE;`
- [L4005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4005) **assignment_expression** `m_SummonArray[pSummon->m_dwGUID] = pSummon`
- [L4008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4008) **assignment_expression** `pSummon->m_pLandMan = pLandMan`
- [L4009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4009) **assignment_expression** `pSummon->m_pLandNode = pLandMan->m_GlobSummonList.ADDHEAD ( pSummon )`
- [L4009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4009) **call_expression** `pLandMan->m_GlobSummonList.ADDHEAD ( pSummon )`
- [L4010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4010) **call_expression** `pLandMan->RegistSummon ( pSummon )`
- [L4012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4012) **return_statement** `return TRUE;`


### GLGaeaServer::DropOutSummon — [L4018–4106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4018-L4106)

`BOOL GLGaeaServer::DropOutSummon ( DWORD dwGUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4020) **binary_expression** `dwGUID>=m_dwMaxClient`
- [L4020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4020) **if_statement** `if ( dwGUID>=m_dwMaxClient )`
- [L4023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4023) **return_statement** `return FALSE;`
- [L4026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4026) **binary_expression** `m_SummonArray[dwGUID] == NULL`
- [L4026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4026) **if_statement** `if ( m_SummonArray[dwGUID] == NULL )`
- [L4028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4028) **call_expression** `CDebugSet::ToLogFile ( "<string>" )`
- [L4029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4029) **return_statement** `return FALSE;`
- [L4032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4032) **init_declarator** `pSummon = m_SummonArray[dwGUID]`
- [L4034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4034) **if_statement** `if ( !pSummon )`
- [L4034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4034) **unary_expression** `!pSummon`
- [L4036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4036) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", dwGUID )`
- [L4037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4037) **return_statement** `return FALSE;`
- [L4041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4041) **call_expression** `pSummon->IsValid ()`
- [L4041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4041) **init_declarator** `bValid = pSummon->IsValid ()`
- [L4043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4043) **init_declarator** `dwSummonGUID = pSummon->m_dwGUID`
- [L4044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4044) **init_declarator** `dwOwnerID = pSummon->m_dwOwner`
- [L4045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4045) **init_declarator** `dwSummonArrayIndex = pSummon->m_wArrayIndex`
- [L4048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4048) **if_statement** `if ( bValid )`
- [L4051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4051) **init_declarator** `* pLandMan = pSummon->m_pLandMan`
- [L4052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4052) **if_statement** `if ( pLandMan )`
- [L4054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4054) **call_expression** `pLandMan->RemoveSummon ( pSummon )`
- [L4055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4055) **assignment_expression** `pSummon->m_pLandMan = NULL`
- [L4058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4058) **call_expression** `pSummon->ReSetValid ()`
- [L4059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4059) **call_expression** `pSummon->ReSetAllSTATE ()`
- [L4064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4064) **call_expression** `GetChar ( dwOwnerID )`
- [L4064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4064) **init_declarator** `pOwner = GetChar ( dwOwnerID )`
- [L4065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4065) **binary_expression** `pOwner && bValid`
- [L4065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4065) **if_statement** `if ( pOwner && bValid )`
- [L4068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4068) **assignment_expression** `NetMsgFB.dwGUID = dwSummonGUID`
- [L4069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4069) **call_expression** `SENDTOCLIENT ( pOwner->m_dwClientID, &NetMsgFB )`
- [L4072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4072) **call_expression** `pOwner->RemoveSummonBuff( dwSummonGUID )`
- [L4074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4074) **binary_expression** `pOwner->m_dwSummonGUID_FLD[dwSummonArrayIndex] == dwSummonGUID`
- [L4074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4074) **if_statement** `if ( pOwner->m_dwSummonGUID_FLD[dwSummonArrayIndex] == dwSummonGUID )`
- [L4076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4076) **assignment_expression** `pOwner->m_dwSummonGUID_FLD[dwSummonArrayIndex] = GAEAID_NULL`
- [L4080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4080) **init_declarator** `bdeleted_summon = FALSE`
- [L4081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4081) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L4081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4081) **for_statement** `for ( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L4081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4081) **init_declarator** `i=0`
- [L4081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4081) **update_expression** `++i`
- [L4083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4083) **binary_expression** `pOwner->m_dwSummonGUID_FLD[i] == dwSummonGUID`
- [L4083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4083) **if_statement** `if ( pOwner->m_dwSummonGUID_FLD[i] == dwSummonGUID )`
- [L4085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4085) **assignment_expression** `pOwner->m_dwSummonGUID_FLD[i] = GAEAID_NULL`
- [L4086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4086) **assignment_expression** `bdeleted_summon = TRUE`
- [L4090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4090) **if_statement** `if ( !bdeleted_summon )`
- [L4090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4090) **unary_expression** `!bdeleted_summon`
- [L4092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4092) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", dwSummonGUID, dwOwnerID )`
- [L4100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4100) **call_expression** `RELEASE_SUMMON ( pSummon )`
- [L4101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4101) **assignment_expression** `m_SummonArray[dwGUID] = NULL`
- [L4102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4102) **call_expression** `m_FreeSummonGIDs.AddTail ( dwGUID )`
- [L4105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4105) **return_statement** `return TRUE;`


### GLGaeaServer::SaveNpcCommission — [L4108–4131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4108-L4131)

`BOOL GLGaeaServer::SaveNpcCommission( DWORD dwCharID, DWORD dwUserID, LONGLONG lnCommission )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4110) **binary_expression** `lnCommission <= 0`
- [L4110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4110) **if_statement** `if ( lnCommission <= 0 )`
- [L4110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4110) **return_statement** `return FALSE;`
- [L4112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4112) **call_expression** `GLGaeaServer::GetInstance()`
- [L4112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4112) **call_expression** `GLGaeaServer::GetInstance().GetCharID( dwCharID )`
- [L4112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4112) **init_declarator** `* pChar = GLGaeaServer::GetInstance().GetCharID( dwCharID )`
- [L4115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4115) **if_statement** `if ( pChar )`
- [L4117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4117) **call_expression** `pChar->UpdateNpcCommission( lnCommission )`
- [L4122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4122) **assignment_expression** `NetMsgAgt.nCHANNEL = GLGaeaServer::GetInstance().GetServerChannel()`
- [L4122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4122) **call_expression** `GLGaeaServer::GetInstance()`
- [L4122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4122) **call_expression** `GLGaeaServer::GetInstance().GetServerChannel()`
- [L4123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4123) **assignment_expression** `NetMsgAgt.dwFieldID = GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L4123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4123) **call_expression** `GLGaeaServer::GetInstance()`
- [L4123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4123) **call_expression** `GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L4124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4124) **assignment_expression** `NetMsgAgt.dwCharID = dwCharID`
- [L4125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4125) **assignment_expression** `NetMsgAgt.dwUserID = dwUserID`
- [L4126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4126) **assignment_expression** `NetMsgAgt.lnCommission = lnCommission`
- [L4127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4127) **call_expression** `GLGaeaServer::GetInstance()`
- [L4127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4127) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT( &NetMsgAgt )`
- [L4130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4130) **return_statement** `return TRUE;`


### GLGaeaServer::SaveNpcCommissionDB — [L4133–4152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4133-L4152)

`BOOL GLGaeaServer::SaveNpcCommissionDB( DWORD dwCharID, DWORD dwUserID, LONGLONG lnCommission )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4135) **binary_expression** `lnCommission <= 0`
- [L4135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4135) **if_statement** `if ( lnCommission <= 0 )`
- [L4135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4135) **return_statement** `return FALSE;`
- [L4137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4137) **call_expression** `GLITEMLMT::GetInstance()`
- [L4137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4137) **call_expression** `GLITEMLMT::GetInstance().ReqMoneyExc ( ID_CHAR, dwCharID, ID_USER, dwUserID, lnCommission, EMITEM_ROUTE_NPCCOME )`
- [L4139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4139) **init_declarator** `* pDbAction = new CUpdateUserMoneyAdd ( dwUserID, lnCommission )`
- [L4139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4139) **new_expression** `new CUpdateUserMoneyAdd ( dwUserID, lnCommission )`
- [L4140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4140) **call_expression** `m_pDBMan->AddJob ( pDbAction )`
- [L4143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4143) **binary_expression** `defined ( TW_PARAM ) \|\| defined ( HK_PARAM )`
- [L4143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4143) **binary_expression** `defined ( TW_PARAM ) \|\| defined ( HK_PARAM ) \|\| defined ( _RELEASED )`
- [L4145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4145) **init_declarator** `* pDbActionLast = new CUpdateUserLastInfoAdd ( dwUserID, lnCommission )`
- [L4145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4145) **new_expression** `new CUpdateUserLastInfoAdd ( dwUserID, lnCommission )`
- [L4146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4146) **call_expression** `m_pDBMan->AddJob ( pDbActionLast )`
- [L4151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4151) **return_statement** `return TRUE;`


### GLGaeaServer::ReqClubDeathMatchRanking — [L4154–4207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4154-L4207)

`BOOL GLGaeaServer::ReqClubDeathMatchRanking ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_CLUB_DEATHMATCH_RANKING_REQ* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4159) **call_expression** `GetChar ( dwGaeaID )`
- [L4159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4159) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L4160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4160) **if_statement** `if ( !pChar )`
- [L4160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4160) **return_statement** `return FALSE;`
- [L4160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4160) **unary_expression** `!pChar`
- [L4162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4162) **if_statement** `if ( !pChar->m_pLandMan )`
- [L4162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4162) **return_statement** `return FALSE;`
- [L4162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4162) **unary_expression** `!pChar->m_pLandMan`
- [L4163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4163) **binary_expression** `pChar->m_dwGuild == CLUB_NULL`
- [L4163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4163) **if_statement** `if ( pChar->m_dwGuild == CLUB_NULL )`
- [L4163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4163) **return_statement** `return FALSE;`
- [L4164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4164) **binary_expression** `pChar->m_pLandMan->GetMapID().dwID != pNetMsg->dwMapID`
- [L4164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4164) **call_expression** `pChar->m_pLandMan->GetMapID()`
- [L4164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4164) **if_statement** `if ( pChar->m_pLandMan->GetMapID().dwID != pNetMsg->dwMapID )`
- [L4164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4164) **return_statement** `return FALSE;`
- [L4165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp#L4165) **if_statement** `if ( !pChar->m_pLandMan->m_bClubDeathMatchMap )`
