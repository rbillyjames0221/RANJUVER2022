# RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp — part 4

[Back to file index](GLGaeaServerMsg.cpp.md)

- [L2772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2772) **if_statement** `if ( wRange < pNetMsg->wNum )`
- [L2772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2772) **return_statement** `return FALSE;`
- [L2775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2775) **binary_expression** `i < wRange`
- [L2775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2775) **call_expression** `vecRandPosX.push_back(i)`
- [L2775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2775) **for_statement** `for ( DWORD i = 0; i < wRange; ++i )`
- [L2775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2775) **init_declarator** `i = 0`
- [L2775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2775) **update_expression** `++i`
- [L2776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2776) **call_expression** `std::random_shuffle ( vecRandPosX.begin(), vecRandPosX.end() )`
- [L2776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2776) **call_expression** `vecRandPosX.begin()`
- [L2776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2776) **call_expression** `vecRandPosX.end()`
- [L2777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2777) **binary_expression** `i < wRange`
- [L2777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2777) **call_expression** `vecRandPosZ.push_back(i)`
- [L2777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2777) **for_statement** `for ( DWORD i = 0; i < wRange; ++i )`
- [L2777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2777) **init_declarator** `i = 0`
- [L2777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2777) **update_expression** `++i`
- [L2778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2778) **call_expression** `std::random_shuffle ( vecRandPosZ.begin(), vecRandPosZ.end() )`
- [L2778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2778) **call_expression** `vecRandPosZ.begin()`
- [L2778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2778) **call_expression** `vecRandPosZ.end()`
- [L2780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2780) **binary_expression** `i < pNetMsg->wNum`
- [L2780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2780) **for_statement** `for ( DWORD i = 0; i < pNetMsg->wNum; ++i )`
- [L2780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2780) **init_declarator** `i = 0`
- [L2780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2780) **update_expression** `++i`
- [L2782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2782) **assignment_expression** `vGenPos.x = (float)(vBasePos.x + vecRandPosX[i])`
- [L2782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2782) **binary_expression** `vBasePos.x + vecRandPosX[i]`
- [L2782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2782) **cast_expression** `(float)(vBasePos.x + vecRandPosX[i])`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2783) **assignment_expression** `vGenPos.z = (float)(vBasePos.z + vecRandPosZ[i])`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2783) **binary_expression** `vBasePos.z + vecRandPosZ[i]`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2783) **cast_expression** `(float)(vBasePos.z + vecRandPosZ[i])`
- [L2785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2785) **binary_expression** `pCrowData->m_emCrow == CROW_MATERIAL`
- [L2785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2785) **if_statement** `if ( pCrowData->m_emCrow == CROW_MATERIAL )`
- [L2787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2787) **call_expression** `pLandMan->DropMaterial ( sMobID, vGenPos.x, vGenPos.z )`
- [L2787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2787) **init_declarator** `dwGlobID = pLandMan->DropMaterial ( sMobID, vGenPos.x, vGenPos.z )`
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2788) **call_expression** `pLandMan->m_listDelGlobIDExMat.push_back(dwGlobID)`
- [L2792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2792) **call_expression** `pLandMan->DropCrow ( sMobID, vGenPos.x, vGenPos.z )`
- [L2792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2792) **init_declarator** `dwGlobID = pLandMan->DropCrow ( sMobID, vGenPos.x, vGenPos.z )`
- [L2793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2793) **call_expression** `pLandMan->m_listDelGlobIDEx.push_back(dwGlobID)`
- [L2797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2797) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolMobDelEx — [L2801–2849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2801-L2849)

`BOOL GLGaeaServer::GMCtrolMobDelEx ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_MOB_DEL_EX_FLD* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2803) **binary_expression** `!m_bEmulator && dwClientID != m_dwAgentSlot`
- [L2803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2803) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2803) **if_statement** `if ( !m_bEmulator && dwClientID != m_dwAgentSlot )`
- [L2803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2803) **return_statement** `return FALSE;`
- [L2803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2803) **unary_expression** `!m_bEmulator`
- [L2805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2805) **init_declarator** `sMobID(pNetMsg->wMobMID,pNetMsg->wMobSID)`
- [L2806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2806) **call_expression** `GLCrowDataMan::GetInstance()`
- [L2806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2806) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( sMobID )`
- [L2806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2806) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( sMobID )`
- [L2807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2807) **if_statement** `if ( !pCrowData )`
- [L2807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2807) **return_statement** `return FALSE;`
- [L2807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2807) **unary_expression** `!pCrowData`
- [L2809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2809) **init_declarator** `sMapID(pNetMsg->wMapMID,pNetMsg->wMapSID)`
- [L2810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2810) **call_expression** `GetByMapID ( sMapID )`
- [L2810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2810) **init_declarator** `* pLandMan = GetByMapID ( sMapID )`
- [L2811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2811) **if_statement** `if ( !pLandMan )`
- [L2811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2811) **return_statement** `return FALSE;`
- [L2811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2811) **unary_expression** `!pLandMan`
- [L2813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2813) **binary_expression** `pCrowData->m_emCrow == CROW_MATERIAL`
- [L2813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2813) **if_statement** `if ( pCrowData->m_emCrow == CROW_MATERIAL )`
- [L2815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2815) **call_expression** `pLandMan->m_listDelGlobIDExMat.begin()`
- [L2815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2815) **init_declarator** `iter = pLandMan->m_listDelGlobIDExMat.begin()`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2816) **call_expression** `pLandMan->m_listDelGlobIDExMat.end()`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2816) **init_declarator** `iter_end = pLandMan->m_listDelGlobIDExMat.end()`
- [L2817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2817) **binary_expression** `iter != iter_end`
- [L2817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2817) **for_statement** `for ( ;iter != iter_end; )`
- [L2819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2819) **init_declarator** `iter_cur = iter++`
- [L2819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2819) **update_expression** `iter++`
- [L2820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2820) **call_expression** `pLandMan->GetMaterial ( *iter_cur )`
- [L2820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2820) **init_declarator** `pMaterial = pLandMan->GetMaterial ( *iter_cur )`
- [L2821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2821) **continue_statement** `continue;`
- [L2821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2821) **if_statement** `if ( !pMaterial )`
- [L2821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2821) **unary_expression** `!pMaterial`
- [L2823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2823) **binary_expression** `pMaterial->m_sNativeID == sMobID`
- [L2823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2823) **if_statement** `if ( pMaterial->m_sNativeID == sMobID )`
- [L2825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2825) **call_expression** `pLandMan->DropOutMaterial ( *iter_cur )`
- [L2826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2826) **call_expression** `pLandMan->m_listDelGlobIDExMat.erase(iter_cur)`
- [L2832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2832) **call_expression** `pLandMan->m_listDelGlobIDEx.begin()`
- [L2832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2832) **init_declarator** `iter = pLandMan->m_listDelGlobIDEx.begin()`
- [L2833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2833) **call_expression** `pLandMan->m_listDelGlobIDEx.end()`
- [L2833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2833) **init_declarator** `iter_end = pLandMan->m_listDelGlobIDEx.end()`
- [L2834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2834) **binary_expression** `iter != iter_end`
- [L2834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2834) **for_statement** `for ( ;iter != iter_end; )`
- [L2836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2836) **init_declarator** `iter_cur = iter++`
- [L2836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2836) **update_expression** `iter++`
- [L2837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2837) **call_expression** `pLandMan->GetCrow ( *iter_cur )`
- [L2837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2837) **init_declarator** `pCrow = pLandMan->GetCrow ( *iter_cur )`
- [L2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2838) **continue_statement** `continue;`
- [L2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2838) **if_statement** `if ( !pCrow )`
- [L2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2838) **unary_expression** `!pCrow`
- [L2840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2840) **binary_expression** `pCrow->m_sNativeID == sMobID`
- [L2840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2840) **if_statement** `if ( pCrow->m_sNativeID == sMobID )`
- [L2842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2842) **call_expression** `pLandMan->DropOutCrow ( *iter_cur )`
- [L2843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2843) **call_expression** `pLandMan->m_listDelGlobIDEx.erase(iter_cur)`
- [L2848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2848) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolMobDel — [L2851–2918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2851-L2918)

`BOOL GLGaeaServer::GMCtrolMobDel ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_MOB_DEL_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2853) **if_statement** `if ( !m_bEmulator )`
- [L2853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2853) **unary_expression** `!m_bEmulator`
- [L2855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2855) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2855) **if_statement** `if ( dwClientID != m_dwAgentSlot )`
- [L2855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2855) **return_statement** `return FALSE;`
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2858) **call_expression** `GetChar ( pNetMsg->dwGaeaID )`
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2858) **init_declarator** `pCHAR = GetChar ( pNetMsg->dwGaeaID )`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2859) **if_statement** `if ( !pCHAR )`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2859) **return_statement** `return FALSE;`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2859) **unary_expression** `!pCHAR`
- [L2861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2861) **call_expression** `GetByMapID ( pCHAR->m_sMapID )`
- [L2861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2861) **init_declarator** `* pLandMan = GetByMapID ( pCHAR->m_sMapID )`
- [L2862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2862) **if_statement** `if( !pLandMan )`
- [L2862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2862) **return_statement** `return FALSE;`
- [L2862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2862) **unary_expression** `!pLandMan`
- [L2864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2864) **binary_expression** `pNetMsg->sMobID == NATIVEID_NULL()`
- [L2864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2864) **call_expression** `NATIVEID_NULL()`
- [L2864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2864) **if_statement** `if ( pNetMsg->sMobID == NATIVEID_NULL() )`
- [L2866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2866) **if_statement** `if ( pNetMsg->bMaterial )`
- [L2868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2868) **call_expression** `pLandMan->DropOutMaterial()`
- [L2868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2868) **return_statement** `return pLandMan->DropOutMaterial();`
- [L2872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2872) **call_expression** `pLandMan->DropOutCrow()`
- [L2872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2872) **return_statement** `return pLandMan->DropOutCrow();`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2877) **call_expression** `GLCrowDataMan::GetInstance()`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2877) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( pNetMsg->sMobID )`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2877) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( pNetMsg->sMobID )`
- [L2878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2878) **if_statement** `if ( !pCrowData )`
- [L2878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2878) **return_statement** `return FALSE;`
- [L2878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2878) **unary_expression** `!pCrowData`
- [L2880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2880) **binary_expression** `pCrowData->m_emCrow == CROW_MATERIAL`
- [L2880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2880) **if_statement** `if ( pCrowData->m_emCrow == CROW_MATERIAL )`
- [L2882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2882) **call_expression** `pLandMan->m_listDelGlobIDMat.begin()`
- [L2882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2882) **init_declarator** `iter = pLandMan->m_listDelGlobIDMat.begin()`
- [L2883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2883) **call_expression** `pLandMan->m_listDelGlobIDMat.end()`
- [L2883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2883) **init_declarator** `iter_end = pLandMan->m_listDelGlobIDMat.end()`
- [L2885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2885) **binary_expression** `iter != iter_end`
- [L2885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2885) **for_statement** `for ( ;iter != iter_end; )`
- [L2887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2887) **init_declarator** `iter_cur = iter++`
- [L2887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2887) **update_expression** `iter++`
- [L2888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2888) **call_expression** `pLandMan->GetMaterial ( *iter_cur )`
- [L2888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2888) **init_declarator** `pMaterial = pLandMan->GetMaterial ( *iter_cur )`
- [L2889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2889) **continue_statement** `continue;`
- [L2889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2889) **if_statement** `if ( !pMaterial )`
- [L2889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2889) **unary_expression** `!pMaterial`
- [L2891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2891) **binary_expression** `pMaterial->m_sNativeID == pNetMsg->sMobID`
- [L2891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2891) **if_statement** `if ( pMaterial->m_sNativeID == pNetMsg->sMobID )`
- [L2893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2893) **call_expression** `pLandMan->DropOutMaterial ( *iter_cur )`
- [L2899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2899) **call_expression** `pLandMan->m_listDelGlobID.begin()`
- [L2899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2899) **init_declarator** `iter = pLandMan->m_listDelGlobID.begin()`
- [L2900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2900) **call_expression** `pLandMan->m_listDelGlobID.end()`
- [L2900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2900) **init_declarator** `iter_end = pLandMan->m_listDelGlobID.end()`
- [L2902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2902) **binary_expression** `iter != iter_end`
- [L2902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2902) **for_statement** `for ( ;iter != iter_end; )`
- [L2904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2904) **init_declarator** `iter_cur = iter++`
- [L2904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2904) **update_expression** `iter++`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2905) **call_expression** `pLandMan->GetCrow ( *iter_cur )`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2905) **init_declarator** `pCrow = pLandMan->GetCrow ( *iter_cur )`
- [L2906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2906) **continue_statement** `continue;`
- [L2906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2906) **if_statement** `if ( !pCrow )`
- [L2906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2906) **unary_expression** `!pCrow`
- [L2908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2908) **binary_expression** `pCrow->m_sNativeID == pNetMsg->sMobID`
- [L2908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2908) **if_statement** `if ( pCrow->m_sNativeID == pNetMsg->sMobID )`
- [L2910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2910) **call_expression** `pLandMan->DropOutCrow ( *iter_cur )`
- [L2917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2917) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolMobLevel — [L2920–2936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2920-L2936)

`BOOL GLGaeaServer::GMCtrolMobLevel ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_MOB_LEV *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2922) **if_statement** `if ( !m_bEmulator )`
- [L2922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2922) **unary_expression** `!m_bEmulator`
- [L2924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2924) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2924) **if_statement** `if ( dwClientID != m_dwAgentSlot )`
- [L2924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2924) **return_statement** `return FALSE;`
- [L2927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2927) **call_expression** `SNATIVEID(pNetMsg->wMAP_MID,pNetMsg->wMAP_SID)`
- [L2927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2927) **init_declarator** `nidMAP = SNATIVEID(pNetMsg->wMAP_MID,pNetMsg->wMAP_SID)`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2928) **binary_expression** `nidMAP==SNATIVEID(false)`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2928) **call_expression** `SNATIVEID(false)`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2928) **if_statement** `if ( nidMAP==SNATIVEID(false) )`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2928) **return_statement** `return FALSE;`
- [L2930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2930) **call_expression** `GetByMapID ( nidMAP )`
- [L2930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2930) **init_declarator** `*pLandMan = GetByMapID ( nidMAP )`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2931) **if_statement** `if ( !pLandMan )`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2931) **return_statement** `return FALSE;`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2931) **unary_expression** `!pLandMan`
- [L2933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2933) **call_expression** `pLandMan->LoadMobSchManEx ( pNetMsg->szLevelFile )`
- [L2935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2935) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolMobLevelClear — [L2938–2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2938-L2954)

`BOOL GLGaeaServer::GMCtrolMobLevelClear ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_MOB_LEV_CLEAR *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2940) **if_statement** `if ( !m_bEmulator )`
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2940) **unary_expression** `!m_bEmulator`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2942) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2942) **if_statement** `if ( dwClientID != m_dwAgentSlot )`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2942) **return_statement** `return FALSE;`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2945) **call_expression** `SNATIVEID(pNetMsg->wMAP_MID,pNetMsg->wMAP_SID)`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2945) **init_declarator** `nidMAP = SNATIVEID(pNetMsg->wMAP_MID,pNetMsg->wMAP_SID)`
- [L2946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2946) **binary_expression** `nidMAP==SNATIVEID(false)`
- [L2946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2946) **call_expression** `SNATIVEID(false)`
- [L2946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2946) **if_statement** `if ( nidMAP==SNATIVEID(false) )`
- [L2946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2946) **return_statement** `return FALSE;`
- [L2948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2948) **call_expression** `GetByMapID ( nidMAP )`
- [L2948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2948) **init_declarator** `*pLandMan = GetByMapID ( nidMAP )`
- [L2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2949) **if_statement** `if ( !pLandMan )`
- [L2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2949) **return_statement** `return FALSE;`
- [L2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2949) **unary_expression** `!pLandMan`
- [L2951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2951) **call_expression** `pLandMan->ClearMobSchManEx ()`
- [L2953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2953) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolChatBlockFld — [L2956–2979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2956-L2979)

`BOOL GLGaeaServer::GMCtrolChatBlockFld ( GLMSG::SNET_GM_CHAT_BLOCK_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2958) **call_expression** `GetCharID ( pNetMsg->dwCHARID )`
- [L2958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2958) **init_declarator** `pCHAR = GetCharID ( pNetMsg->dwCHARID )`
- [L2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2959) **if_statement** `if ( !pCHAR )`
- [L2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2959) **return_statement** `return FALSE;`
- [L2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2959) **unary_expression** `!pCHAR`
- [L2961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2961) **binary_expression** `pNetMsg->dwBLOCK_MINUTE!=0`
- [L2961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2961) **if_statement** `if ( pNetMsg->dwBLOCK_MINUTE!=0 )`
- [L2966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2966) **call_expression** `CTime::GetCurrentTime()`
- [L2966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2966) **init_declarator** `cBLOCK = CTime::GetCurrentTime()`
- [L2967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2967) **init_declarator** `cSPAN(0,0,pNetMsg->dwBLOCK_MINUTE,0)`
- [L2968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2968) **assignment_expression** `cBLOCK += cSPAN`
- [L2970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2970) **assignment_expression** `pCHAR->m_tCHATBLOCK = cBLOCK.GetTime()`
- [L2970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2970) **call_expression** `cBLOCK.GetTime()`
- [L2975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2975) **assignment_expression** `pCHAR->m_tCHATBLOCK = 0`
- [L2978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2978) **return_statement** `return TRUE;`


### GLGaeaServer::UserCtrolCharInfoFld — [L2981–3001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2981-L3001)

`BOOL GLGaeaServer::UserCtrolCharInfoFld ( GLMSG::SNET_USER_CHAR_INFO_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2983) **call_expression** `GetCharID ( pNetMsg->dwCHARID )`
- [L2983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2983) **init_declarator** `pCHAR = GetCharID ( pNetMsg->dwCHARID )`
- [L2984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2984) **if_statement** `if ( !pCHAR )`
- [L2984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2984) **return_statement** `return FALSE;`
- [L2984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2984) **unary_expression** `!pCHAR`
- [L2986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2986) **init_declarator** `nPosX(0)`
- [L2986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2986) **init_declarator** `nPosY(0)`
- [L2987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2987) **if_statement** `if ( pCHAR->m_pLandMan )`
- [L2989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2989) **call_expression** `pCHAR->m_pLandMan->GetMapAxisInfo()`
- [L2989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2989) **call_expression** `pCHAR->m_pLandMan->GetMapAxisInfo().Convert2MapPos ( pCHAR->m_vPos.x, pCHAR->m_vPos.z, nPosX, nPosY )`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2992) **call_expression** `GetClubMan()`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2992) **call_expression** `GetClubMan().GetClub ( pCHAR->m_dwGuild )`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2992) **init_declarator** `*pCLUB = GetClubMan().GetClub ( pCHAR->m_dwGuild )`
- [L2995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2995) **call_expression** `StringCchCopy ( NetMsgFB.szCLUB, CHAR_SZNAME, pCLUB->m_szName )`
- [L2995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2995) **if_statement** `if ( pCLUB )`
- [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2996) **call_expression** `StringCchCopy ( NetMsgFB.szCLUB, CHAR_SZNAME, "<string>" )`
- [L2997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2997) **assignment_expression** `NetMsgFB.dwCLIENTID_FB = pNetMsg->dwCLIENTID_FB`
- [L2998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2998) **call_expression** `SENDTOAGENT ( &NetMsgFB )`
- [L3000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3000) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolCharInfoFld — [L3003–3033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3003-L3033)

`BOOL GLGaeaServer::GMCtrolCharInfoFld ( GLMSG::SNET_GM_CHAR_INFO_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3005) **call_expression** `GetCharID ( pNetMsg->dwCHARID )`
- [L3005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3005) **init_declarator** `pCHAR = GetCharID ( pNetMsg->dwCHARID )`
- [L3006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3006) **if_statement** `if ( !pCHAR )`
- [L3006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3006) **return_statement** `return FALSE;`
- [L3006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3006) **unary_expression** `!pCHAR`
- [L3008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3008) **init_declarator** `nPosX(0)`
- [L3008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3008) **init_declarator** `nPosY(0)`
- [L3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3009) **if_statement** `if ( pCHAR->m_pLandMan )`
- [L3011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3011) **call_expression** `pCHAR->m_pLandMan->GetMapAxisInfo()`
- [L3011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3011) **call_expression** `pCHAR->m_pLandMan->GetMapAxisInfo().Convert2MapPos ( pCHAR->m_vPos.x, pCHAR->m_vPos.z, nPosX, nPosY )`
- [L3014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3014) **call_expression** `GetClubMan()`
- [L3014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3014) **call_expression** `GetClubMan().GetClub ( pCHAR->m_dwGuild )`
- [L3014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3014) **init_declarator** `*pCLUB = GetClubMan().GetClub ( pCHAR->m_dwGuild )`
- [L3017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3017) **assignment_expression** `NetMsgFB.dwCHARID = pCHAR->m_dwCharID`
- [L3018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3018) **assignment_expression** `NetMsgFB.nidMAP = pCHAR->m_sMapID`
- [L3019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3019) **assignment_expression** `NetMsgFB.wLEVEL = pCHAR->m_wLevel`
- [L3020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3020) **assignment_expression** `NetMsgFB.wPOSX = nPosX`
- [L3021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3021) **assignment_expression** `NetMsgFB.wPOSY = nPosY`
- [L3022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3022) **assignment_expression** `NetMsgFB.sHP = pCHAR->m_sHP`
- [L3023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3023) **assignment_expression** `NetMsgFB.sMP = pCHAR->m_sMP`
- [L3024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3024) **assignment_expression** `NetMsgFB.sSP = pCHAR->m_sSP`
- [L3025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3025) **assignment_expression** `NetMsgFB.sEXP = pCHAR->m_sExperience`
- [L3026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3026) **assignment_expression** `NetMsgFB.sCP = pCHAR->m_sCombatPoint`
- [L3027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3027) **call_expression** `StringCchCopy ( NetMsgFB.szCLUB, CHAR_SZNAME, pCLUB->m_szName )`
- [L3027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3027) **if_statement** `if ( pCLUB )`
- [L3028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3028) **call_expression** `StringCchCopy ( NetMsgFB.szCLUB, CHAR_SZNAME, "<string>" )`
- [L3029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3029) **assignment_expression** `NetMsgFB.dwCLIENTID_FB = pNetMsg->dwCLIENTID_FB`
- [L3030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3030) **call_expression** `SENDTOAGENT ( &NetMsgFB )`
- [L3032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3032) **return_statement** `return TRUE;`


### GLGaeaServer::RequestViewAllPlayer — [L3035–3113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3035-L3113)

`BOOL GLGaeaServer::RequestViewAllPlayer ( GLMSG::SNET_GM_VIEWALLPLAYER_FLD_REQ *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3037) **call_expression** `GetChar ( pNetMsg->dwID )`
- [L3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3037) **init_declarator** `pCHAR = GetChar ( pNetMsg->dwID )`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3038) **if_statement** `if ( !pCHAR )`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3038) **return_statement** `return FALSE;`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3038) **unary_expression** `!pCHAR`
- [L3039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3039) **binary_expression** `pCHAR->m_dwUserLvl < USER_GM3`
- [L3039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3039) **if_statement** `if ( pCHAR->m_dwUserLvl < USER_GM3 )`
- [L3039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3039) **return_statement** `return FALSE;`
- [L3043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3043) **call_expression** `pCHAR->m_pLandMan->GetLandTree()`
- [L3043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3043) **init_declarator** `* pLandTree = pCHAR->m_pLandMan->GetLandTree()`
- [L3044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3044) **if_statement** `if ( !pLandTree )`
- [L3044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3044) **return_statement** `return FALSE;`
- [L3044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3044) **unary_expression** `!pLandTree`
- [L3048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3048) **call_expression** `pCHAR->m_pLandMan->GetNaviMeshAABB ( vMax, vMin )`
- [L3050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3050) **init_declarator** `* pQuadNode = NULL`
- [L3051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3051) **cast_expression** `(int)vMax.x`
- [L3051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3051) **cast_expression** `(int)vMax.z`
- [L3051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3051) **cast_expression** `(int)vMin.x`
- [L3051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3051) **cast_expression** `(int)vMin.z`
- [L3051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3051) **init_declarator** `bRect( (int)vMax.x,(int)vMax.z,(int)vMin.x,(int)vMin.z )`
- [L3052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3052) **call_expression** `pLandTree->FindNodes ( bRect, pLandTree->GetRootNode(), &pQuadNode )`
- [L3052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3052) **call_expression** `pLandTree->GetRootNode()`
- [L3054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3054) **init_declarator** `dwPlayerNum = 0`
- [L3055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3055) **assignment_expression** `pQuadNode = pQuadNode->pFindNext`
- [L3055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3055) **for_statement** `for ( ; pQuadNode; pQuadNode = pQuadNode->pFindNext )`
- [L3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3057) **init_declarator** `*pLandNode = pQuadNode->pData`
- [L3058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3058) **continue_statement** `continue;`
- [L3058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3058) **if_statement** `if( !pLandNode )`
- [L3058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3058) **unary_expression** `!pLandNode`
- [L3060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3060) **binary_expression** `pLandTree->GetCellNum()>pQuadNode->dwCID`
- [L3060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3060) **binary_expression** `pLandTree->GetCellNum()>pQuadNode->dwCID&&"<string>"`
- [L3060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3060) **call_expression** `GASSERT(pLandTree->GetCellNum()>pQuadNode->dwCID&&"<string>")`
- [L3060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3060) **call_expression** `pLandTree->GetCellNum()`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3064) **init_declarator** `*pCharCur = pLandNode->m_PCList.m_pHead`
- [L3065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3065) **assignment_expression** `pCharCur = pCharCur->pNext`
- [L3065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3065) **for_statement** `for ( ; pCharCur; pCharCur = pCharCur->pNext )`
- [L3067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3067) **init_declarator** `pGLChar = pCharCur->Data`
- [L3068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3068) **continue_statement** `continue;`
- [L3068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3068) **if_statement** `if( !pGLChar )`
- [L3068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3068) **unary_expression** `!pGLChar`
- [L3069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3069) **binary_expression** `pGLChar->m_dwClientID == pCHAR->m_dwClientID`
- [L3069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3069) **continue_statement** `continue;`
- [L3069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3069) **if_statement** `if ( pGLChar->m_dwClientID == pCHAR->m_dwClientID )`
- [L3073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3073) **assignment_expression** `NetMsgFB.dwCHARID = pGLChar->m_dwCharID`
- [L3074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3074) **call_expression** `StringCchCopy ( NetMsgFB.szCHARNAME, CHAR_SZNAME, pGLChar->m_szName )`
- [L3076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3076) **call_expression** `SENDTOCLIENT ( pCHAR->m_dwClientID, &NetMsgFB )`
- [L3077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3077) **update_expression** `dwPlayerNum++`
- [L3080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3080) **assignment_expression** `NetMsgFB.dwPlayerNum = dwPlayerNum`
- [L3081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3081) **call_expression** `SENDTOCLIENT ( pCHAR->m_dwClientID, &NetMsgFB )`
- [L3083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3083) **return_statement** `return TRUE;`


### GLGaeaServer::RequestShopInfo — [L3116–3213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3116-L3213)

`BOOL GLGaeaServer::RequestShopInfo( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_SHOP_INFO_REQ *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3119) **call_expression** `m_listSearchShop.begin()`
- [L3119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3119) **init_declarator** `iter = m_listSearchShop.begin()`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3121) **call_expression** `GetChar ( dwGaeaID )`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3121) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L3122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3122) **binary_expression** `pMyChar == NULL`
- [L3122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3122) **if_statement** `if( pMyChar == NULL )`
- [L3122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3122) **return_statement** `return TRUE;`
- [L3123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3123) **binary_expression** `pMyChar ->m_dwUserLvl < USER_GM3`
- [L3123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3123) **if_statement** `if( pMyChar ->m_dwUserLvl < USER_GM3 )`
- [L3123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3123) **return_statement** `return TRUE;`
- [L3126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3126) **call_expression** `TEXTCONSOLEMSG_WRITE( "<string>" )`
- [L3129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3129) **init_declarator** `iMsgCount = 0`
- [L3131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3131) **binary_expression** `iter != m_listSearchShop.end()`
- [L3131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3131) **call_expression** `m_listSearchShop.end()`
- [L3131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3131) **for_statement** `for( ; iter != m_listSearchShop.end(); ++iter )`
- [L3131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3131) **update_expression** `++iter`
- [L3133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3133) **call_expression** `GetChar ( *iter )`
- [L3133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3133) **init_declarator** `pChar = GetChar ( *iter )`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3134) **binary_expression** `pChar == NULL`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3134) **binary_expression** `pChar == NULL \|\| pChar->m_sPMarket.IsOpen() == FALSE`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3134) **binary_expression** `pChar == NULL \|\| pChar->m_sPMarket.IsOpen() == FALSE \|\| pChar->m_sMapID.wMainID != 22`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3134) **binary_expression** `pChar == NULL \|\| pChar->m_sPMarket.IsOpen() == FALSE \|\| pChar->m_sMapID.wMainID != 22 \|\| pChar->m_sMapID.wSubID != 0`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3134) **binary_expression** `pChar->m_sMapID.wMainID != 22`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3134) **binary_expression** `pChar->m_sMapID.wSubID != 0`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3134) **binary_expression** `pChar->m_sPMarket.IsOpen() == FALSE`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3134) **call_expression** `pChar->m_sPMarket.IsOpen()`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3134) **if_statement** `if( pChar == NULL \|\| pChar->m_sPMarket.IsOpen() == FALSE \|\| pChar->m_sMapID.wMainID != 22 \|\| pChar->m_sMapID.wSubID != 0 )`
- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3136) **call_expression** `m_listSearchShop.erase( iter-- )`
- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3136) **update_expression** `iter--`
- [L3137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3137) **continue_statement** `continue;`
- [L3140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3140) **call_expression** `pChar->m_sPMarket.GetSearchItemList()`
- [L3140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3140) **init_declarator** `mapSearchItem = pChar->m_sPMarket.GetSearchItemList()`
- [L3141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3141) **if_statement** `if( pNetMsg->bBasicInfo )`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3143) **call_expression** `mapSearchItem.begin()`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3143) **init_declarator** `iterItem = mapSearchItem.begin()`
- [L3144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3144) **binary_expression** `iterItem != mapSearchItem.end()`
- [L3144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3144) **call_expression** `mapSearchItem.end()`
- [L3144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3144) **for_statement** `for( ; iterItem != mapSearchItem.end(); ++iterItem )`
- [L3144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3144) **update_expression** `++iterItem`
- [L3147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3147) **init_declarator** `sItemID = iterItem->first`
- [L3148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3148) **init_declarator** `searchItem = iterItem->second`
- [L3150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3150) **call_expression** `pMyChar->GetCharID()`
- [L3150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3150) **call_expression** `pMyChar->GetUserID()`
- [L3150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3150) **call_expression** `strItemInfo.Format( "<string>", pMyChar->GetUserID(), pMyChar->GetCharID(), sItemID.wMainID, sItemID.wSubID, searchItem.llPRICE )`
- [L3153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3153) **assignment_expression** `NetMsgFB.bBasicInfo = pNetMsg->bBasicInfo`
- [L3154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3154) **binary_expression** `MAX_CHAR_LENGTH+1`
- [L3154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3154) **call_expression** `StringCbCopy(NetMsgFB.szBasicInfo, MAX_CHAR_LENGTH+1, strItemInfo.GetString())`
- [L3154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3154) **call_expression** `strItemInfo.GetString()`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3156) **assignment_expression** `NetMsgFB.bSTATE = GLMSG::SNET_GM_SHOP_INFO_FB::FIRST`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3156) **binary_expression** `iMsgCount == 0`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3156) **if_statement** `if( iMsgCount == 0 )`
- [L3157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3157) **assignment_expression** `NetMsgFB.bSTATE = GLMSG::SNET_GM_SHOP_INFO_FB::MIDDLE`
- [L3158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3158) **update_expression** `iMsgCount++`
- [L3159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3159) **binary_expression** `iMsgCount/100`
- [L3159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3159) **call_expression** `ReserveMessage( dwClientID, dwGaeaID, iMsgCount/100, &NetMsgFB )`
- [L3163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3163) **binary_expression** `mapSearchItem.find(pNetMsg->sSearchItemID.dwID) == mapSearchItem.end()`
- [L3163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3163) **call_expression** `mapSearchItem.end()`
- [L3163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3163) **call_expression** `mapSearchItem.find(pNetMsg->sSearchItemID.dwID)`
- [L3163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3163) **continue_statement** `continue;`
- [L3163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3163) **if_statement** `if( mapSearchItem.find(pNetMsg->sSearchItemID.dwID) == mapSearchItem.end() )`
- [L3164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3164) **init_declarator** `searchItem = mapSearchItem[pNetMsg->sSearchItemID.dwID]`
- [L3166–3189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3166-L3189) **call_expression** `strItemInfo.Format( "<string>", pMyChar->GetUserID(), // 유저 NUM pMyChar->GetCharID(), // 캐릭터 NUM pNetMsg->sSearchItemID.wMainID, // 아이템 MID pNetMsg->sSearchItemID.wSubID, // 아이템 SID searchItem.llPRICE, // 아이템 가격 searchItem.RandOptTYPE1, // 랜덤옵션 1 타입 searchItem.fRandOptValue1, // 랜덤옵션 1 값 searchItem.RandOptTYPE2, // 랜덤옵션 2 타입 searchItem.fRandOptValue2, // 랜덤옵션 2 값 searchItem.RandOptTYPE3, // 랜덤옵션 3 타입 searchItem.fRandOptValue3, // 랜덤옵션 3 값 searchItem.RandOptTYPE4, // 랜덤옵션 4 타입 searchItem.fRandOptValue4, // 랜덤옵션 4 값 searchItem.cDAMAGE, // 공격 연마 등급 searchItem.cDEFENSE, // 방어 연마 등급 searchItem.cRESIST_FIRE, // 저항(화) 개조 등급. searchItem.cRESIST_ICE, // 저항(빙) 개조 등급. searchItem.cRESIST_ELEC, // 저항(전) 개조 등급. searchItem.cRESIST_POISON, // 저항(독) 개조 등급. searchItem.cRESIST_SPIRIT )`
- [L3167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3167) **call_expression** `pMyChar->GetUserID()`
- [L3168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3168) **call_expression** `pMyChar->GetCharID()`
- [L3192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3192) **assignment_expression** `NetMsgFB.bBasicInfo = pNetMsg->bBasicInfo`
- [L3193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3193) **binary_expression** `MAX_CHAR_LENGTH+1`
- [L3193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3193) **call_expression** `StringCbCopy(NetMsgFB.szBasicInfo, MAX_CHAR_LENGTH+1, strItemInfo.GetString())`
- [L3193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3193) **call_expression** `strItemInfo.GetString()`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3195) **assignment_expression** `NetMsgFB.bSTATE = GLMSG::SNET_GM_SHOP_INFO_FB::FIRST`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3195) **binary_expression** `iMsgCount == 0`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3195) **if_statement** `if( iMsgCount == 0 )`
- [L3196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3196) **assignment_expression** `NetMsgFB.bSTATE = GLMSG::SNET_GM_SHOP_INFO_FB::MIDDLE`
- [L3197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3197) **update_expression** `iMsgCount++`
- [L3198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3198) **binary_expression** `iMsgCount/100`
- [L3198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3198) **call_expression** `ReserveMessage( dwClientID, dwGaeaID, iMsgCount/100, &NetMsgFB )`
- [L3203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3203) **binary_expression** `iMsgCount == 0`
- [L3203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3203) **if_statement** `if( iMsgCount == 0 )`
- [L3204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3204) **call_expression** `sprintf( NetMsgFB.szBasicInfo, "<string>" )`
- [L3206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3206) **call_expression** `sprintf( NetMsgFB.szBasicInfo, "<string>", iMsgCount )`
- [L3207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3207) **assignment_expression** `NetMsgFB.bSTATE = GLMSG::SNET_GM_SHOP_INFO_FB::END`
- [L3208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3208) **binary_expression** `iMsgCount/100`
- [L3208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3208) **call_expression** `ReserveMessage( dwClientID, dwGaeaID, iMsgCount/100, &NetMsgFB )`
- [L3210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3210) **call_expression** `TEXTCONSOLEMSG_WRITE( "<string>" )`
- [L3212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3212) **return_statement** `return TRUE;`


### GLGaeaServer::RequestConfrontPartyChkMbr — [L3216–3300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3216-L3300)

`BOOL GLGaeaServer::RequestConfrontPartyChkMbr ( GLMSG::SNETPC_CONFRONTPTY_CHECKMBR2_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3218) **init_declarator** `&sMapID = pNetMsg->sMapID`
- [L3220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3220) **call_expression** `GetByMapID ( sMapID )`
- [L3220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3220) **init_declarator** `* pLandMan = GetByMapID ( sMapID )`
- [L3221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3221) **if_statement** `if ( !pLandMan )`
- [L3221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3221) **return_statement** `return FALSE;`
- [L3221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3221) **unary_expression** `!pLandMan`
- [L3223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3223) **call_expression** `GetParty ( pNetMsg->dwPARTY_A )`
- [L3223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3223) **init_declarator** `* pPartyA = GetParty ( pNetMsg->dwPARTY_A )`
- [L3224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3224) **if_statement** `if ( !pPartyA )`
- [L3224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3224) **return_statement** `return FALSE;`
- [L3224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3224) **unary_expression** `!pPartyA`
- [L3226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3226) **call_expression** `GetParty ( pNetMsg->dwPARTY_B )`
- [L3226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3226) **init_declarator** `* pPartyB = GetParty ( pNetMsg->dwPARTY_B )`
- [L3227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3227) **if_statement** `if ( !pPartyB )`
- [L3227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3227) **return_statement** `return FALSE;`
- [L3227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3227) **unary_expression** `!pPartyB`
- [L3229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3229) **call_expression** `GetChar(pPartyA->m_dwMASTER)`
- [L3229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3229) **init_declarator** `* pCharA = GetChar(pPartyA->m_dwMASTER)`
- [L3230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3230) **call_expression** `GetChar(pPartyB->m_dwMASTER)`
- [L3230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3230) **init_declarator** `* pCharB = GetChar(pPartyB->m_dwMASTER)`
- [L3232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3232) **binary_expression** `!pCharA \|\| !pCharB`
- [L3232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3232) **if_statement** `if ( !pCharA \|\| !pCharB )`
- [L3232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3232) **unary_expression** `!pCharA`
- [L3232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3232) **unary_expression** `!pCharB`
- [L3235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3235) **assignment_expression** `NetMsgFB.emTYPE = EMCONFT_PARTY`
- [L3236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3236) **assignment_expression** `NetMsgFB.dwID = pNetMsg->dwPARTY_A`
- [L3237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3237) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3239) **call_expression** `GLGaeaServer::GetInstance()`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3239) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( pCharA->m_dwClientID, &NetMsgFB )`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3239) **if_statement** `if ( pCharA )`
- [L3240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3240) **call_expression** `GLGaeaServer::GetInstance()`
- [L3240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3240) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( pCharB->m_dwClientID, &NetMsgFB )`
- [L3240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3240) **if_statement** `if ( pCharB )`
- [L3242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3242) **return_statement** `return FALSE;`
- [L3246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3246) **assignment_expression** `NetMsgCheckMbr.sMapID = pNetMsg->sMapID`
- [L3247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3247) **assignment_expression** `NetMsgCheckMbr.dwPARTY_A = pNetMsg->dwPARTY_A`
- [L3248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3248) **assignment_expression** `NetMsgCheckMbr.dwPARTY_B = pNetMsg->dwPARTY_B`
- [L3249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3249) **assignment_expression** `NetMsgCheckMbr.sOption = pNetMsg->sOption`
- [L3250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3250) **assignment_expression** `NetMsgCheckMbr.vPosition = ( pCharA->m_vPos + pCharB->m_vPos ) / 2.0f`
- [L3250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3250) **binary_expression** `( pCharA->m_vPos + pCharB->m_vPos ) / 2.0f`
- [L3250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3250) **binary_expression** `pCharA->m_vPos + pCharB->m_vPos`
- [L3252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3252) **init_declarator** `bSCHOOL_CONFT_LEVEL(true)`
- [L3253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3253) **init_declarator** `nCheck(0)`
- [L3256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3256) **assignment_expression** `iter = pPartyA->m_cMEMBER.begin()`
- [L3256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3256) **call_expression** `pPartyA->m_cMEMBER.begin()`
- [L3257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3257) **assignment_expression** `end = pPartyA->m_cMEMBER.end()`
- [L3257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3257) **call_expression** `pPartyA->m_cMEMBER.end()`
- [L3258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3258) **binary_expression** `iter!=end`
- [L3258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3258) **for_statement** `for ( ; iter!=end; ++iter )`
- [L3258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3258) **update_expression** `++iter`
- [L3260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3260) **call_expression** `GetChar ( (*iter).first )`
- [L3260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3260) **init_declarator** `* pMember = GetChar ( (*iter).first )`
- [L3261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3261) **continue_statement** `continue;`
- [L3261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3261) **if_statement** `if ( !pMember )`
- [L3261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3261) **unary_expression** `!pMember`
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3262) **binary_expression** `pNetMsg->sMapID!=pMember->m_sMapID`
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3262) **continue_statement** `continue;`
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3262) **if_statement** `if ( pNetMsg->sMapID!=pMember->m_sMapID )`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3264) **assignment_expression** `bSCHOOL_CONFT_LEVEL = false`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3264) **binary_expression** `pMember->m_wLevel < GLCONST_CHAR::wCONFRONT_SCHOOL_LIMIT_LEVEL`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3264) **if_statement** `if ( pMember->m_wLevel < GLCONST_CHAR::wCONFRONT_SCHOOL_LIMIT_LEVEL )`
- [L3266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3266) **binary_expression** `pMember->m_vPos - NetMsgCheckMbr.vPosition`
- [L3266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3266) **init_declarator** `vDistance = pMember->m_vPos - NetMsgCheckMbr.vPosition`
- [L3267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3267) **call_expression** `D3DXVec3Length ( &vDistance )`
- [L3267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3267) **init_declarator** `fDistance = D3DXVec3Length ( &vDistance )`
- [L3269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3269) **binary_expression** `fDistance < GLCONST_CHAR::fCONFRONT_PY_DIST`
- [L3269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3269) **if_statement** `if ( fDistance < GLCONST_CHAR::fCONFRONT_PY_DIST )`
- [L3271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3271) **assignment_expression** `NetMsgCheckMbr.dwPARTY_A_MEMBER[nCheck++] = pMember->m_dwGaeaID`
- [L3271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3271) **update_expression** `nCheck++`
- [L3275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3275) **assignment_expression** `nCheck = 0`
- [L3276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3276) **assignment_expression** `iter = pPartyB->m_cMEMBER.begin()`
- [L3276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3276) **call_expression** `pPartyB->m_cMEMBER.begin()`
- [L3277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3277) **assignment_expression** `end = pPartyB->m_cMEMBER.end()`
- [L3277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3277) **call_expression** `pPartyB->m_cMEMBER.end()`
- [L3278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3278) **binary_expression** `iter!=end`
- [L3278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3278) **for_statement** `for ( ; iter!=end; ++iter )`
- [L3278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3278) **update_expression** `++iter`
- [L3280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3280) **call_expression** `GetChar ( (*iter).first )`
- [L3280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3280) **init_declarator** `* pMember = GetChar ( (*iter).first )`
- [L3281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3281) **continue_statement** `continue;`
- [L3281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3281) **if_statement** `if ( !pMember )`
- [L3281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3281) **unary_expression** `!pMember`
- [L3282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3282) **binary_expression** `pNetMsg->sMapID!=pMember->m_sMapID`
- [L3282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3282) **continue_statement** `continue;`
- [L3282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3282) **if_statement** `if ( pNetMsg->sMapID!=pMember->m_sMapID )`
- [L3284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3284) **assignment_expression** `bSCHOOL_CONFT_LEVEL = false`
- [L3284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3284) **binary_expression** `pMember->m_wLevel < GLCONST_CHAR::wCONFRONT_SCHOOL_LIMIT_LEVEL`
- [L3284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3284) **if_statement** `if ( pMember->m_wLevel < GLCONST_CHAR::wCONFRONT_SCHOOL_LIMIT_LEVEL )`
- [L3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3286) **binary_expression** `pMember->m_vPos - NetMsgCheckMbr.vPosition`
- [L3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3286) **init_declarator** `vDistance = pMember->m_vPos - NetMsgCheckMbr.vPosition`
- [L3287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3287) **call_expression** `D3DXVec3Length ( &vDistance )`
- [L3287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3287) **init_declarator** `fDistance = D3DXVec3Length ( &vDistance )`
- [L3289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3289) **binary_expression** `fDistance < GLCONST_CHAR::fCONFRONT_PY_DIST`
- [L3289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3289) **if_statement** `if ( fDistance < GLCONST_CHAR::fCONFRONT_PY_DIST )`
- [L3291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3291) **assignment_expression** `NetMsgCheckMbr.dwPARTY_B_MEMBER[nCheck++] = pMember->m_dwGaeaID`
- [L3291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3291) **update_expression** `nCheck++`
- [L3295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3295) **assignment_expression** `NetMsgCheckMbr.sOption.bSCHOOL = bSCHOOL_CONFT_LEVEL`
- [L3297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3297) **call_expression** `SENDTOAGENT ( &NetMsgCheckMbr )`
- [L3299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3299) **return_statement** `return TRUE;`


### GLGaeaServer::RequestConfrontParty — [L3302–3453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3302-L3453)

`BOOL GLGaeaServer::RequestConfrontParty ( GLMSG::SNETPC_CONFRONTPTY_START2_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3304) **init_declarator** `&sMapID = pNetMsg->sMapID`
- [L3306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3306) **call_expression** `GetByMapID ( sMapID )`
- [L3306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3306) **init_declarator** `* pLandMan = GetByMapID ( sMapID )`
- [L3307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3307) **if_statement** `if ( !pLandMan )`
- [L3307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3307) **return_statement** `return FALSE;`
- [L3307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3307) **unary_expression** `!pLandMan`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3309) **call_expression** `GetParty ( pNetMsg->dwPARTY_A )`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3309) **init_declarator** `* pPartyA = GetParty ( pNetMsg->dwPARTY_A )`
- [L3310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3310) **if_statement** `if ( !pPartyA )`
- [L3310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3310) **return_statement** `return FALSE;`
- [L3310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3310) **unary_expression** `!pPartyA`
- [L3312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3312) **call_expression** `GetParty ( pNetMsg->dwPARTY_B )`
- [L3312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3312) **init_declarator** `* pPartyB = GetParty ( pNetMsg->dwPARTY_B )`
- [L3313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3313) **if_statement** `if ( !pPartyB )`
- [L3313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3313) **return_statement** `return FALSE;`
- [L3313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3313) **unary_expression** `!pPartyB`
- [L3315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3315) **call_expression** `GetChar(pPartyA->m_dwMASTER)`
- [L3315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3315) **init_declarator** `* pCharA = GetChar(pPartyA->m_dwMASTER)`
- [L3316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3316) **call_expression** `GetChar(pPartyB->m_dwMASTER)`
- [L3316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3316) **init_declarator** `* pCharB = GetChar(pPartyB->m_dwMASTER)`
- [L3318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3318) **binary_expression** `!pCharA \|\| !pCharB`
- [L3318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3318) **if_statement** `if ( !pCharA \|\| !pCharB )`
- [L3318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3318) **unary_expression** `!pCharA`
- [L3318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3318) **unary_expression** `!pCharB`
- [L3321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3321) **assignment_expression** `NetMsgFB.emTYPE = EMCONFT_PARTY`
- [L3322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3322) **assignment_expression** `NetMsgFB.dwID = pNetMsg->dwPARTY_A`
- [L3323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3323) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L3325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3325) **call_expression** `GLGaeaServer::GetInstance()`
- [L3325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3325) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( pCharA->m_dwClientID, &NetMsgFB )`
- [L3325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3325) **if_statement** `if ( pCharA )`
- [L3326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3326) **call_expression** `GLGaeaServer::GetInstance()`
- [L3326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3326) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( pCharB->m_dwClientID, &NetMsgFB )`
- [L3326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3326) **if_statement** `if ( pCharB )`
- [L3328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3328) **return_statement** `return FALSE;`
- [L3331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3331) **init_declarator** `vPosition = pNetMsg->vPos`
- [L3334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3334) **init_declarator** `wSCHOOL_A(0)`
- [L3335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3335) **init_declarator** `wSCHOOL_B(0)`
- [L3336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3336) **if_statement** `if ( pNetMsg->sOption.bSCHOOL )`
- [L3338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3338) **assignment_expression** `wSCHOOL_A = pCharA->m_wSchool`
- [L3339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3339) **assignment_expression** `wSCHOOL_B = pCharB->m_wSchool`
- [L3344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3344) **assignment_expression** `pPartyA->m_sconftOPTION = pNetMsg->sOption`
- [L3345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3345) **assignment_expression** `pPartyA->m_dwconftPARTYID = pNetMsg->dwPARTY_B`
- [L3348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3348) **assignment_expression** `sNetMsgClt.dwconftPARTY = pNetMsg->dwPARTY_B`
- [L3349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3349) **binary_expression** `sizeof(DWORD)*MAXPARTY`
- [L3349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3349) **call_expression** `memcpy ( sNetMsgClt.dwCONFRONT_MY_MEMBER, pNetMsg->dwPARTY_A_MEMBER, sizeof(DWORD)*MAXPARTY )`
- [L3349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3349) **sizeof_expression** `sizeof(DWORD)`
- [L3350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3350) **binary_expression** `sizeof(DWORD)*MAXPARTY`
- [L3350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3350) **call_expression** `memcpy ( sNetMsgClt.dwCONFRONT_TAR_MEMBER, pNetMsg->dwPARTY_B_MEMBER, sizeof(DWORD)*MAXPARTY )`
- [L3350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3350) **sizeof_expression** `sizeof(DWORD)`
- [L3351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3351) **assignment_expression** `sNetMsgClt.vPosition = vPosition`
- [L3352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3352) **assignment_expression** `sNetMsgClt.sOption = pNetMsg->sOption`
- [L3353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3353) **assignment_expression** `sNetMsgClt.sOption.wMY_SCHOOL = wSCHOOL_A`
- [L3354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3354) **assignment_expression** `sNetMsgClt.sOption.wTAR_SCHOOL = wSCHOOL_B`
- [L3356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3356) **if_statement** `if ( pCharB )`
- [L3358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3358) **binary_expression** `CHR_ID_LENGTH+1`
- [L3358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3358) **call_expression** `StringCbCopy(sNetMsgClt.szName, CHR_ID_LENGTH+1, pCharB->m_szName)`
- [L3361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3361) **init_declarator** `i(0)`
- [L3362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3362) **init_declarator** `dwMember = 0`
- [L3363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3363) **init_declarator** `* pChar = NULL`
- [L3364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3364) **assignment_expression** `i=0`
- [L3364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3364) **binary_expression** `i<MAXPARTY`
- [L3364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3364) **for_statement** `for ( i=0; i<MAXPARTY; ++i )`
- [L3364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3364) **update_expression** `++i`
- [L3366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3366) **assignment_expression** `dwMember = pNetMsg->dwPARTY_A_MEMBER[i]`
- [L3367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3367) **binary_expression** `GAEAID_NULL==dwMember`
- [L3367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3367) **continue_statement** `continue;`
- [L3367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3367) **if_statement** `if ( GAEAID_NULL==dwMember )`
- [L3368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3368) **assignment_expression** `pChar = GetChar ( dwMember )`
- [L3368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3368) **call_expression** `GetChar ( dwMember )`
- [L3369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3369) **if_statement** `if ( !pChar )`
- [L3369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3369) **unary_expression** `!pChar`
- [L3371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3371) **continue_statement** `continue;`
- [L3375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3375) **call_expression** `pPartyA->MBR_CONFRONT_JOIN ( dwMember )`
- [L3377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3377) **call_expression** `pChar->m_sCONFTING.RESET()`
- [L3378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3378) **assignment_expression** `pChar->m_sCONFTING.emTYPE = EMCONFT_PARTY`
- [L3379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3379) **assignment_expression** `pChar->m_sCONFTING.dwTAR_ID = pPartyA->m_dwconftPARTYID`
- [L3380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3380) **assignment_expression** `pChar->m_sCONFTING.vPosition = vPosition`
- [L3381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3381) **assignment_expression** `pChar->m_sCONFTING.sOption = pNetMsg->sOption`
- [L3385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3385) **call_expression** `SENDTOCLIENT ( pChar->m_dwClientID, &sNetMsgClt )`
- [L3389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3389) **call_expression** `pChar->DelPlayHostile()`
- [L3393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3393) **call_expression** `pChar->DoConftStateBackup()`
- [L3400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3400) **assignment_expression** `pPartyB->m_sconftOPTION = pNetMsg->sOption`
- [L3401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3401) **assignment_expression** `pPartyB->m_dwconftPARTYID = pNetMsg->dwPARTY_A`
- [L3403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3403) **assignment_expression** `sNetMsgClt.dwconftPARTY = pNetMsg->dwPARTY_A`
- [L3404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3404) **binary_expression** `sizeof(DWORD)*MAXPARTY`
- [L3404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3404) **call_expression** `memcpy ( sNetMsgClt.dwCONFRONT_MY_MEMBER, pNetMsg->dwPARTY_B_MEMBER, sizeof(DWORD)*MAXPARTY )`
- [L3404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3404) **sizeof_expression** `sizeof(DWORD)`
- [L3405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3405) **binary_expression** `sizeof(DWORD)*MAXPARTY`
- [L3405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3405) **call_expression** `memcpy ( sNetMsgClt.dwCONFRONT_TAR_MEMBER, pNetMsg->dwPARTY_A_MEMBER, sizeof(DWORD)*MAXPARTY )`
- [L3405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3405) **sizeof_expression** `sizeof(DWORD)`
- [L3406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3406) **assignment_expression** `sNetMsgClt.vPosition = vPosition`
- [L3407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3407) **assignment_expression** `sNetMsgClt.sOption = pNetMsg->sOption`
- [L3408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3408) **assignment_expression** `sNetMsgClt.sOption.wMY_SCHOOL = wSCHOOL_B`
- [L3409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3409) **assignment_expression** `sNetMsgClt.sOption.wTAR_SCHOOL = wSCHOOL_A`
- [L3411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3411) **if_statement** `if ( pCharA )`
- [L3413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3413) **binary_expression** `CHR_ID_LENGTH+1`
- [L3413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3413) **call_expression** `StringCbCopy(sNetMsgClt.szName, CHR_ID_LENGTH+1, pCharA->m_szName)`
- [L3416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3416) **assignment_expression** `i=0`
- [L3416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3416) **binary_expression** `i<MAXPARTY`
- [L3416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3416) **for_statement** `for ( i=0; i<MAXPARTY; ++i )`
- [L3416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3416) **update_expression** `++i`
- [L3418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3418) **assignment_expression** `dwMember = pNetMsg->dwPARTY_B_MEMBER[i]`
- [L3419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3419) **binary_expression** `GAEAID_NULL==dwMember`
- [L3419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3419) **continue_statement** `continue;`
- [L3419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3419) **if_statement** `if ( GAEAID_NULL==dwMember )`
- [L3420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3420) **assignment_expression** `pChar = GetChar ( dwMember )`
- [L3420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3420) **call_expression** `GetChar ( dwMember )`
- [L3421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3421) **if_statement** `if ( !pChar )`
- [L3421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3421) **unary_expression** `!pChar`
- [L3423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3423) **continue_statement** `continue;`
- [L3427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3427) **call_expression** `pPartyB->MBR_CONFRONT_JOIN ( dwMember )`
- [L3429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3429) **call_expression** `pChar->m_sCONFTING.RESET()`
- [L3430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3430) **assignment_expression** `pChar->m_sCONFTING.emTYPE = EMCONFT_PARTY`
- [L3431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3431) **assignment_expression** `pChar->m_sCONFTING.dwTAR_ID = pPartyB->m_dwconftPARTYID`
- [L3432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3432) **assignment_expression** `pChar->m_sCONFTING.vPosition = vPosition`
- [L3433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3433) **assignment_expression** `pChar->m_sCONFTING.sOption = pNetMsg->sOption`
- [L3437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3437) **call_expression** `SENDTOCLIENT ( pChar->m_dwClientID, &sNetMsgClt )`
- [L3441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3441) **call_expression** `pChar->DelPlayHostile()`
- [L3445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3445) **call_expression** `pChar->DoConftStateBackup()`
- [L3449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3449) **call_expression** `pPartyA->GETAVER_CONFT_LEVEL()`
- [L3449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3449) **init_declarator** `dwLevelA = pPartyA->GETAVER_CONFT_LEVEL()`
- [L3450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3450) **call_expression** `pPartyB->GETAVER_CONFT_LEVEL()`
- [L3450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3450) **init_declarator** `dwLevelB = pPartyB->GETAVER_CONFT_LEVEL()`
- [L3452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3452) **return_statement** `return TRUE;`


### GLGaeaServer::RequestConfrontPartyEnd — [L3455–3528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3455-L3528)

`BOOL GLGaeaServer::RequestConfrontPartyEnd ( GLMSG::SNETPC_CONFRONTPTY_END2_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3457) **binary_expression** `pNetMsg->dwPARTY_A!=PARTY_NULL`
- [L3457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3457) **binary_expression** `pNetMsg->dwPARTY_A!=PARTY_NULL && pNetMsg->dwPARTY_B!=PARTY_NULL`
- [L3457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3457) **binary_expression** `pNetMsg->dwPARTY_B!=PARTY_NULL`
- [L3457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3457) **if_statement** `if ( pNetMsg->dwPARTY_A!=PARTY_NULL && pNetMsg->dwPARTY_B!=PARTY_NULL )`
- [L3459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3459) **call_expression** `GetParty(pNetMsg->dwPARTY_A)`
- [L3459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3459) **init_declarator** `*pPartyA = GetParty(pNetMsg->dwPARTY_A)`
- [L3460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3460) **call_expression** `GetParty(pNetMsg->dwPARTY_B)`
- [L3460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3460) **init_declarator** `*pPartyB = GetParty(pNetMsg->dwPARTY_B)`
- [L3464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3464) **binary_expression** `pPartyA && pPartyB`
- [L3464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3464) **if_statement** `if ( pPartyA && pPartyB )`
- [L3466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3466) **init_declarator** `dwLevelA = pPartyA->m_dwconftMEMLEVEL`
- [L3467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3467) **init_declarator** `dwLevelB = pPartyB->m_dwconftMEMLEVEL`
- [L3468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3468) **init_declarator** `sOption = pPartyB->m_sconftOPTION`
- [L3470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3470) **init_declarator** `fLIFE_P_A(0)`
- [L3470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3470) **init_declarator** `fLIFE_P_B(0)`
- [L3472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3472) **binary_expression** `GLCONST_CHAR::nCONFRONT_WIN_LP!=0`
- [L3472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3472) **binary_expression** `GLCONST_CHAR::nCONFRONT_WIN_LP!=0 && GLCONST_CHAR::nCONFRONT_LOSS_LP`
- [L3472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3472) **if_statement** `if ( GLCONST_CHAR::nCONFRONT_WIN_LP!=0 && GLCONST_CHAR::nCONFRONT_LOSS_LP )`
- [L3474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3474) **binary_expression** `pNetMsg->emEND_A==EMCONFRONT_END_PWIN`
- [L3474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3474) **if_statement** `if ( pNetMsg->emEND_A==EMCONFRONT_END_PWIN )`
- [L3476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3476) **binary_expression** `(dwLevelB-dwLevelA)/2.0f`
- [L3476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3476) **binary_expression** `GLCONST_CHAR::nCONFRONT_WIN_LP + (dwLevelB-dwLevelA)/2.0f`
- [L3476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3476) **binary_expression** `dwLevelB-dwLevelA`
- [L3476–3477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3476-L3477) **assignment_expression** `fLIFE_P_A = GLCONST_CHAR::nCONFRONT_WIN_LP + (dwLevelB-dwLevelA)/2.0f + (sOption.fTAR_HP_RATE-sOption.fHP_RATE)`
- [L3476–3477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3476-L3477) **binary_expression** `GLCONST_CHAR::nCONFRONT_WIN_LP + (dwLevelB-dwLevelA)/2.0f + (sOption.fTAR_HP_RATE-sOption.fHP_RATE)`
- [L3477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3477) **binary_expression** `sOption.fTAR_HP_RATE-sOption.fHP_RATE`
- [L3478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3478) **call_expression** `LIMIT ( fLIFE_P_A, 20.0f, 0.0f )`
- [L3480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3480) **binary_expression** `(dwLevelB-dwLevelA)/2.0f`
- [L3480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3480) **binary_expression** `GLCONST_CHAR::nCONFRONT_LOSS_LP - (dwLevelB-dwLevelA)/2.0f`
- [L3480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3480) **binary_expression** `dwLevelB-dwLevelA`
- [L3480–3481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3480-L3481) **assignment_expression** `fLIFE_P_B = GLCONST_CHAR::nCONFRONT_LOSS_LP - (dwLevelB-dwLevelA)/2.0f - (sOption.fTAR_HP_RATE-sOption.fHP_RATE)`
- [L3480–3481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3480-L3481) **binary_expression** `GLCONST_CHAR::nCONFRONT_LOSS_LP - (dwLevelB-dwLevelA)/2.0f - (sOption.fTAR_HP_RATE-sOption.fHP_RATE)`
- [L3481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3481) **binary_expression** `sOption.fTAR_HP_RATE-sOption.fHP_RATE`
- [L3482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3482) **call_expression** `LIMIT ( fLIFE_P_B, 0.0f, -20.0f )`
- [L3484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3484) **binary_expression** `pNetMsg->emEND_B==EMCONFRONT_END_PWIN`
- [L3484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3484) **if_statement** `if ( pNetMsg->emEND_B==EMCONFRONT_END_PWIN )`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3486) **binary_expression** `(dwLevelA-dwLevelB)/2.0f`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3486) **binary_expression** `GLCONST_CHAR::nCONFRONT_WIN_LP + (dwLevelA-dwLevelB)/2.0f`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3486) **binary_expression** `dwLevelA-dwLevelB`
- [L3486–3487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3486-L3487) **assignment_expression** `fLIFE_P_B = GLCONST_CHAR::nCONFRONT_WIN_LP + (dwLevelA-dwLevelB)/2.0f + (sOption.fHP_RATE-sOption.fTAR_HP_RATE)`
- [L3486–3487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3486-L3487) **binary_expression** `GLCONST_CHAR::nCONFRONT_WIN_LP + (dwLevelA-dwLevelB)/2.0f + (sOption.fHP_RATE-sOption.fTAR_HP_RATE)`
- [L3487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3487) **binary_expression** `sOption.fHP_RATE-sOption.fTAR_HP_RATE`
- [L3488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3488) **call_expression** `LIMIT ( fLIFE_P_B, 20.0f, 0.0f )`
- [L3490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3490) **binary_expression** `(dwLevelA-dwLevelB)/2.0f`
- [L3490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3490) **binary_expression** `GLCONST_CHAR::nCONFRONT_LOSS_LP - (dwLevelA-dwLevelB)/2.0f`
- [L3490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3490) **binary_expression** `dwLevelA-dwLevelB`
- [L3490–3491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3490-L3491) **assignment_expression** `fLIFE_P_A = GLCONST_CHAR::nCONFRONT_LOSS_LP - (dwLevelA-dwLevelB)/2.0f - (sOption.fHP_RATE-sOption.fTAR_HP_RATE)`
- [L3490–3491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3490-L3491) **binary_expression** `GLCONST_CHAR::nCONFRONT_LOSS_LP - (dwLevelA-dwLevelB)/2.0f - (sOption.fHP_RATE-sOption.fTAR_HP_RATE)`
- [L3491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3491) **binary_expression** `sOption.fHP_RATE-sOption.fTAR_HP_RATE`
- [L3492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3492) **call_expression** `LIMIT ( fLIFE_P_A, 0.0f, -20.0f )`
- [L3496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3496) **call_expression** `pPartyA->RECEIVELIVINGPOINT ( (int)fLIFE_P_A )`
- [L3496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3496) **cast_expression** `(int)fLIFE_P_A`
- [L3497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3497) **call_expression** `pPartyB->RECEIVELIVINGPOINT ( (int)fLIFE_P_B )`
- [L3497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3497) **cast_expression** `(int)fLIFE_P_B`
- [L3501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3501) **if_statement** `if ( pPartyA )`
- [L3503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3503) **binary_expression** `pNetMsg->emEND_A==EMCONFRONT_END_PWIN`
- [L3503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3503) **call_expression** `pPartyA->RECEIVELIVINGPOINT ( 0 )`
- [L3503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3503) **if_statement** `if ( pNetMsg->emEND_A==EMCONFRONT_END_PWIN )`
- [L3504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3504) **call_expression** `pPartyA->RECEIVELIVINGPOINT ( 0 )`
- [L3507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3507) **if_statement** `if ( pPartyB )`
- [L3509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3509) **binary_expression** `pNetMsg->emEND_B==EMCONFRONT_END_PWIN`
- [L3509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3509) **call_expression** `pPartyB->RECEIVELIVINGPOINT ( 0 )`
- [L3509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3509) **if_statement** `if ( pNetMsg->emEND_B==EMCONFRONT_END_PWIN )`
- [L3510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3510) **call_expression** `pPartyB->RECEIVELIVINGPOINT ( 0 )`
- [L3515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3515) **binary_expression** `pNetMsg->dwPARTY_A!=PARTY_NULL`
- [L3515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3515) **if_statement** `if ( pNetMsg->dwPARTY_A!=PARTY_NULL )`
- [L3517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3517) **call_expression** `GetParty(pNetMsg->dwPARTY_A)`
- [L3517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3517) **init_declarator** `*pParty = GetParty(pNetMsg->dwPARTY_A)`
- [L3518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3518) **call_expression** `pParty->RESET_CONFRONT(pNetMsg->emEND_A)`
- [L3518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3518) **if_statement** `if ( pParty )`
- [L3521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3521) **binary_expression** `pNetMsg->dwPARTY_B!=PARTY_NULL`
- [L3521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3521) **if_statement** `if ( pNetMsg->dwPARTY_B!=PARTY_NULL )`
- [L3523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3523) **call_expression** `GetParty(pNetMsg->dwPARTY_B)`
- [L3523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3523) **init_declarator** `*pParty = GetParty(pNetMsg->dwPARTY_B)`
- [L3524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3524) **call_expression** `pParty->RESET_CONFRONT(pNetMsg->emEND_B)`
- [L3524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3524) **if_statement** `if ( pParty )`
- [L3527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3527) **return_statement** `return TRUE;`


### GLGaeaServer::RequestConfrontClubChkMbr — [L3530–3606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3530-L3606)

`BOOL GLGaeaServer::RequestConfrontClubChkMbr ( GLMSG::SNET_CONFRONTCLB_CHECKMBR_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3532) **init_declarator** `&sMapID = pNetMsg->sMapID`
- [L3534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3534) **call_expression** `GetByMapID ( sMapID )`
- [L3534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3534) **init_declarator** `* pLandMan = GetByMapID ( sMapID )`
- [L3535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3535) **if_statement** `if ( !pLandMan )`
- [L3535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3535) **return_statement** `return FALSE;`
- [L3535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3535) **unary_expression** `!pLandMan`
- [L3537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3537) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwCLUB_A )`
- [L3537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3537) **init_declarator** `* pClubA = m_cClubMan.GetClub ( pNetMsg->dwCLUB_A )`
- [L3538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3538) **if_statement** `if ( !pClubA )`
- [L3538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3538) **return_statement** `return FALSE;`
- [L3538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3538) **unary_expression** `!pClubA`
- [L3540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3540) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwCLUB_B )`
- [L3540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3540) **init_declarator** `* pClubB = m_cClubMan.GetClub ( pNetMsg->dwCLUB_B )`
- [L3541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3541) **if_statement** `if ( !pClubB )`
- [L3541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3541) **return_statement** `return FALSE;`
- [L3541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3541) **unary_expression** `!pClubB`
- [L3543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3543) **call_expression** `GetCharID(pClubA->m_dwMasterID)`
- [L3543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3543) **init_declarator** `* pCharA = GetCharID(pClubA->m_dwMasterID)`
- [L3544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3544) **call_expression** `GetCharID(pClubB->m_dwMasterID)`
- [L3544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3544) **init_declarator** `* pCharB = GetCharID(pClubB->m_dwMasterID)`
- [L3546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3546) **binary_expression** `!pCharA \|\| !pCharB`
- [L3546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3546) **if_statement** `if ( !pCharA \|\| !pCharB )`
- [L3546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3546) **unary_expression** `!pCharA`
- [L3546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3546) **unary_expression** `!pCharB`
- [L3549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3549) **assignment_expression** `NetMsgFB.emTYPE = EMCONFT_GUILD`
- [L3550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3550) **assignment_expression** `NetMsgFB.dwID = pNetMsg->dwCLUB_A`
- [L3551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3551) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L3553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3553) **call_expression** `GLGaeaServer::GetInstance()`
- [L3553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3553) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( pCharA->m_dwClientID, &NetMsgFB )`
- [L3553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3553) **if_statement** `if ( pCharA )`
- [L3554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3554) **call_expression** `GLGaeaServer::GetInstance()`
- [L3554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3554) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( pCharB->m_dwClientID, &NetMsgFB )`
- [L3554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3554) **if_statement** `if ( pCharB )`
- [L3556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3556) **return_statement** `return FALSE;`
- [L3560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3560) **assignment_expression** `NetMsgCheckMbr.sMapID = pNetMsg->sMapID`
- [L3561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3561) **assignment_expression** `NetMsgCheckMbr.dwCLUB_A = pNetMsg->dwCLUB_A`
- [L3562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3562) **assignment_expression** `NetMsgCheckMbr.dwCLUB_B = pNetMsg->dwCLUB_B`
- [L3563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3563) **assignment_expression** `NetMsgCheckMbr.sOption = pNetMsg->sOption`
- [L3564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3564) **assignment_expression** `NetMsgCheckMbr.vPosition = ( pCharA->m_vPos + pCharB->m_vPos ) / 2.0f`
- [L3564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3564) **binary_expression** `( pCharA->m_vPos + pCharB->m_vPos ) / 2.0f`
- [L3564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3564) **binary_expression** `pCharA->m_vPos + pCharB->m_vPos`
- [L3566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3566) **init_declarator** `bSCHOOL_CONFT_LEVEL(true)`
- [L3569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3569) **assignment_expression** `pos = pClubA->m_mapMembers.begin()`
- [L3569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3569) **call_expression** `pClubA->m_mapMembers.begin()`
- [L3570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3570) **assignment_expression** `end = pClubA->m_mapMembers.end()`
- [L3570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3570) **call_expression** `pClubA->m_mapMembers.end()`
- [L3571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3571) **binary_expression** `NetMsgCheckMbr.dwCLUB_A_NUM < EMMAX_CLUB_NUM`
- [L3571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3571) **binary_expression** `pos!=end`
- [L3571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3571) **binary_expression** `pos!=end && NetMsgCheckMbr.dwCLUB_A_NUM < EMMAX_CLUB_NUM`
- [L3571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3571) **for_statement** `for ( ; pos!=end && NetMsgCheckMbr.dwCLUB_A_NUM < EMMAX_CLUB_NUM; ++pos )`
- [L3571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3571) **update_expression** `++pos`
- [L3573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3573) **call_expression** `GetCharID ( (*pos).first )`
- [L3573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3573) **init_declarator** `* pMember = GetCharID ( (*pos).first )`
- [L3574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3574) **continue_statement** `continue;`
- [L3574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3574) **if_statement** `if ( !pMember )`
- [L3574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3574) **unary_expression** `!pMember`
- [L3575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3575) **binary_expression** `pNetMsg->sMapID!=pMember->m_sMapID`
- [L3575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3575) **continue_statement** `continue;`
- [L3575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3575) **if_statement** `if ( pNetMsg->sMapID!=pMember->m_sMapID )`
- [L3577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3577) **binary_expression** `pMember->m_vPos - NetMsgCheckMbr.vPosition`
- [L3577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3577) **init_declarator** `vDistance = pMember->m_vPos - NetMsgCheckMbr.vPosition`
- [L3578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3578) **call_expression** `D3DXVec3Length ( &vDistance )`
- [L3578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3578) **init_declarator** `fDistance = D3DXVec3Length ( &vDistance )`
- [L3580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3580) **binary_expression** `fDistance < GLCONST_CHAR::fCONFRONT_CLB_DIST`
- [L3580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3580) **if_statement** `if ( fDistance < GLCONST_CHAR::fCONFRONT_CLB_DIST )`
- [L3582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3582) **assignment_expression** `NetMsgCheckMbr.dwCLUB_A_MEMBER[NetMsgCheckMbr.dwCLUB_A_NUM++] = pMember->m_dwCharID`
- [L3582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3582) **update_expression** `NetMsgCheckMbr.dwCLUB_A_NUM++`
- [L3586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3586) **assignment_expression** `pos = pClubB->m_mapMembers.begin()`
- [L3586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3586) **call_expression** `pClubB->m_mapMembers.begin()`
- [L3587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3587) **assignment_expression** `end = pClubB->m_mapMembers.end()`
- [L3587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3587) **call_expression** `pClubB->m_mapMembers.end()`
- [L3588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3588) **binary_expression** `NetMsgCheckMbr.dwCLUB_B_NUM < EMMAX_CLUB_NUM`
- [L3588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3588) **binary_expression** `pos!=end`
- [L3588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3588) **binary_expression** `pos!=end && NetMsgCheckMbr.dwCLUB_B_NUM < EMMAX_CLUB_NUM`
- [L3588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3588) **for_statement** `for ( ; pos!=end && NetMsgCheckMbr.dwCLUB_B_NUM < EMMAX_CLUB_NUM; ++pos )`
- [L3588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3588) **update_expression** `++pos`
- [L3590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3590) **call_expression** `GetCharID ( (*pos).first )`
- [L3590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3590) **init_declarator** `* pMember = GetCharID ( (*pos).first )`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3591) **continue_statement** `continue;`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3591) **if_statement** `if ( !pMember )`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3591) **unary_expression** `!pMember`
- [L3592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3592) **binary_expression** `pNetMsg->sMapID!=pMember->m_sMapID`
- [L3592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3592) **continue_statement** `continue;`
- [L3592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3592) **if_statement** `if ( pNetMsg->sMapID!=pMember->m_sMapID )`
- [L3594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3594) **binary_expression** `pMember->m_vPos - NetMsgCheckMbr.vPosition`
- [L3594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3594) **init_declarator** `vDistance = pMember->m_vPos - NetMsgCheckMbr.vPosition`
- [L3595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3595) **call_expression** `D3DXVec3Length ( &vDistance )`
- [L3595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3595) **init_declarator** `fDistance = D3DXVec3Length ( &vDistance )`
- [L3597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3597) **binary_expression** `fDistance < GLCONST_CHAR::fCONFRONT_CLB_DIST`
- [L3597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3597) **if_statement** `if ( fDistance < GLCONST_CHAR::fCONFRONT_CLB_DIST )`
- [L3599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3599) **assignment_expression** `NetMsgCheckMbr.dwCLUB_B_MEMBER[NetMsgCheckMbr.dwCLUB_B_NUM++] = pMember->m_dwCharID`
- [L3599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3599) **update_expression** `NetMsgCheckMbr.dwCLUB_B_NUM++`
- [L3603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3603) **call_expression** `SENDTOAGENT ( &NetMsgCheckMbr )`
- [L3605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3605) **return_statement** `return TRUE;`


### GLGaeaServer::RequestConfrontClub — [L3608–3741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3608-L3741)

`BOOL GLGaeaServer::RequestConfrontClub ( GLMSG::SNETPC_CONFRONTCLB_START2_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3610) **init_declarator** `&sMapID = pNetMsg->sMapID`
- [L3612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3612) **call_expression** `GetByMapID ( sMapID )`
- [L3612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3612) **init_declarator** `* pLandMan = GetByMapID ( sMapID )`
- [L3613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3613) **if_statement** `if ( !pLandMan )`
- [L3613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3613) **return_statement** `return FALSE;`
- [L3613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3613) **unary_expression** `!pLandMan`
- [L3615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3615) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwCLUB_A )`
- [L3615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3615) **init_declarator** `* pClubA = m_cClubMan.GetClub ( pNetMsg->dwCLUB_A )`
- [L3616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3616) **if_statement** `if ( !pClubA )`
- [L3616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3616) **return_statement** `return FALSE;`
- [L3616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3616) **unary_expression** `!pClubA`
- [L3618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3618) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwCLUB_B )`
- [L3618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3618) **init_declarator** `* pClubB = m_cClubMan.GetClub ( pNetMsg->dwCLUB_B )`
- [L3619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3619) **if_statement** `if ( !pClubB )`
- [L3619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3619) **return_statement** `return FALSE;`
- [L3619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3619) **unary_expression** `!pClubB`
- [L3621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3621) **call_expression** `GetCharID(pClubA->m_dwMasterID)`
- [L3621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3621) **init_declarator** `* pCharA = GetCharID(pClubA->m_dwMasterID)`
- [L3622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3622) **call_expression** `GetCharID(pClubB->m_dwMasterID)`
- [L3622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3622) **init_declarator** `* pCharB = GetCharID(pClubB->m_dwMasterID)`
- [L3624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3624) **binary_expression** `!pCharA \|\| !pCharB`
- [L3624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3624) **if_statement** `if ( !pCharA \|\| !pCharB )`
