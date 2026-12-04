# RanSource/Lib_Client/G-Logic/GLChar.cpp — part 7

[Back to file index](GLChar.cpp.md)

- [L6247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6247) **call_expression** `PKIncreaseDeath( pCHAR->m_dwCharID )`
- [L6249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6249) **binary_expression** `m_wLevel == GLCONST_CHAR::wMAX_LEVEL`
- [L6249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6249) **binary_expression** `m_wLevel == GLCONST_CHAR::wMAX_LEVEL && pCHAR->m_wLevel == m_wLevel`
- [L6249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6249) **binary_expression** `pCHAR->m_wLevel == m_wLevel`
- [L6249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6249) **if_statement** `if( m_wLevel == GLCONST_CHAR::wMAX_LEVEL && pCHAR->m_wLevel == m_wLevel )`
- [L6250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6250) **if_statement** `if ( m_pGLGaeaServer )`
- [L6251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6251) **call_expression** `m_pGLGaeaServer->PkRankAdd( m_dwCharID, pCHAR->m_dwCharID )`
- [L6254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6254) **binary_expression** `m_sMapID.wMainID == 211`
- [L6254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6254) **binary_expression** `m_sMapID.wMainID == 211 \|\| m_sMapID.wMainID == 212`
- [L6254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6254) **binary_expression** `m_sMapID.wMainID == 211 \|\| m_sMapID.wMainID == 212 \|\| m_sMapID.wMainID == 213`
- [L6254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6254) **binary_expression** `m_sMapID.wMainID == 211 \|\| m_sMapID.wMainID == 212 \|\| m_sMapID.wMainID == 213 \|\| m_sMapID.wMainID == 214`
- [L6254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6254) **binary_expression** `m_sMapID.wMainID == 212`
- [L6254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6254) **binary_expression** `m_sMapID.wMainID == 213`
- [L6254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6254) **binary_expression** `m_sMapID.wMainID == 214`
- [L6254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6254) **if_statement** `if( m_sMapID.wMainID == 211 \|\| m_sMapID.wMainID == 212 \|\| m_sMapID.wMainID == 213 \|\| m_sMapID.wMainID == 214 )`
- [L6255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6255) **binary_expression** `m_pGLGaeaServer->IsClubBattleStarted() && pCHAR->m_wLevel == m_wLevel`
- [L6255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6255) **binary_expression** `m_pGLGaeaServer->IsClubBattleStarted() && pCHAR->m_wLevel == m_wLevel && m_wLevel == GLCONST_CHAR::wMAX_LEVEL`
- [L6255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6255) **binary_expression** `m_wLevel == GLCONST_CHAR::wMAX_LEVEL`
- [L6255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6255) **binary_expression** `pCHAR->m_wLevel == m_wLevel`
- [L6255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6255) **call_expression** `m_pGLGaeaServer->IsClubBattleStarted()`
- [L6255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6255) **if_statement** `if ( m_pGLGaeaServer->IsClubBattleStarted() && pCHAR->m_wLevel == m_wLevel && m_wLevel == GLCONST_CHAR::wMAX_LEVEL )`
- [L6256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6256) **assignment_expression** `pCHAR->m_dwCWKill += 1`
- [L6257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6257) **assignment_expression** `m_dwCWDeath += 1`
- [L6263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6263) **call_expression** `DelPlayHostile()`
- [L6266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6266) **call_expression** `GenerateReward ()`
- [L6268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6268) **assignment_expression** `m_wObviousCount = 0`
- [L6271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6271) **binary_expression** `m_nDECEXP > 0`
- [L6271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6271) **if_statement** `if ( m_nDECEXP > 0 )`
- [L6273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6273) **call_expression** `ISREVIVE()`
- [L6273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6273) **conditional_expression** `ISREVIVE() ? true : false`
- [L6273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6273) **init_declarator** `bItemRebirth = ISREVIVE() ? true : false`
- [L6274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6274) **if_statement** `if ( bItemRebirth )`
- [L6277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6277) **call_expression** `GET_SLOT_ITEMDATA(SLOT_NECK)`
- [L6277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6277) **init_declarator** `* pITEM = GET_SLOT_ITEMDATA(SLOT_NECK)`
- [L6278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6278) **assignment_expression** `m_nDECEXP = 0`
- [L6278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6278) **call_expression** `pITEM->ISINSTANCE()`
- [L6278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6278) **if_statement** `if ( !pITEM->ISINSTANCE() )`
- [L6278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6278) **unary_expression** `!pITEM->ISINSTANCE()`
- [L6283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6283) **call_expression** `m_cDamageLog.clear()`
- [L6288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6288) **init_declarator** `emKILL = ID_MOB`
- [L6289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6289) **assignment_expression** `emKILL = ID_CHAR`
- [L6289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6289) **binary_expression** `m_sAssault.emCrow==CROW_PC`
- [L6289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6289) **if_statement** `if ( m_sAssault.emCrow==CROW_PC )`
- [L6291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6291) **call_expression** `GLITEMLMT::GetInstance()`
- [L6291–6300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6291-L6300) **call_expression** `GLITEMLMT::GetInstance().ReqAction ( m_dwCharID, // 당사자. EMLOGACT_DIE, // 행위. emKILL, dwKILL_ID, // 상대방. m_nDECEXP, // exp 0, // bright 0, // life 0 // money )`
- [L6304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6304) **call_expression** `DoQuestCheckLimitDie ()`
- [L6307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6307) **call_expression** `SetSTATE(EM_ACT_DIE)`
- [L6311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6311) **assignment_expression** `NetMsgBrd.emCrow = CROW_PC`
- [L6312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6312) **assignment_expression** `NetMsgBrd.dwID = m_dwGaeaID`
- [L6313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6313) **assignment_expression** `NetMsgBrd.emAction = GLAT_FALLING`
- [L6316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6316) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgBrd )`
- [L6316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6316) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBrd`
- [L6319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6319) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT ( m_dwClientID, (NET_MSG_GENERIC*) &NetMsgBrd )`
- [L6319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6319) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBrd`
- [L6322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6322) **call_expression** `TurnAction ( GLAT_FALLING )`
- [L6325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6325) **if_statement** `if ( GLCONST_CHAR::bBATTLEROYAL )`
- [L6327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6327) **call_expression** `SetSTATE(EM_REQ_VISIBLEOFF)`
- [L6332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6332) **assignment_expression** `NetMsgFld.dwActState = m_dwActState`
- [L6333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6333) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsgFld )`
- [L6337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6337) **call_expression** `m_pGLGaeaServer->GetPET ( m_dwPetGUID )`
- [L6337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6337) **init_declarator** `pMyPet = m_pGLGaeaServer->GetPET ( m_dwPetGUID )`
- [L6338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6338) **binary_expression** `pMyPet && pMyPet->IsValid ()`
- [L6338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6338) **call_expression** `pMyPet->IsValid ()`
- [L6338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6338) **if_statement** `if ( pMyPet && pMyPet->IsValid () )`
- [L6340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6340) **call_expression** `pMyPet->ReSetAllSTATE ()`
- [L6341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6341) **call_expression** `pMyPet->SetSTATE ( EM_PETACT_SAD )`
- [L6345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6345) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT ( m_dwClientID, &PetNetMsg )`
- [L6348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6348) **assignment_expression** `PetNetMsgBrd.dwGUID = pMyPet->m_dwGUID`
- [L6349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6349) **assignment_expression** `PetNetMsgBrd.dwOwner = m_dwGaeaID`
- [L6351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6351) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &PetNetMsgBrd )`
- [L6351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6351) **cast_expression** `(NET_MSG_GENERIC*) &PetNetMsgBrd`
- [L6357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6357) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L6357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6357) **for_statement** `for ( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L6357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6357) **init_declarator** `i=0`
- [L6357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6357) **update_expression** `++i`
- [L6359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6359) **call_expression** `m_pGLGaeaServer->GetSummon( m_dwSummonGUID_FLD[i] )`
- [L6359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6359) **init_declarator** `pMySummon = m_pGLGaeaServer->GetSummon( m_dwSummonGUID_FLD[i] )`
- [L6360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6360) **binary_expression** `pMySummon && pMySummon->IsValid()`
- [L6360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6360) **call_expression** `pMySummon->IsValid()`
- [L6360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6360) **if_statement** `if ( pMySummon && pMySummon->IsValid() )`
- [L6362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6362) **call_expression** `m_pGLGaeaServer->DropOutSummon ( m_dwSummonGUID_FLD[i] )`
- [L6367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6367) **assignment_expression** `m_bDeathTimer = TRUE`
- [L6368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6368) **assignment_expression** `m_fDeathTimer = 0.0f`
- [L6371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6371) **call_expression** `GLGaeaServer::GetInstance()`
- [L6371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6371) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( m_dwClientID, &NetMsgAg )`


### GLChar::TourchQItem — [L6375–6661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6375-L6661)

`HRESULT GLChar::TourchQItem ( DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6377) **call_expression** `m_pLandMan->GetItem ( dwGlobID )`
- [L6377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6377) **init_declarator** `pItemDrop = m_pLandMan->GetItem ( dwGlobID )`
- [L6378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6378) **if_statement** `if ( !pItemDrop )`
- [L6378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6378) **return_statement** `return S_FALSE;`
- [L6378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6378) **unary_expression** `!pItemDrop`
- [L6381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6381) **binary_expression** `!pItemDrop->bMobGen && !m_pLandMan->IsQBoxEnabled()`
- [L6381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6381) **call_expression** `m_pLandMan->IsQBoxEnabled()`
- [L6381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6381) **if_statement** `if ( !pItemDrop->bMobGen && !m_pLandMan->IsQBoxEnabled() )`
- [L6381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6381) **unary_expression** `!m_pLandMan->IsQBoxEnabled()`
- [L6381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6381) **unary_expression** `!pItemDrop->bMobGen`
- [L6383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6383) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", m_dwCharID, m_szName )`
- [L6384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6384) **return_statement** `return S_FALSE;`
- [L6388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6388) **call_expression** `GLItemMan::GetInstance()`
- [L6388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6388) **init_declarator** `& glItemMan = GLItemMan::GetInstance()`
- [L6390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6390) **call_expression** `glItemMan.GetItem(pItemDrop->sItemCustom.sNativeID)`
- [L6390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6390) **init_declarator** `*pItemData = glItemMan.GetItem(pItemDrop->sItemCustom.sNativeID)`
- [L6391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6391) **if_statement** `if ( !pItemData )`
- [L6391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6391) **return_statement** `return S_FALSE;`
- [L6391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6391) **unary_expression** `!pItemData`
- [L6393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6393) **call_expression** `pItemDrop->IsTakeItem(m_dwPartyID,m_dwGaeaID)`
- [L6393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6393) **if_statement** `if ( !pItemDrop->IsTakeItem(m_dwPartyID,m_dwGaeaID) )`
- [L6393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6393) **return_statement** `return S_FALSE;`
- [L6393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6393) **unary_expression** `!pItemDrop->IsTakeItem(m_dwPartyID,m_dwGaeaID)`
- [L6395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6395) **binary_expression** `pItemData->sBasicOp.emItemType!=ITEM_QITEM`
- [L6395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6395) **if_statement** `if ( pItemData->sBasicOp.emItemType!=ITEM_QITEM )`
- [L6395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6395) **return_statement** `return S_FALSE;`
- [L6397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6397) **init_declarator** `&sQUESTIONITEM = pItemData->sQuestionItem`
- [L6401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6401) **switch_statement** `switch ( sQUESTIONITEM.emType )`
- [L6403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6403) **case_statement** `case QUESTION_SPEED_UP`
- [L6404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6404) **case_statement** `case QUESTION_CRAZY`
- [L6405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6405) **case_statement** `case QUESTION_ATTACK_UP`
- [L6406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6406) **case_statement** `case QUESTION_EXP_UP`
- [L6407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6407) **case_statement** `case QUESTION_LUCKY`
- [L6408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6408) **case_statement** `case QUESTION_SPEED_UP_M`
- [L6409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6409) **case_statement** `case QUESTION_MADNESS`
- [L6410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6410) **case_statement** `case QUESTION_ATTACK_UP_M`
- [L6415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6415) **binary_expression** `m_pGLGaeaServer->m_nServiceProvider != SP_KOREA`
- [L6415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6415) **if_statement** `if ( m_pGLGaeaServer->m_nServiceProvider != SP_KOREA )`
- [L6417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6417) **binary_expression** `sQUESTIONITEM.emType == QUESTION_SPEED_UP_M`
- [L6417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6417) **if_statement** `if ( sQUESTIONITEM.emType == QUESTION_SPEED_UP_M \|\| sQUESTIONITEM.emType == QUESTION_MADNESS \|\| sQUESTIONITEM.emType == QUESTION_ATTACK_UP_M )`
- [L6417–6418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6417-L6418) **binary_expression** `sQUESTIONITEM.emType == QUESTION_SPEED_UP_M \|\| sQUESTIONITEM.emType == QUESTION_MADNESS`
- [L6417–6419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6417-L6419) **binary_expression** `sQUESTIONITEM.emType == QUESTION_SPEED_UP_M \|\| sQUESTIONITEM.emType == QUESTION_MADNESS \|\| sQUESTIONITEM.emType == QUESTION_ATTACK_UP_M`
- [L6418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6418) **binary_expression** `sQUESTIONITEM.emType == QUESTION_MADNESS`
- [L6419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6419) **binary_expression** `sQUESTIONITEM.emType == QUESTION_ATTACK_UP_M`
- [L6421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6421) **assignment_expression** `sNativeID = pItemData->sBasicOp.sNativeID`
- [L6425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6425) **assignment_expression** `sNativeID = glItemMan.GetRandomQItemID ( pItemDrop->sItemCustom.sNativeID )`
- [L6425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6425) **call_expression** `glItemMan.GetRandomQItemID ( pItemDrop->sItemCustom.sNativeID )`
- [L6430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6430) **assignment_expression** `sNativeID = glItemMan.GetRandomQItemID ( pItemDrop->sItemCustom.sNativeID )`
- [L6430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6430) **call_expression** `glItemMan.GetRandomQItemID ( pItemDrop->sItemCustom.sNativeID )`
- [L6433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6433) **call_expression** `m_pGLGaeaServer->GetParty(m_dwPartyID)`
- [L6433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6433) **init_declarator** `* pParty = m_pGLGaeaServer->GetParty(m_dwPartyID)`
- [L6436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6436) **binary_expression** `sNativeID == NATIVEID_NULL()`
- [L6436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6436) **call_expression** `NATIVEID_NULL()`
- [L6436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6436) **if_statement** `if ( sNativeID == NATIVEID_NULL() )`
- [L6438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6438) **if_statement** `if ( pParty )`
- [L6440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6440) **call_expression** `pParty->m_cMEMBER.begin()`
- [L6440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6440) **init_declarator** `pos = pParty->m_cMEMBER.begin()`
- [L6441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6441) **call_expression** `pParty->m_cMEMBER.end()`
- [L6441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6441) **init_declarator** `end = pParty->m_cMEMBER.end()`
- [L6442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6442) **binary_expression** `pos!=end`
- [L6442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6442) **for_statement** `for ( ; pos!=end; ++pos )`
- [L6442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6442) **update_expression** `++pos`
- [L6444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6444) **call_expression** `m_pGLGaeaServer->GetChar ( (*pos).first )`
- [L6444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6444) **init_declarator** `pCHAR = m_pGLGaeaServer->GetChar ( (*pos).first )`
- [L6445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6445) **continue_statement** `continue;`
- [L6445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6445) **if_statement** `if ( !pCHAR )`
- [L6445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6445) **unary_expression** `!pCHAR`
- [L6446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6446) **binary_expression** `pCHAR->m_sMapID!=m_sMapID`
- [L6446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6446) **continue_statement** `continue;`
- [L6446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6446) **if_statement** `if ( pCHAR->m_sMapID!=m_sMapID )`
- [L6448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6448) **binary_expression** `pCHAR->m_vPos - m_vPos`
- [L6448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6448) **init_declarator** `vDist = pCHAR->m_vPos - m_vPos`
- [L6449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6449) **call_expression** `D3DXVec3Length ( &vDist )`
- [L6449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6449) **init_declarator** `fDist = D3DXVec3Length ( &vDist )`
- [L6450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6450) **binary_expression** `MAX_VIEWRANGE < fDist`
- [L6450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6450) **continue_statement** `continue;`
- [L6450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6450) **if_statement** `if ( MAX_VIEWRANGE < fDist )`
- [L6453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6453) **call_expression** `pCHAR->RecieveQItemFact ( pItemDrop->sItemCustom.sNativeID, pItemDrop->bMobGen )`
- [L6459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6459) **call_expression** `RecieveQItemFact ( pItemDrop->sItemCustom.sNativeID, pItemDrop->bMobGen )`
- [L6464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6464) **call_expression** `glItemMan.GetItem( sNativeID )`
- [L6464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6464) **init_declarator** `*pItem = glItemMan.GetItem( sNativeID )`
- [L6465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6465) **if_statement** `if ( !pItem )`
- [L6465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6465) **return_statement** `return S_FALSE;`
- [L6465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6465) **unary_expression** `!pItem`
- [L6467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6467) **if_statement** `if ( pParty )`
- [L6469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6469) **call_expression** `pParty->m_cMEMBER.begin()`
- [L6469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6469) **init_declarator** `pos = pParty->m_cMEMBER.begin()`
- [L6470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6470) **call_expression** `pParty->m_cMEMBER.end()`
- [L6470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6470) **init_declarator** `end = pParty->m_cMEMBER.end()`
- [L6471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6471) **binary_expression** `pos!=end`
- [L6471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6471) **for_statement** `for ( ; pos!=end; ++pos )`
- [L6471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6471) **update_expression** `++pos`
- [L6473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6473) **call_expression** `m_pGLGaeaServer->GetChar ( (*pos).first )`
- [L6473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6473) **init_declarator** `pCHAR = m_pGLGaeaServer->GetChar ( (*pos).first )`
- [L6474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6474) **continue_statement** `continue;`
- [L6474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6474) **if_statement** `if ( !pCHAR )`
- [L6474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6474) **unary_expression** `!pCHAR`
- [L6475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6475) **binary_expression** `pCHAR->m_sMapID!=m_sMapID`
- [L6475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6475) **continue_statement** `continue;`
- [L6475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6475) **if_statement** `if ( pCHAR->m_sMapID!=m_sMapID )`
- [L6477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6477) **binary_expression** `pCHAR->m_vPos - m_vPos`
- [L6477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6477) **init_declarator** `vDist = pCHAR->m_vPos - m_vPos`
- [L6478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6478) **call_expression** `D3DXVec3Length ( &vDist )`
- [L6478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6478) **init_declarator** `fDist = D3DXVec3Length ( &vDist )`
- [L6479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6479) **binary_expression** `MAX_VIEWRANGE < fDist`
- [L6479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6479) **continue_statement** `continue;`
- [L6479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6479) **if_statement** `if ( MAX_VIEWRANGE < fDist )`
- [L6482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6482) **call_expression** `pCHAR->RecieveQItemFact ( sNativeID , pItemDrop->bMobGen)`
- [L6488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6488) **call_expression** `RecieveQItemFact ( sNativeID, pItemDrop->bMobGen )`
- [L6493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6493) **binary_expression** `m_sQITEMFACT.emType != QUESTION_NONE`
- [L6493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6493) **binary_expression** `m_sQITEMFACT.emType != QUESTION_NONE && m_sQITEMFACT.emType != QUESTION_SIZE`
- [L6493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6493) **binary_expression** `m_sQITEMFACT.emType != QUESTION_SIZE`
- [L6493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6493) **if_statement** `if ( m_sQITEMFACT.emType != QUESTION_NONE && m_sQITEMFACT.emType != QUESTION_SIZE )`
- [L6495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6495) **call_expression** `DoActivityObtainQBox( m_sQITEMFACT.emType )`
- [L6498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6498) **break_statement** `break;`
- [L6500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6500) **case_statement** `case QUESTION_EXP_GET`
- [L6503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6503) **assignment_expression** `sFACT.emType = sQUESTIONITEM.emType`
- [L6506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6506) **assignment_expression** `NetMsgBrd.dwGaeaID = m_dwGaeaID`
- [L6507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6507) **assignment_expression** `NetMsgBrd.sFACT = sFACT`
- [L6509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6509) **call_expression** `m_pGLGaeaServer->GetParty(m_dwPartyID)`
- [L6509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6509) **init_declarator** `* pParty = m_pGLGaeaServer->GetParty(m_dwPartyID)`
- [L6510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6510) **if_statement** `if ( pParty )`
- [L6512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6512) **call_expression** `pParty->m_cMEMBER.begin()`
- [L6512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6512) **init_declarator** `pos = pParty->m_cMEMBER.begin()`
- [L6513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6513) **call_expression** `pParty->m_cMEMBER.end()`
- [L6513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6513) **init_declarator** `end = pParty->m_cMEMBER.end()`
- [L6514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6514) **binary_expression** `pos!=end`
- [L6514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6514) **for_statement** `for ( ; pos!=end; ++pos )`
- [L6514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6514) **update_expression** `++pos`
- [L6516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6516) **call_expression** `m_pGLGaeaServer->GetChar ( (*pos).first )`
- [L6516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6516) **init_declarator** `pCHAR = m_pGLGaeaServer->GetChar ( (*pos).first )`
- [L6517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6517) **continue_statement** `continue;`
- [L6517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6517) **if_statement** `if ( !pCHAR )`
- [L6517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6517) **unary_expression** `!pCHAR`
- [L6518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6518) **binary_expression** `pCHAR->m_sMapID!=m_sMapID`
- [L6518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6518) **continue_statement** `continue;`
- [L6518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6518) **if_statement** `if ( pCHAR->m_sMapID!=m_sMapID )`
- [L6520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6520) **binary_expression** `pCHAR->m_vPos - m_vPos`
- [L6520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6520) **init_declarator** `vDist = pCHAR->m_vPos - m_vPos`
- [L6521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6521) **call_expression** `D3DXVec3Length ( &vDist )`
- [L6521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6521) **init_declarator** `fDist = D3DXVec3Length ( &vDist )`
- [L6522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6522) **binary_expression** `MAX_VIEWRANGE < fDist`
- [L6522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6522) **continue_statement** `continue;`
- [L6522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6522) **if_statement** `if ( MAX_VIEWRANGE < fDist )`
- [L6524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6524) **binary_expression** `pCHAR->m_sExperience.lnMax * sQUESTIONITEM.fExp`
- [L6524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6524) **binary_expression** `pCHAR->m_sExperience.lnMax * sQUESTIONITEM.fExp/100.0f`
- [L6524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6524) **call_expression** `int ( pCHAR->m_sExperience.lnMax * sQUESTIONITEM.fExp/100.0f )`
- [L6524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6524) **init_declarator** `nRecExp = int ( pCHAR->m_sExperience.lnMax * sQUESTIONITEM.fExp/100.0f )`
- [L6525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6525) **call_expression** `pCHAR->ReceiveExp ( nRecExp, false )`
- [L6526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6526) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT(pCHAR->m_dwClientID,&NetMsgBrd)`
- [L6531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6531) **binary_expression** `m_sExperience.lnMax * sQUESTIONITEM.fExp`
- [L6531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6531) **binary_expression** `m_sExperience.lnMax * sQUESTIONITEM.fExp/100.0f`
- [L6531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6531) **call_expression** `int ( m_sExperience.lnMax * sQUESTIONITEM.fExp/100.0f )`
- [L6531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6531) **init_declarator** `nRecExp = int ( m_sExperience.lnMax * sQUESTIONITEM.fExp/100.0f )`
- [L6532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6532) **call_expression** `ReceiveExp ( nRecExp, false )`
- [L6533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6533) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT(m_dwClientID,&NetMsgBrd)`
- [L6537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6537) **call_expression** `DoActivityObtainQBox( sQUESTIONITEM.emType )`
- [L6539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6539) **break_statement** `break;`
- [L6541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6541) **case_statement** `case QUESTION_BOMB`
- [L6544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6544) **assignment_expression** `sFACT.emType = sQUESTIONITEM.emType`
- [L6547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6547) **assignment_expression** `NetMsgBrd.dwGaeaID = m_dwGaeaID`
- [L6548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6548) **assignment_expression** `NetMsgBrd.sFACT = sFACT`
- [L6550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6550) **call_expression** `m_pGLGaeaServer->GetParty(m_dwPartyID)`
- [L6550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6550) **init_declarator** `* pParty = m_pGLGaeaServer->GetParty(m_dwPartyID)`
- [L6551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6551) **if_statement** `if ( pParty )`
- [L6553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6553) **call_expression** `pParty->m_cMEMBER.begin()`
- [L6553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6553) **init_declarator** `pos = pParty->m_cMEMBER.begin()`
- [L6554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6554) **call_expression** `pParty->m_cMEMBER.end()`
- [L6554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6554) **init_declarator** `end = pParty->m_cMEMBER.end()`
- [L6555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6555) **binary_expression** `pos!=end`
- [L6555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6555) **for_statement** `for ( ; pos!=end; ++pos )`
- [L6555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6555) **update_expression** `++pos`
- [L6557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6557) **call_expression** `m_pGLGaeaServer->GetChar ( (*pos).first )`
- [L6557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6557) **init_declarator** `pCHAR = m_pGLGaeaServer->GetChar ( (*pos).first )`
- [L6558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6558) **continue_statement** `continue;`
- [L6558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6558) **if_statement** `if ( !pCHAR )`
- [L6558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6558) **unary_expression** `!pCHAR`
- [L6559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6559) **binary_expression** `pCHAR->m_sMapID!=m_sMapID`
- [L6559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6559) **continue_statement** `continue;`
- [L6559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6559) **if_statement** `if ( pCHAR->m_sMapID!=m_sMapID )`
- [L6561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6561) **binary_expression** `pCHAR->m_vPos - m_vPos`
- [L6561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6561) **init_declarator** `vDist = pCHAR->m_vPos - m_vPos`
- [L6562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6562) **call_expression** `D3DXVec3Length ( &vDist )`
- [L6562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6562) **init_declarator** `fDist = D3DXVec3Length ( &vDist )`
- [L6563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6563) **binary_expression** `MAX_VIEWRANGE < fDist`
- [L6563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6563) **continue_statement** `continue;`
- [L6563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6563) **if_statement** `if ( MAX_VIEWRANGE < fDist )`
- [L6565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6565) **call_expression** `pCHAR->ReceiveDamage ( CROW_ITEM, 0, sQUESTIONITEM.wParam1, FALSE )`
- [L6566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6566) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT(pCHAR->m_dwClientID,&NetMsgBrd)`
- [L6571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6571) **call_expression** `ReceiveDamage ( CROW_ITEM, 0, sQUESTIONITEM.wParam1, FALSE )`
- [L6572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6572) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT(m_dwClientID,&NetMsgBrd)`
- [L6575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6575) **break_statement** `break;`
- [L6577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6577) **case_statement** `case QUESTION_MOBGEN`
- [L6580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6580) **assignment_expression** `sFACT.emType = sQUESTIONITEM.emType`
- [L6583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6583) **assignment_expression** `NetMsgBrd.dwGaeaID = m_dwGaeaID`
- [L6584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6584) **assignment_expression** `NetMsgBrd.sFACT = sFACT`
- [L6586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6586) **call_expression** `m_pGLGaeaServer->GetParty(m_dwPartyID)`
- [L6586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6586) **init_declarator** `* pParty = m_pGLGaeaServer->GetParty(m_dwPartyID)`
- [L6587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6587) **if_statement** `if ( pParty )`
- [L6589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6589) **call_expression** `pParty->m_cMEMBER.begin()`
- [L6589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6589) **init_declarator** `pos = pParty->m_cMEMBER.begin()`
- [L6590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6590) **call_expression** `pParty->m_cMEMBER.end()`
- [L6590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6590) **init_declarator** `end = pParty->m_cMEMBER.end()`
- [L6591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6591) **binary_expression** `pos!=end`
- [L6591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6591) **for_statement** `for ( ; pos!=end; ++pos )`
- [L6591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6591) **update_expression** `++pos`
- [L6593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6593) **call_expression** `m_pGLGaeaServer->GetChar ( (*pos).first )`
- [L6593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6593) **init_declarator** `pCHAR = m_pGLGaeaServer->GetChar ( (*pos).first )`
- [L6594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6594) **continue_statement** `continue;`
- [L6594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6594) **if_statement** `if ( !pCHAR )`
- [L6594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6594) **unary_expression** `!pCHAR`
- [L6595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6595) **binary_expression** `pCHAR->m_sMapID!=m_sMapID`
- [L6595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6595) **continue_statement** `continue;`
- [L6595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6595) **if_statement** `if ( pCHAR->m_sMapID!=m_sMapID )`
- [L6597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6597) **binary_expression** `pCHAR->m_vPos - m_vPos`
- [L6597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6597) **init_declarator** `vDist = pCHAR->m_vPos - m_vPos`
- [L6598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6598) **call_expression** `D3DXVec3Length ( &vDist )`
- [L6598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6598) **init_declarator** `fDist = D3DXVec3Length ( &vDist )`
- [L6599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6599) **binary_expression** `MAX_VIEWRANGE < fDist`
- [L6599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6599) **continue_statement** `continue;`
- [L6599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6599) **if_statement** `if ( MAX_VIEWRANGE < fDist )`
- [L6601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6601) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT(pCHAR->m_dwClientID,&NetMsgBrd)`
- [L6606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6606) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT(m_dwClientID,&NetMsgBrd)`
- [L6609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6609) **call_expression** `SNATIVEID(sQUESTIONITEM.wParam1,sQUESTIONITEM.wParam2)`
- [L6609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6609) **call_expression** `m_pLandMan->DropCrow ( SNATIVEID(sQUESTIONITEM.wParam1,sQUESTIONITEM.wParam2), pItemDrop->vPos.x, pItemDrop->vPos.z )`
- [L6612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6612) **call_expression** `DoActivityObtainQBox( sQUESTIONITEM.emType )`
- [L6614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6614) **break_statement** `break;`
- [L6616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6616) **case_statement** `case QUESTION_HEAL`
- [L6619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6619) **assignment_expression** `sFACT.emType = sQUESTIONITEM.emType`
- [L6622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6622) **assignment_expression** `NetMsgBrd.dwGaeaID = m_dwGaeaID`
- [L6623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6623) **assignment_expression** `NetMsgBrd.sFACT = sFACT`
- [L6625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6625) **call_expression** `m_pGLGaeaServer->GetParty(m_dwPartyID)`
- [L6625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6625) **init_declarator** `* pParty = m_pGLGaeaServer->GetParty(m_dwPartyID)`
- [L6626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6626) **if_statement** `if ( pParty )`
- [L6628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6628) **call_expression** `pParty->m_cMEMBER.begin()`
- [L6628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6628) **init_declarator** `pos = pParty->m_cMEMBER.begin()`
- [L6629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6629) **call_expression** `pParty->m_cMEMBER.end()`
- [L6629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6629) **init_declarator** `end = pParty->m_cMEMBER.end()`
- [L6630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6630) **binary_expression** `pos!=end`
- [L6630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6630) **for_statement** `for ( ; pos!=end; ++pos )`
- [L6630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6630) **update_expression** `++pos`
- [L6632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6632) **call_expression** `m_pGLGaeaServer->GetChar ( (*pos).first )`
- [L6632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6632) **init_declarator** `pCHAR = m_pGLGaeaServer->GetChar ( (*pos).first )`
- [L6633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6633) **continue_statement** `continue;`
- [L6633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6633) **if_statement** `if ( !pCHAR )`
- [L6633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6633) **unary_expression** `!pCHAR`
- [L6634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6634) **binary_expression** `pCHAR->m_sMapID!=m_sMapID`
- [L6634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6634) **continue_statement** `continue;`
- [L6634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6634) **if_statement** `if ( pCHAR->m_sMapID!=m_sMapID )`
- [L6636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6636) **binary_expression** `pCHAR->m_vPos - m_vPos`
- [L6636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6636) **init_declarator** `vDist = pCHAR->m_vPos - m_vPos`
- [L6637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6637) **call_expression** `D3DXVec3Length ( &vDist )`
- [L6637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6637) **init_declarator** `fDist = D3DXVec3Length ( &vDist )`
- [L6638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6638) **binary_expression** `MAX_VIEWRANGE < fDist`
- [L6638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6638) **continue_statement** `continue;`
- [L6638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6638) **if_statement** `if ( MAX_VIEWRANGE < fDist )`
- [L6640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6640) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT(pCHAR->m_dwClientID,&NetMsgBrd)`
- [L6642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6642) **call_expression** `pCHAR->VAR_BODY_POINT ( CROW_PC, m_dwGaeaID, FALSE, USHRT_MAX, USHRT_MAX, USHRT_MAX )`
- [L6647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6647) **call_expression** `VAR_BODY_POINT ( CROW_PC, m_dwGaeaID, FALSE, USHRT_MAX, USHRT_MAX, USHRT_MAX )`
- [L6648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6648) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT(m_dwClientID,&NetMsgBrd)`
- [L6652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6652) **call_expression** `DoActivityObtainQBox( sQUESTIONITEM.emType )`
- [L6654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6654) **break_statement** `break;`
- [L6658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6658) **call_expression** `m_pLandMan->DropOutItem ( pItemDrop->dwGlobID )`
- [L6660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6660) **return_statement** `return S_OK;`


### GLChar::GetExpMultipleRateFromSlotItem — [L6664–6700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6664-L6700)

`float GLChar::GetExpMultipleRateFromSlotItem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6666) **init_declarator** `fExpMultipleRateMax = 1.0f`
- [L6668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6668) **call_expression** `GLItemMan::GetInstance()`
- [L6668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6668) **init_declarator** `& glItemMan = GLItemMan::GetInstance()`
- [L6670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6670) **binary_expression** `i<SLOT_TSIZE`
- [L6670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6670) **for_statement** `for( int i=0; i<SLOT_TSIZE; ++i )`
- [L6670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6670) **init_declarator** `i=0`
- [L6670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6670) **update_expression** `++i`
- [L6672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6672) **init_declarator** `&sItemCustoms = m_PutOnItems[i]`
- [L6674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6674) **binary_expression** `sItemCustoms.sNativeID == SNATIVEID( false )`
- [L6674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6674) **call_expression** `SNATIVEID( false )`
- [L6674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6674) **if_statement** `if( sItemCustoms.sNativeID == SNATIVEID( false ) )`
- [L6675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6675) **continue_statement** `continue;`
- [L6677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6677) **call_expression** `glItemMan.GetItem( sItemCustoms.sNativeID )`
- [L6677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6677) **init_declarator** `* pItem = glItemMan.GetItem( sItemCustoms.sNativeID )`
- [L6678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6678) **if_statement** `if( !pItem )`
- [L6678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6678) **unary_expression** `!pItem`
- [L6679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6679) **continue_statement** `continue;`
- [L6681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6681) **call_expression** `pItem->GetExpMultiple()`
- [L6681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6681) **init_declarator** `fExpMultipleRate = pItem->GetExpMultiple()`
- [L6682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6682) **binary_expression** `1.0f < fExpMultipleRate`
- [L6682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6682) **if_statement** `if( 1.0f < fExpMultipleRate )`
- [L6683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6683) **assignment_expression** `fExpMultipleRateMax += fExpMultipleRate - 1.0f`
- [L6683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6683) **binary_expression** `fExpMultipleRate - 1.0f`
- [L6686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6686) **binary_expression** `sItemCustoms.nidDISGUISE != SNATIVEID( false )`
- [L6686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6686) **call_expression** `SNATIVEID( false )`
- [L6686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6686) **if_statement** `if ( sItemCustoms.nidDISGUISE != SNATIVEID( false ) )`
- [L6688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6688) **call_expression** `GLItemMan::GetInstance()`
- [L6688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6688) **call_expression** `GLItemMan::GetInstance().GetItem ( sItemCustoms.nidDISGUISE )`
- [L6688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6688) **init_declarator** `* pJDisguiseData = GLItemMan::GetInstance().GetItem ( sItemCustoms.nidDISGUISE )`
- [L6689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6689) **if_statement** `if ( pJDisguiseData )`
- [L6691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6691) **call_expression** `pJDisguiseData->GetExpMultiple()`
- [L6691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6691) **init_declarator** `fExpDisguise = pJDisguiseData->GetExpMultiple()`
- [L6692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6692) **binary_expression** `1.0f < fExpDisguise`
- [L6692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6692) **if_statement** `if ( 1.0f < fExpDisguise )`
- [L6693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6693) **assignment_expression** `fExpMultipleRateMax += fExpDisguise - 1.0f`
- [L6693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6693) **binary_expression** `fExpDisguise - 1.0f`
- [L6699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6699) **binary_expression** `fExpMultipleRateMax < 1.0f`
- [L6699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6699) **conditional_expression** `fExpMultipleRateMax < 1.0f ? 1.0f : fExpMultipleRateMax`
- [L6699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6699) **return_statement** `return fExpMultipleRateMax < 1.0f ? 1.0f : fExpMultipleRateMax;`


### GLChar::SENDBOXITEMINFO — [L6702–6727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6702-L6727)

`void GLChar::SENDBOXITEMINFO ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6706) **assignment_expression** `NetMsgFB.emFB = EMREQ_CHARGEDITEM_FROMDB_FB_OK`
- [L6712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6712) **call_expression** `m_mapCharged.rbegin()`
- [L6712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6712) **init_declarator** `pos = m_mapCharged.rbegin()`
- [L6713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6713) **call_expression** `m_mapCharged.rend()`
- [L6713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6713) **init_declarator** `end = m_mapCharged.rend()`
- [L6715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6715) **binary_expression** `pos!=end`
- [L6715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6715) **for_statement** `for ( ; pos!=end; ++pos )`
- [L6715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6715) **update_expression** `++pos`
- [L6717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6717) **init_declarator** `&sPURCHASE = (*pos).second`
- [L6719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6719) **binary_expression** `PURKEY_LENGTH+1`
- [L6719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6719) **call_expression** `StringCchCopy ( NetMsgFB.szPurKey, PURKEY_LENGTH+1, sPURCHASE.strPurKey.GetString() )`
- [L6719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6719) **call_expression** `sPURCHASE.strPurKey.GetString()`
- [L6720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6720) **assignment_expression** `NetMsgFB.nidITEM = SNATIVEID(sPURCHASE.wItemMain,sPURCHASE.wItemSub)`
- [L6720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6720) **call_expression** `SNATIVEID(sPURCHASE.wItemMain,sPURCHASE.wItemSub)`
- [L6721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6721) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT( m_dwClientID, &NetMsgFB )`
- [L6724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6724) **assignment_expression** `NetMsgFB.emFB = EMREQ_CHARGEDITEM_FROMDB_FB_END`
- [L6725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6725) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT( m_dwClientID, &NetMsgFB )`
- [L6726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6726) **return_statement** `return;`


### GLChar::MGOddEvenOK — [L6729–6760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6729-L6760)

`HRESULT GLChar::MGOddEvenOK( GLMSG::SNETPC_MGAME_ODDEVEN* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6734) **binary_expression** `pNetMsg->uiBattingMoney > m_lnMoney`
- [L6734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6734) **if_statement** `if( pNetMsg->uiBattingMoney > m_lnMoney )`
- [L6736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6736) **assignment_expression** `NetMsgFB.emResult = EMMGAME_ODDEVEN_FB_MONEY_FAIL`
- [L6737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6737) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT( m_dwClientID, &NetMsgFB )`
- [L6739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6739) **return_statement** `return S_FALSE;`
- [L6743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6743) **binary_expression** `pNetMsg->uiBattingMoney > MINIGAME_ODDEVEN::uiMaxBattingMoney`
- [L6743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6743) **if_statement** `if( pNetMsg->uiBattingMoney > MINIGAME_ODDEVEN::uiMaxBattingMoney )`
- [L6745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6745) **assignment_expression** `NetMsgFB.emResult = EMMGAME_ODDEVEN_FB_MAXBATTING`
- [L6746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6746) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT( m_dwClientID, &NetMsgFB )`
- [L6748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6748) **return_statement** `return S_FALSE;`
- [L6751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6751) **call_expression** `MGOddEvenInit()`
- [L6753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6753) **assignment_expression** `m_ui64BattingMoney = pNetMsg->uiBattingMoney`
- [L6756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6756) **assignment_expression** `NetMsgFB.emResult = EMMGAME_ODDEVEN_FB_OK`
- [L6757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6757) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT( m_dwClientID, &NetMsgFB )`
- [L6759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6759) **return_statement** `return S_OK;`


### GLChar::MGOddEvenCANCEL — [L6762–6769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6762-L6769)

`HRESULT GLChar::MGOddEvenCANCEL( GLMSG::SNETPC_MGAME_ODDEVEN* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6765) **assignment_expression** `NetMsgFB.emResult = EMMGAME_ODDEVEN_FB_FAIL`
- [L6766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6766) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT( m_dwClientID, &NetMsgFB )`
- [L6768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6768) **return_statement** `return S_OK;`


### GLChar::MGOddEvenSelect — [L6771–6776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6771-L6776)

`HRESULT GLChar::MGOddEvenSelect( GLMSG::SNETPC_MGAME_ODDEVEN* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6773) **assignment_expression** `m_nOddEven = pNetMsg->emCase`
- [L6775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6775) **return_statement** `return S_OK;`


### GLChar::MGOddEvenAGAIN — [L6778–6797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6778-L6797)

`HRESULT GLChar::MGOddEvenAGAIN( GLMSG::SNETPC_MGAME_ODDEVEN* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6782) **binary_expression** `pNetMsg->uiBattingMoney > m_lnMoney`
- [L6782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6782) **if_statement** `if( pNetMsg->uiBattingMoney > m_lnMoney ) // 소유 금액 체크`
- [L6784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6784) **assignment_expression** `NetMsgFB.emResult = EMMGAME_ODDEVEN_FB_FAIL`
- [L6788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6788) **assignment_expression** `NetMsgFB.emResult = EMMGAME_ODDEVEN_FB_AGAIN_OK`
- [L6789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6789) **assignment_expression** `NetMsgFB.wRound = m_wMGOddEvenCurRnd+1`
- [L6789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6789) **binary_expression** `m_wMGOddEvenCurRnd+1`
- [L6791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6791) **assignment_expression** `m_ui64BattingMoney = m_ui64DividendMoney`
- [L6794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6794) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT( m_dwClientID, &NetMsgFB )`
- [L6796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6796) **return_statement** `return S_OK;`


### GLChar::MGOddEvenShuffle — [L6799–6873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6799-L6873)

`HRESULT GLChar::MGOddEvenShuffle( GLMSG::SNETPC_MGAME_ODDEVEN* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6802) **call_expression** `vecShuffleBuffer.reserve( 100 )`
- [L6805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6805) **binary_expression** `MINIGAME_ODDEVEN::fSuccessRate[m_wMGOddEvenCurRnd]*100.0`
- [L6805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6805) **cast_expression** `(int)(MINIGAME_ODDEVEN::fSuccessRate[m_wMGOddEvenCurRnd]*100.0)`
- [L6805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6805) **init_declarator** `nSuccessCnt = (int)(MINIGAME_ODDEVEN::fSuccessRate[m_wMGOddEvenCurRnd]*100.0)`
- [L6806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6806) **init_declarator** `i = 0`
- [L6808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6808) **binary_expression** `i<nSuccessCnt`
- [L6808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6808) **for_statement** `for( ; i<nSuccessCnt; ++i )`
- [L6808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6808) **update_expression** `++i`
- [L6809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6809) **call_expression** `vecShuffleBuffer.push_back( m_nOddEven )`
- [L6811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6811) **binary_expression** `i<100`
- [L6811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6811) **for_statement** `for( ; i<100; ++i)`
- [L6811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6811) **update_expression** `++i`
- [L6812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6812) **binary_expression** `EMMGAME_ODDEVEN_ODD - m_nOddEven`
- [L6812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6812) **call_expression** `vecShuffleBuffer.push_back( EMMGAME_ODDEVEN_ODD - m_nOddEven )`
- [L6814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6814) **call_expression** `std::random_shuffle( vecShuffleBuffer.begin(), vecShuffleBuffer.end() )`
- [L6814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6814) **call_expression** `vecShuffleBuffer.begin()`
- [L6814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6814) **call_expression** `vecShuffleBuffer.end()`
- [L6817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6817) **call_expression** `srand ( (UINT)time( NULL ) )`
- [L6817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6817) **call_expression** `time( NULL )`
- [L6817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6817) **cast_expression** `(UINT)time( NULL )`
- [L6819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6819) **binary_expression** `rand() % 100`
- [L6819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6819) **call_expression** `rand()`
- [L6819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6819) **init_declarator** `nDiceNumber = rand() % 100`
- [L6820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6820) **init_declarator** `nHabbyNumber = vecShuffleBuffer[nDiceNumber]`
- [L6822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6822) **call_expression** `GLITEMLMT::GetInstance()`
- [L6822–6824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6822-L6824) **call_expression** `GLITEMLMT::GetInstance().ReqMoneyExc( ID_CHAR, m_dwCharID, ID_CHAR, 0, m_ui64BattingMoney, EMITEM_ROUTE_ODDEVEN )`
- [L6828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6828) **binary_expression** `nHabbyNumber == m_nOddEven`
- [L6828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6828) **if_statement** `if( nHabbyNumber == m_nOddEven ) // 맞다면 배당금 지급`
- [L6831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6831) **assignment_expression** `m_ui64DividendMoney = (LONGLONG)(m_ui64BattingMoney * MINIGAME_ODDEVEN::fReturnRate[m_wMGOddEvenCurRnd])`
- [L6831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6831) **binary_expression** `m_ui64BattingMoney * MINIGAME_ODDEVEN::fReturnRate[m_wMGOddEvenCurRnd]`
- [L6831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6831) **call_expression** `(LONGLONG)(m_ui64BattingMoney * MINIGAME_ODDEVEN::fReturnRate[m_wMGOddEvenCurRnd])`
- [L6833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6833) **assignment_expression** `NetMsgFB.emResult = EMMGAME_ODDEVEN_FB_WIN`
- [L6834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6834) **assignment_expression** `NetMsgFB.ui64DividendMoney = m_ui64DividendMoney`
- [L6835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6835) **assignment_expression** `NetMsgFB.ui64ActualMoney = m_ui64DividendMoney - m_ui64BattingMoney`
- [L6835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6835) **binary_expression** `m_ui64DividendMoney - m_ui64BattingMoney`
- [L6837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6837) **call_expression** `CheckMoneyUpdate( m_lnMoney, NetMsgFB.ui64ActualMoney, TRUE, "<string>" )`
- [L6838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6838) **assignment_expression** `m_bMoneyUpdate = TRUE`
- [L6840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6840) **assignment_expression** `m_lnMoney += NetMsgFB.ui64ActualMoney`
- [L6841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6841) **update_expression** `m_wMGOddEvenCurRnd++`
- [L6843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6843) **call_expression** `GLITEMLMT::GetInstance()`
- [L6843–6845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6843-L6845) **call_expression** `GLITEMLMT::GetInstance().ReqMoneyExc( ID_CHAR, m_dwCharID, ID_CHAR, m_wMGOddEvenCurRnd, NetMsgFB.ui64ActualMoney, EMITEM_ROUTE_ODDEVEN )`
- [L6849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6849) **assignment_expression** `NetMsgFB.emResult = EMMGAME_ODDEVEN_FB_LOSE`
- [L6850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6850) **assignment_expression** `NetMsgFB.ui64DividendMoney = m_ui64BattingMoney`
- [L6852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6852) **call_expression** `CheckMoneyUpdate( m_lnMoney, NetMsgFB.ui64ActualMoney, FALSE, "<string>" )`
- [L6853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6853) **assignment_expression** `m_bMoneyUpdate = TRUE`
- [L6855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6855) **assignment_expression** `m_lnMoney -= m_ui64BattingMoney`
- [L6858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6858) **call_expression** `GLITEMLMT::GetInstance()`
- [L6858–6860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6858-L6860) **call_expression** `GLITEMLMT::GetInstance().ReqMoneyExc( ID_CHAR, m_dwCharID, ID_MOB, m_wMGOddEvenCurRnd, m_ui64BattingMoney, EMITEM_ROUTE_ODDEVEN )`
- [L6863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6863) **call_expression** `GLITEMLMT::GetInstance()`
- [L6863–6865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6863-L6865) **call_expression** `GLITEMLMT::GetInstance().ReqMoneyExc( ID_CHAR, m_dwCharID, ID_CHAR, 0, m_lnMoney, EMITEM_ROUTE_ODDEVEN )`
- [L6867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6867) **assignment_expression** `NetMsgFB.emCase = EMMGAME_ODDEVEN_ODD`
- [L6867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6867) **if_statement** `if( nHabbyNumber )`
- [L6868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6868) **assignment_expression** `NetMsgFB.emCase = EMMGAME_ODDEVEN_EVEN`
- [L6870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6870) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT( m_dwClientID, &NetMsgFB )`
- [L6872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6872) **return_statement** `return S_OK;`


### GLChar::MGOddEvenFinish — [L6875–6894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6875-L6894)

`HRESULT GLChar::MGOddEvenFinish( GLMSG::SNETPC_MGAME_ODDEVEN* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6880) **binary_expression** `m_wMGOddEvenCurRnd >= MINIGAME_ODDEVEN::MAX_ROUND`
- [L6880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6880) **if_statement** `if( m_wMGOddEvenCurRnd >= MINIGAME_ODDEVEN::MAX_ROUND )`
- [L6882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6882) **assignment_expression** `NetMsgFB.emResult = EMMGAME_ODDEVEN_FB_MAXROUND`
- [L6886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6886) **assignment_expression** `NetMsgFB.emResult = EMMGAME_ODDEVEN_FB_FINISH_OK`
- [L6887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6887) **assignment_expression** `NetMsgFB.wRound = m_wMGOddEvenCurRnd`
- [L6888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6888) **assignment_expression** `NetMsgFB.ui64DividendMoney = m_ui64DividendMoney`
- [L6891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6891) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT( m_dwClientID, &NetMsgFB )`
- [L6893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6893) **return_statement** `return S_OK;`


### GLChar::UpdateVehicle — [L6896–6917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6896-L6917)

`HRESULT GLChar::UpdateVehicle( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6898) **binary_expression** `!m_bVehicle \|\| !m_sVehicle.IsActiveValue()`
- [L6898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6898) **call_expression** `m_sVehicle.IsActiveValue()`
- [L6898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6898) **if_statement** `if ( !m_bVehicle \|\| !m_sVehicle.IsActiveValue() )`
- [L6898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6898) **return_statement** `return S_OK;`
- [L6898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6898) **unary_expression** `!m_bVehicle`
- [L6898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6898) **unary_expression** `!m_sVehicle.IsActiveValue()`
- [L6899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6899) **assignment_expression** `m_fVehicleTimer += fElapsedTime`
- [L6901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6901) **binary_expression** `3600.0f/GLPeriod::REALTIME_TO_VBR`
- [L6901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6901) **binary_expression** `m_fVehicleTimer > 3600.0f/GLPeriod::REALTIME_TO_VBR`
- [L6901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6901) **if_statement** `if ( m_fVehicleTimer > 3600.0f/GLPeriod::REALTIME_TO_VBR )`
- [L6903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6903) **assignment_expression** `m_fVehicleTimer = 0`
- [L6904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6904) **assignment_expression** `m_sVehicle.m_nFull -= GLCONST_VEHICLE::nFullDecrVehicle[m_sVehicle.m_emTYPE]`
- [L6905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6905) **assignment_expression** `m_sVehicle.m_nFull = 0`
- [L6905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6905) **binary_expression** `m_sVehicle.m_nFull < 0`
- [L6905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6905) **if_statement** `if ( m_sVehicle.m_nFull < 0 )`
- [L6909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6909) **assignment_expression** `NetMsg.nFull = m_sVehicle.m_nFull`
- [L6911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6911) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT ( m_dwClientID, &NetMsg )`
- [L6913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6913) **call_expression** `ActiveVehicle( false, false )`
- [L6913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6913) **call_expression** `m_sVehicle.IsNotEnoughFull()`
- [L6913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6913) **if_statement** `if ( m_sVehicle.IsNotEnoughFull() )`
- [L6916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6916) **return_statement** `return S_OK;`


### GLChar::CheckMoneyUpdate — [L6919–6943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6919-L6943)

`BOOL GLChar::CheckMoneyUpdate( const LONGLONG lnCurrentMoney, const LONGLONG lnUpdateMoney, const bool bPlus, const char* msg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6921) **binary_expression** `lnUpdateMoney < 100000000`
- [L6921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6921) **binary_expression** `lnUpdateMoney < 100000000 && lnUpdateMoney >= 0`
- [L6921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6921) **binary_expression** `lnUpdateMoney >= 0`
- [L6921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6921) **if_statement** `if( lnUpdateMoney < 100000000 && lnUpdateMoney >= 0 )`
- [L6923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6923) **return_statement** `return FALSE;`
- [L6926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6926) **init_declarator** `szTempChar[256] = {0,}`
- [L6928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6928) **call_expression** `sprintf( szTempChar, "<string>", m_szUID, m_szName, msg )`
- [L6929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6929) **assignment_expression** `str = szTempChar`
- [L6931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6931) **binary_expression** `lnUpdateMoney < 0`
- [L6931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6931) **if_statement** `if( lnUpdateMoney < 0 )`
- [L6933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6933) **assignment_expression** `str += "<string>"`
- [L6936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6936) **call_expression** `sprintf( szTempChar, "<string>", lnCurrentMoney, lnUpdateMoney )`
- [L6936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6936) **if_statement** `if( bPlus )`
- [L6937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6937) **call_expression** `sprintf( szTempChar, "<string>", lnCurrentMoney, lnUpdateMoney )`
- [L6938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6938) **assignment_expression** `str += szTempChar`
- [L6940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6940) **call_expression** `BILLIONUPDATE_WRITE( str.c_str() )`
- [L6940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6940) **call_expression** `str.c_str()`
- [L6942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6942) **return_statement** `return TRUE;`


### GLChar::ClubBattleSetPoint — [L6945–7010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6945-L7010)

`void GLChar::ClubBattleSetPoint( DWORD dwClub_P, DWORD dwClub_S, bool bAlliancBattle )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6948) **call_expression** `GLGaeaServer::GetInstance()`
- [L6948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6948) **call_expression** `GLGaeaServer::GetInstance().GetClubMan()`
- [L6948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6948) **init_declarator** `& cClubMan = GLGaeaServer::GetInstance().GetClubMan()`
- [L6949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6949) **call_expression** `cClubMan.GetClub( dwClub_P )`
- [L6949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6949) **init_declarator** `* pClub_P = cClubMan.GetClub( dwClub_P )`
- [L6950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6950) **call_expression** `cClubMan.GetClub( dwClub_S )`
- [L6950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6950) **init_declarator** `* pClub_S = cClubMan.GetClub( dwClub_S )`
- [L6952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6952) **binary_expression** `!pClub_P \|\| !pClub_S`
- [L6952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6952) **if_statement** `if ( !pClub_P \|\| !pClub_S )`
- [L6952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6952) **return_statement** `return;`
- [L6952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6952) **unary_expression** `!pClub_P`
- [L6952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6952) **unary_expression** `!pClub_S`
- [L6954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6954) **if_statement** `if ( bAlliancBattle )`
- [L6956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6956) **call_expression** `cClubMan.GetClub( pClub_P->m_dwAlliance )`
- [L6956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6956) **init_declarator** `* pClub_M = cClubMan.GetClub( pClub_P->m_dwAlliance )`
- [L6957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6957) **if_statement** `if ( !pClub_M )`
- [L6957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6957) **return_statement** `return;`
- [L6957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6957) **unary_expression** `!pClub_M`
- [L6959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6959) **call_expression** `pClub_M->m_setAlliance.begin()`
- [L6959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6959) **init_declarator** `pos = pClub_M->m_setAlliance.begin()`
- [L6960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6960) **call_expression** `pClub_M->m_setAlliance.end()`
- [L6960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6960) **init_declarator** `end = pClub_M->m_setAlliance.end()`
- [L6961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6961) **binary_expression** `pos!=end`
- [L6961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6961) **for_statement** `for ( ; pos!=end; ++pos )`
- [L6961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6961) **update_expression** `++pos`
- [L6963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6963) **init_declarator** `&sALLIANCE = *pos`
- [L6965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6965) **call_expression** `cClubMan.GetClub ( sALLIANCE.m_dwID )`
- [L6965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6965) **init_declarator** `*pCLUB = cClubMan.GetClub ( sALLIANCE.m_dwID )`
- [L6966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6966) **continue_statement** `continue;`
- [L6966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6966) **if_statement** `if ( !pCLUB )`
- [L6966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6966) **unary_expression** `!pCLUB`
- [L6968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6968) **call_expression** `pCLUB->GetClubBattle( pClub_S->m_dwAlliance )`
- [L6968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6968) **init_declarator** `* pClubBattle = pCLUB->GetClubBattle( pClub_S->m_dwAlliance )`
- [L6969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6969) **continue_statement** `continue;`
- [L6969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6969) **if_statement** `if ( !pClubBattle )`
- [L6969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6969) **unary_expression** `!pClubBattle`
- [L6971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6971) **update_expression** `pClubBattle->m_wDeathPointTemp++`
- [L6972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6972) **assignment_expression** `pClubBattle->m_bKillUpdate = true`
- [L6975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6975) **assignment_expression** `pClub_M = cClubMan.GetClub( pClub_S->m_dwAlliance )`
- [L6975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6975) **call_expression** `cClubMan.GetClub( pClub_S->m_dwAlliance )`
- [L6976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6976) **if_statement** `if ( !pClub_M )`
- [L6976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6976) **return_statement** `return;`
- [L6976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6976) **unary_expression** `!pClub_M`
- [L6978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6978) **assignment_expression** `pos = pClub_M->m_setAlliance.begin()`
- [L6978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6978) **call_expression** `pClub_M->m_setAlliance.begin()`
- [L6979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6979) **assignment_expression** `end = pClub_M->m_setAlliance.end()`
- [L6979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6979) **call_expression** `pClub_M->m_setAlliance.end()`
- [L6980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6980) **binary_expression** `pos!=end`
- [L6980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6980) **for_statement** `for ( ; pos!=end; ++pos )`
- [L6980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6980) **update_expression** `++pos`
- [L6982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6982) **init_declarator** `&sALLIANCE = *pos`
- [L6984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6984) **call_expression** `cClubMan.GetClub ( sALLIANCE.m_dwID )`
- [L6984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6984) **init_declarator** `*pCLUB = cClubMan.GetClub ( sALLIANCE.m_dwID )`
- [L6985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6985) **continue_statement** `continue;`
- [L6985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6985) **if_statement** `if ( !pCLUB )`
- [L6985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6985) **unary_expression** `!pCLUB`
- [L6987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6987) **call_expression** `pCLUB->GetClubBattle( pClub_P->m_dwAlliance )`
- [L6987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6987) **init_declarator** `* pClubBattle = pCLUB->GetClubBattle( pClub_P->m_dwAlliance )`
- [L6988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6988) **continue_statement** `continue;`
- [L6988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6988) **if_statement** `if ( !pClubBattle )`
- [L6988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6988) **unary_expression** `!pClubBattle`
- [L6990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6990) **update_expression** `pClubBattle->m_wKillPointTemp++`
- [L6991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6991) **assignment_expression** `pClubBattle->m_bKillUpdate = true`
- [L6996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6996) **call_expression** `pClub_P->GetClubBattle( dwClub_S )`
- [L6996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6996) **init_declarator** `* pClubBattle = pClub_P->GetClubBattle( dwClub_S )`
- [L6997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6997) **if_statement** `if ( !pClubBattle )`
- [L6997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6997) **return_statement** `return;`
- [L6997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6997) **unary_expression** `!pClubBattle`
- [L6999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L6999) **update_expression** `pClubBattle->m_wDeathPointTemp++`
- [L7000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7000) **assignment_expression** `pClubBattle->m_bKillUpdate = true`
- [L7002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7002) **assignment_expression** `pClubBattle = pClub_S->GetClubBattle( dwClub_P )`
- [L7002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7002) **call_expression** `pClub_S->GetClubBattle( dwClub_P )`
- [L7003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7003) **if_statement** `if ( !pClubBattle )`
- [L7003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7003) **return_statement** `return;`
- [L7003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7003) **unary_expression** `!pClubBattle`
- [L7005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7005) **update_expression** `pClubBattle->m_wKillPointTemp++`
- [L7006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7006) **assignment_expression** `pClubBattle->m_bKillUpdate = true`
- [L7009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7009) **return_statement** `return;`


### GLChar::GetCoolTime — [L7012–7030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7012-L7030)

`ITEM_COOLTIME* GLChar::GetCoolTime( DWORD dwCoolID, EMCOOL_TYPE emCoolType )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7014) **binary_expression** `emCoolType == EMCOOL_ITEMID`
- [L7014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7014) **if_statement** `if ( emCoolType == EMCOOL_ITEMID )`
- [L7016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7016) **call_expression** `m_mapCoolTimeID.find(dwCoolID)`
- [L7016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7016) **init_declarator** `pos = m_mapCoolTimeID.find(dwCoolID)`
- [L7017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7017) **binary_expression** `pos==m_mapCoolTimeID.end()`
- [L7017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7017) **call_expression** `m_mapCoolTimeID.end()`
- [L7017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7017) **if_statement** `if ( pos==m_mapCoolTimeID.end() )`
- [L7017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7017) **return_statement** `return NULL;`
- [L7019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7019) **return_statement** `return &(*pos).second;`
- [L7021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7021) **binary_expression** `emCoolType == EMCOOL_ITEMTYPE`
- [L7021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7021) **if_statement** `if ( emCoolType == EMCOOL_ITEMTYPE )`
- [L7023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7023) **call_expression** `m_mapCoolTimeType.find(dwCoolID)`
- [L7023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7023) **init_declarator** `pos = m_mapCoolTimeType.find(dwCoolID)`
- [L7024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7024) **binary_expression** `pos==m_mapCoolTimeType.end()`
- [L7024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7024) **call_expression** `m_mapCoolTimeType.end()`
- [L7024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7024) **if_statement** `if ( pos==m_mapCoolTimeType.end() )`
- [L7024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7024) **return_statement** `return NULL;`
- [L7026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7026) **return_statement** `return &(*pos).second;`
- [L7029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7029) **return_statement** `return NULL;`


### GLChar::IsCoolTime — [L7032–7040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7032-L7040)

`bool GLChar::IsCoolTime( SNATIVEID sNativeID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7034) **call_expression** `CTime::GetCurrentTime()`
- [L7034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7034) **call_expression** `CTime::GetCurrentTime().GetTime()`
- [L7034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7034) **init_declarator** `tCurTime = CTime::GetCurrentTime().GetTime()`
- [L7035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7035) **call_expression** `GetMaxCoolTime( sNativeID )`
- [L7035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7035) **init_declarator** `tCoolTime = GetMaxCoolTime( sNativeID )`
- [L7037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7037) **binary_expression** `tCurTime < tCoolTime`
- [L7037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7037) **if_statement** `if ( tCurTime < tCoolTime )`
- [L7037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7037) **return_statement** `return true;`
- [L7039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7039) **return_statement** `return false;`


### GLChar::CheckCoolTime — [L7042–7054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7042-L7054)

`bool GLChar::CheckCoolTime( SNATIVEID sNativeID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7044) **call_expression** `IsCoolTime ( sNativeID )`
- [L7044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7044) **if_statement** `if ( IsCoolTime ( sNativeID ) )`
- [L7047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7047) **assignment_expression** `NetMsg.sNativeID = sNativeID`
- [L7049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7049) **call_expression** `GLGaeaServer::GetInstance()`
- [L7049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7049) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsg)`
- [L7050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7050) **return_statement** `return true;`
- [L7053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7053) **return_statement** `return false;`


### GLChar::GetMaxCoolTime — [L7056–7072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7056-L7072)

`__time64_t GLChar::GetMaxCoolTime ( SNATIVEID sNativeID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7059) **call_expression** `GLItemMan::GetInstance()`
- [L7059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7059) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L7059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7059) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L7060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7060) **if_statement** `if ( !pItem )`
- [L7060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7060) **return_statement** `return 0;`
- [L7060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7060) **unary_expression** `!pItem`
- [L7062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7062) **call_expression** `GetCoolTime( (DWORD) pItem->sBasicOp.emItemType, EMCOOL_ITEMTYPE )`
- [L7062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7062) **cast_expression** `(DWORD) pItem->sBasicOp.emItemType`
- [L7062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7062) **init_declarator** `* pCoolTimeType = GetCoolTime( (DWORD) pItem->sBasicOp.emItemType, EMCOOL_ITEMTYPE )`
- [L7063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7063) **call_expression** `GetCoolTime( pItem->sBasicOp.sNativeID.dwID, EMCOOL_ITEMID )`
- [L7063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7063) **init_declarator** `* pCoolTimeID = GetCoolTime( pItem->sBasicOp.sNativeID.dwID, EMCOOL_ITEMID )`
- [L7065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7065) **init_declarator** `tCoolType = 0`
- [L7066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7066) **init_declarator** `tCoolID = 0`
- [L7068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7068) **assignment_expression** `tCoolType = pCoolTimeType->tCoolTime`
- [L7068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7068) **if_statement** `if ( pCoolTimeType )`
- [L7069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7069) **assignment_expression** `tCoolID = pCoolTimeID->tCoolTime`
- [L7069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7069) **if_statement** `if ( pCoolTimeID )`
- [L7071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7071) **binary_expression** `tCoolType > tCoolID`
- [L7071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7071) **conditional_expression** `(tCoolType > tCoolID) ? tCoolType : tCoolID`
- [L7071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7071) **return_statement** `return (tCoolType > tCoolID) ? tCoolType : tCoolID;`


### GLChar::SetCoolTime — [L7075–7116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7075-L7116)

`bool GLChar::SetCoolTime( SNATIVEID sNativeID , EMCOOL_TYPE emCoolType )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7078) **call_expression** `GLItemMan::GetInstance()`
- [L7078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7078) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L7078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7078) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L7079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7079) **if_statement** `if ( !pItem )`
- [L7079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7079) **return_statement** `return false;`
- [L7079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7079) **unary_expression** `!pItem`
- [L7081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7081) **call_expression** `pItem->sBasicOp.IsCoolTime()`
- [L7081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7081) **if_statement** `if ( !pItem->sBasicOp.IsCoolTime() )`
- [L7081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7081) **return_statement** `return false;`
- [L7081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7081) **unary_expression** `!pItem->sBasicOp.IsCoolTime()`
- [L7084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7084) **call_expression** `CTime::GetCurrentTime()`
- [L7084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7084) **call_expression** `CTime::GetCurrentTime().GetTime()`
- [L7084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7084) **init_declarator** `tCurTime = CTime::GetCurrentTime().GetTime()`
- [L7085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7085) **binary_expression** `tCurTime + pItem->sBasicOp.dwCoolTime`
- [L7085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7085) **init_declarator** `tCoolTime = tCurTime + pItem->sBasicOp.dwCoolTime`
- [L7087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7087) **call_expression** `GetCoolTime( sNativeID.dwID, emCoolType )`
- [L7087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7087) **init_declarator** `* pCoolTime = GetCoolTime( sNativeID.dwID, emCoolType )`
- [L7088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7088) **binary_expression** `pCoolTime && tCoolTime < pCoolTime->tCoolTime`
- [L7088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7088) **binary_expression** `tCoolTime < pCoolTime->tCoolTime`
- [L7088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7088) **if_statement** `if ( pCoolTime && tCoolTime < pCoolTime->tCoolTime )`
- [L7088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7088) **return_statement** `return false;`
- [L7091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7091) **assignment_expression** `sCoolTime.dwID = pItem->sBasicOp.sNativeID.dwID`
- [L7092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7092) **assignment_expression** `sCoolTime.tUseTime = tCurTime`
- [L7093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7093) **assignment_expression** `sCoolTime.tCoolTime = tCoolTime`
- [L7095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7095) **binary_expression** `emCoolType == EMCOOL_ITEMID`
- [L7095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7095) **if_statement** `if ( emCoolType == EMCOOL_ITEMID )`
- [L7097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7097) **assignment_expression** `sCoolTime.dwCoolID = pItem->sBasicOp.sNativeID.dwID`
- [L7098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7098) **assignment_expression** `m_mapCoolTimeID[sCoolTime.dwCoolID] = sCoolTime`
- [L7100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7100) **binary_expression** `emCoolType == EMCOOL_ITEMTYPE`
- [L7100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7100) **if_statement** `if( emCoolType == EMCOOL_ITEMTYPE )`
- [L7102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7102) **assignment_expression** `sCoolTime.dwCoolID = (DWORD)pItem->sBasicOp.emItemType`
- [L7102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7102) **cast_expression** `(DWORD)pItem->sBasicOp.emItemType`
- [L7103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7103) **assignment_expression** `m_mapCoolTimeType[sCoolTime.dwCoolID] = sCoolTime`
- [L7107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7107) **assignment_expression** `NetMsg.dwID = sCoolTime.dwID`
- [L7108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7108) **assignment_expression** `NetMsg.dwCoolID = sCoolTime.dwCoolID`
- [L7109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7109) **assignment_expression** `NetMsg.tCoolTime = sCoolTime.tCoolTime`
- [L7110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7110) **assignment_expression** `NetMsg.tUseTime = sCoolTime.tUseTime`
- [L7111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7111) **assignment_expression** `NetMsg.emCoolType = emCoolType`
- [L7113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7113) **call_expression** `GLGaeaServer::GetInstance()`
- [L7113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7113) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsg)`
- [L7115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7115) **return_statement** `return true;`


### GLChar::UpdateNpcCommission — [L7118–7133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7118-L7133)

`bool GLChar::UpdateNpcCommission( LONGLONG lnCommission )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7120) **binary_expression** `lnCommission < 0`
- [L7120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7120) **if_statement** `if ( lnCommission < 0 )`
- [L7120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7120) **return_statement** `return false;`
- [L7122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7122) **call_expression** `CheckMoneyUpdate( m_lnStorageMoney, lnCommission, TRUE, "<string>")`
- [L7123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7123) **assignment_expression** `m_lnStorageMoney += lnCommission`
- [L7124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7124) **assignment_expression** `m_bStorageMoneyUpdate = TRUE`
- [L7126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7126) **call_expression** `GLITEMLMT::GetInstance()`
- [L7126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7126) **call_expression** `GLITEMLMT::GetInstance().ReqMoneyExc ( ID_CHAR, m_dwCharID, ID_USER, m_dwUserID, lnCommission, EMITEM_ROUTE_NPCCOME )`
- [L7129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7129) **assignment_expression** `NetMsgStorage.lnMoney = m_lnStorageMoney`
- [L7130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7130) **call_expression** `GLGaeaServer::GetInstance()`
- [L7130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7130) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT( m_dwClientID,&NetMsgStorage)`
- [L7132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7132) **return_statement** `return true;`


### GLChar::ItemFoodFindSlot — [L7137–7157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7137-L7157)

`WORD GLChar::ItemFoodFindSlot ( SNATIVEID skill_id )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7139) **init_declarator** `wSELECT = FITEMFACT_SIZE`
- [L7141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7141) **binary_expression** `i<FITEMFACT_SIZE`
- [L7141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7141) **for_statement** `for ( WORD i=0; i<FITEMFACT_SIZE; ++i )`
- [L7141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7141) **init_declarator** `i=0`
- [L7141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7141) **update_expression** `++i`
- [L7144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7144) **binary_expression** `m_sFITEMFACT[i].sNATIVEID==skill_id`
- [L7144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7144) **if_statement** `if ( m_sFITEMFACT[i].sNATIVEID==skill_id && m_sFITEMFACT[i].bENABLE )`
- [L7144–7145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7144-L7145) **binary_expression** `m_sFITEMFACT[i].sNATIVEID==skill_id && m_sFITEMFACT[i].bENABLE`
- [L7146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7146) **assignment_expression** `wSELECT = i`
- [L7146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7146) **return_statement** `return wSELECT = i;`
- [L7149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7149) **binary_expression** `i<FITEMFACT_SIZE`
- [L7149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7149) **for_statement** `for ( WORD i=0; i<FITEMFACT_SIZE; ++i )`
- [L7149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7149) **init_declarator** `i=0`
- [L7149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7149) **update_expression** `++i`
- [L7151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7151) **binary_expression** `m_sFITEMFACT[i].sNATIVEID==SNATIVEID(false)`
- [L7151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7151) **call_expression** `SNATIVEID(false)`
- [L7151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7151) **if_statement** `if ( m_sFITEMFACT[i].sNATIVEID==SNATIVEID(false) && m_sFITEMFACT[i].bENABLE )`
- [L7151–7152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7151-L7152) **binary_expression** `m_sFITEMFACT[i].sNATIVEID==SNATIVEID(false) && m_sFITEMFACT[i].bENABLE`
- [L7153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7153) **assignment_expression** `wSELECT = i`
- [L7153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7153) **return_statement** `return wSELECT = i;`
- [L7156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7156) **return_statement** `return wSELECT;`


### GLChar::ItemFoodAdd — [L7159–7249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7159-L7249)

`WORD GLChar::ItemFoodAdd ( SNATIVEID skill_id, WORD wLevel, WORD wSLOT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7161) **call_expression** `GLSkillMan::GetInstance()`
- [L7161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7161) **call_expression** `GLSkillMan::GetInstance().GetData( skill_id )`
- [L7161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7161) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( skill_id )`
- [L7162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7162) **if_statement** `if ( !pSKILL )`
- [L7162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7162) **unary_expression** `!pSKILL`
- [L7163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7163) **return_statement** `return FITEMFACT_SIZE;`
- [L7165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7165) **binary_expression** `wLevel >= SKILL::MAX_LEVEL`
- [L7165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7165) **if_statement** `if ( wLevel >= SKILL::MAX_LEVEL )`
- [L7166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7166) **return_statement** `return FITEMFACT_SIZE;`
- [L7168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7168) **binary_expression** `wSLOT == FITEMFACT_SIZE`
- [L7168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7168) **if_statement** `if ( wSLOT == FITEMFACT_SIZE )`
- [L7169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7169) **return_statement** `return FITEMFACT_SIZE;`
- [L7171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7171) **init_declarator** `_sidSKILL = pSKILL->m_sBASIC.sNATIVEID`
- [L7173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7173) **init_declarator** `bHOLD = FALSE`
- [L7175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7175) **assignment_expression** `sSKILLEF.bENABLE = TRUE`
- [L7177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7177) **init_declarator** `&sSKILL_DATA = pSKILL->m_sAPPLY.sDATA_LVL[wLevel]`
- [L7178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7178) **switch_statement** `switch ( pSKILL->m_sAPPLY.emBASIC_TYPE )`
- [L7180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7180) **case_statement** `case SKILL::EMFOR_VARHP`
- [L7181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7181) **case_statement** `case SKILL::EMFOR_VARMP`
- [L7182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7182) **case_statement** `case SKILL::EMFOR_VARSP`
- [L7183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7183) **case_statement** `case SKILL::EMFOR_DEFENSE`
- [L7184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7184) **case_statement** `case SKILL::EMFOR_HITRATE`
- [L7185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7185) **case_statement** `case SKILL::EMFOR_AVOIDRATE`
- [L7186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7186) **case_statement** `case SKILL::EMFOR_VARAP`
- [L7187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7187) **case_statement** `case SKILL::EMFOR_VARDAMAGE`
- [L7188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7188) **case_statement** `case SKILL::EMFOR_VARDEFENSE`
- [L7189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7189) **case_statement** `case SKILL::EMFOR_PA`
- [L7190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7190) **case_statement** `case SKILL::EMFOR_SA`
- [L7191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7191) **case_statement** `case SKILL::EMFOR_MA`
- [L7192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7192) **case_statement** `case SKILL::EMFOR_RESIST`
- [L7193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7193) **case_statement** `case SKILL::EMFOR_SUMMONTIME`
- [L7194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7194) **assignment_expression** `bHOLD = TRUE`
- [L7195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7195) **assignment_expression** `sSKILLEF.emTYPE = pSKILL->m_sAPPLY.emBASIC_TYPE`
- [L7196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7196) **assignment_expression** `sSKILLEF.fMVAR = sSKILL_DATA.fBASIC_VAR`
- [L7197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7197) **break_statement** `break;`
- [L7200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7200) **binary_expression** `nImpact<SKILL::MAX_IMPACT`
- [L7200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7200) **for_statement** `for( int nImpact=0; nImpact<SKILL::MAX_IMPACT; ++nImpact )`
- [L7200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7200) **init_declarator** `nImpact=0`
- [L7200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7200) **update_expression** `++nImpact`
- [L7202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7202) **binary_expression** `pSKILL->m_sAPPLY.sImpacts[nImpact].emADDON != EMIMPACTA_NONE`
- [L7202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7202) **if_statement** `if ( pSKILL->m_sAPPLY.sImpacts[nImpact].emADDON != EMIMPACTA_NONE )`
- [L7204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7204) **assignment_expression** `bHOLD = TRUE`
- [L7205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7205) **assignment_expression** `sSKILLEF.sImpacts[nImpact].emADDON = pSKILL->m_sAPPLY.sImpacts[nImpact].emADDON`
- [L7206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7206) **assignment_expression** `sSKILLEF.sImpacts[nImpact].fADDON_VAR = pSKILL->m_sAPPLY.sImpacts[nImpact].fADDON_VAR[wLevel]`
- [L7210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7210) **binary_expression** `nSpec<SKILL::MAX_SPEC`
- [L7210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7210) **for_statement** `for( int nSpec=0; nSpec<SKILL::MAX_SPEC; ++nSpec )`
- [L7210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7210) **init_declarator** `nSpec=0`
- [L7210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7210) **update_expression** `++nSpec`
- [L7212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7212) **switch_statement** `switch ( pSKILL->m_sAPPLY.sSpecs[nSpec].emSPEC )`
- [L7214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7214) **case_statement** `case EMSPECA_REFDAMAGE`
- [L7215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7215) **case_statement** `case EMSPECA_NONBLOW`
- [L7216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7216) **case_statement** `case EMSPECA_PIERCE`
- [L7217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7217) **case_statement** `case EMSPECA_TARRANGE`
- [L7218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7218) **case_statement** `case EMSPECA_MOVEVELO`
- [L7219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7219) **case_statement** `case EMSPECA_ATTACKVELO`
- [L7220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7220) **case_statement** `case EMSPECA_SKILLDELAY`
- [L7221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7221) **case_statement** `case EMSPECA_PSY_DAMAGE_REDUCE`
- [L7222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7222) **case_statement** `case EMSPECA_MAGIC_DAMAGE_REDUCE`
- [L7223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7223) **case_statement** `case EMSPECA_PSY_DAMAGE_REFLECTION`
- [L7224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7224) **case_statement** `case EMSPECA_MAGIC_DAMAGE_REFLECTION`
- [L7225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7225) **case_statement** `case EMSPECA_DEFENSE_SKILL_ACTIVE`
- [L7226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7226) **case_statement** `case EMSPECA_CHANGE_ATTACK_RANGE`
- [L7227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7227) **case_statement** `case EMSPECA_CHANGE_APPLY_RANGE`
- [L7228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7228) **case_statement** `case EMSPECA_TALK_TO_NPC`
- [L7229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7229) **assignment_expression** `bHOLD = TRUE`
- [L7230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7230) **assignment_expression** `sSKILLEF.sSpecs[nSpec].emSPEC = pSKILL->m_sAPPLY.sSpecs[nSpec].emSPEC`
- [L7231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7231) **assignment_expression** `sSKILLEF.sSpecs[nSpec].fSPECVAR1 = pSKILL->m_sAPPLY.sSpecs[nSpec].sSPEC[wLevel].fVAR1`
- [L7232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7232) **assignment_expression** `sSKILLEF.sSpecs[nSpec].fSPECVAR2 = pSKILL->m_sAPPLY.sSpecs[nSpec].sSPEC[wLevel].fVAR2`
- [L7233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7233) **assignment_expression** `sSKILLEF.sSpecs[nSpec].dwSPECFLAG = pSKILL->m_sAPPLY.sSpecs[nSpec].sSPEC[wLevel].dwFLAG`
- [L7234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7234) **assignment_expression** `sSKILLEF.sSpecs[nSpec].dwNativeID = pSKILL->m_sAPPLY.sSpecs[nSpec].sSPEC[wLevel].dwNativeID`
- [L7235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7235) **break_statement** `break;`
- [L7239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7239) **if_statement** `if ( !bHOLD )`
- [L7239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7239) **unary_expression** `!bHOLD`
- [L7240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7240) **return_statement** `return FITEMFACT_SIZE;`
- [L7242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7242) **assignment_expression** `sSKILLEF.sNATIVEID = pSKILL->m_sBASIC.sNATIVEID`
- [L7243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7243) **assignment_expression** `sSKILLEF.wLEVEL = wLevel`
- [L7244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7244) **assignment_expression** `sSKILLEF.fAGE = sSKILL_DATA.fLIFE`
- [L7246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7246) **assignment_expression** `m_sFITEMFACT[wSLOT] = sSKILLEF`
- [L7248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7248) **return_statement** `return wSLOT;`


### GLChar::CheckChangeMap — [L7252–7271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7252-L7271)

`void GLChar::CheckChangeMap()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7254) **if_statement** `if( !m_pLandMan )`
- [L7254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7254) **return_statement** `return;`
- [L7254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp#L7254) **unary_expression** `!m_pLandMan`
