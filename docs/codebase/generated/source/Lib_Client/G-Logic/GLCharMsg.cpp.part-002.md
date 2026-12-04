# RanSource/Lib_Client/G-Logic/GLCharMsg.cpp — part 2

[Back to file index](GLCharMsg.cpp.md)

- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L776) **binary_expression** `fDist <= GLCONST_PET::fWalkArea`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L776) **if_statement** `if ( fDist <= GLCONST_PET::fWalkArea )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L779) **assignment_expression** `NetMsg.sTarID = m_TargetID`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L780) **call_expression** `GLGaeaServer::GetInstance()`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L780) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsg )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L783) **assignment_expression** `NetMsgBRD.dwGUID = m_dwPetGUID`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L784) **assignment_expression** `NetMsgBRD.sTarID = m_TargetID`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L785) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgBRD )`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L785) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBRD`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L791) **call_expression** `ReTargetSummon( STARID(m_TargetID.emCrow,m_TargetID.dwID) )`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L791) **call_expression** `STARID(m_TargetID.emCrow,m_TargetID.dwID)`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L793) **return_statement** `return S_OK;`


### GLChar::MsgAttackCancel — [L796–808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L796-L808)

`inline HRESULT GLChar::MsgAttackCancel ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L799) **call_expression** `IsACTION(GLAT_ATTACK)`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L799) **call_expression** `TurnAction ( GLAT_IDLE )`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L799) **if_statement** `if ( IsACTION(GLAT_ATTACK) )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L804) **assignment_expression** `NetMsgFB.dwGaeaID = m_dwGaeaID`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L805) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgFB )`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L805) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgFB`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L807) **return_statement** `return S_OK;`


### GLChar::MsgGatheringCancel — [L810–815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L810-L815)

`inline HRESULT GLChar::MsgGatheringCancel ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L813) **call_expression** `IsACTION(GLAT_GATHERING)`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L813) **call_expression** `TurnAction ( GLAT_IDLE )`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L813) **if_statement** `if ( IsACTION(GLAT_GATHERING) )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L814) **return_statement** `return S_OK;`


### GLChar::ReSetStartMap — [L817–837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L817-L837)

`void GLChar::ReSetStartMap()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L820) **assignment_expression** `m_sStartMapID = GLCONST_CHAR::nidSTARTMAP[m_wSchool]`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L821) **assignment_expression** `m_dwStartGate = GLCONST_CHAR::dwSTARTGATE[m_wSchool]`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L822) **assignment_expression** `m_vStartPos = D3DXVECTOR3(0.0f,0.0f,0.0f)`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L822) **call_expression** `D3DXVECTOR3(0.0f,0.0f,0.0f)`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L826) **assignment_expression** `NetMsg.sStartMapID = m_sStartMapID`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L827) **assignment_expression** `NetMsg.dwStartGateID = m_dwStartGate`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L828) **assignment_expression** `NetMsg.vStartPos = m_vStartPos`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L831) **call_expression** `GLGaeaServer::GetInstance()`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L831) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsg )`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L834) **call_expression** `GLGaeaServer::GetInstance()`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L834) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( m_dwClientID, &NetMsg )`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L836) **return_statement** `return;`


### GLChar::CheckStartMap — [L839–873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L839-L873)

`BOOL GLChar::CheckStartMap()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L841) **init_declarator** `*pLandMan=NULL`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L842) **init_declarator** `dwGenGate = 0`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L843) **assignment_expression** `pLandMan = GLGaeaServer::GetInstance().GetByMapID ( m_sStartMapID )`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L843) **call_expression** `GLGaeaServer::GetInstance()`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L843) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( m_sStartMapID )`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L845) **binary_expression** `pLandMan && pLandMan->m_bClubDeathMatchMap`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L845) **if_statement** `if ( pLandMan && pLandMan->m_bClubDeathMatchMap )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L847) **if_statement** `if ( GLCONST_CHAR::bPKLESS )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L847) **return_statement** `return FALSE;`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L849) **call_expression** `GLClubDeathMatchFieldMan::GetInstance()`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L849) **call_expression** `GLClubDeathMatchFieldMan::GetInstance().Find ( pLandMan->m_dwClubMapID )`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L849) **init_declarator** `*pCDM = GLClubDeathMatchFieldMan::GetInstance().Find ( pLandMan->m_dwClubMapID )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L850) **binary_expression** `pCDM && !pCDM->IsEnterMap( m_dwGuild )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L850) **call_expression** `pCDM->IsEnterMap( m_dwGuild )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L850) **if_statement** `if ( pCDM && !pCDM->IsEnterMap( m_dwGuild ) )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L850) **return_statement** `return FALSE;`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L850) **unary_expression** `!pCDM->IsEnterMap( m_dwGuild )`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L852) **call_expression** `GLGaeaServer::GetInstance()`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L852) **call_expression** `GLGaeaServer::GetInstance().GetClubMan()`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L852) **call_expression** `GLGaeaServer::GetInstance().GetClubMan().GetClub ( m_dwGuild )`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L852) **init_declarator** `* pClub = GLGaeaServer::GetInstance().GetClubMan().GetClub ( m_dwGuild )`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L853) **if_statement** `if ( !pClub )`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L853) **return_statement** `return FALSE;`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L853) **unary_expression** `!pClub`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L854) **binary_expression** `pClub->GetAllBattleNum() > 0`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L854) **call_expression** `pClub->GetAllBattleNum()`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L854) **if_statement** `if ( pClub->GetAllBattleNum() > 0 )`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L854) **return_statement** `return FALSE;`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L855) **call_expression** `pClub->IsMemberFlgCDM(m_dwCharID)`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L855) **if_statement** `if ( !pClub->IsMemberFlgCDM(m_dwCharID) )`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L855) **return_statement** `return FALSE;`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L855) **unary_expression** `!pClub->IsMemberFlgCDM(m_dwCharID)`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L861) **binary_expression** `pLandMan && ( pLandMan->m_bPVPTyrannyMap \|\| pLandMan->m_bPVPSchoolWarsMap \|\| pLandMan->m_bPVPCaptureTheFlagMap )`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L861) **binary_expression** `pLandMan->m_bPVPTyrannyMap \|\| pLandMan->m_bPVPSchoolWarsMap`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L861) **binary_expression** `pLandMan->m_bPVPTyrannyMap \|\| pLandMan->m_bPVPSchoolWarsMap \|\| pLandMan->m_bPVPCaptureTheFlagMap`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L861) **if_statement** `if ( pLandMan && ( pLandMan->m_bPVPTyrannyMap \|\| pLandMan->m_bPVPSchoolWarsMap \|\| pLandMan->m_bPVPCaptureTheFlagMap ) )`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L863) **return_statement** `return FALSE;`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L866) **binary_expression** `pLandMan && pLandMan->GetLandGateMan().FindLandGate(m_dwStartGate)`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L866) **call_expression** `pLandMan->GetLandGateMan()`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L866) **call_expression** `pLandMan->GetLandGateMan().FindLandGate(m_dwStartGate)`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L866) **if_statement** `if ( pLandMan && pLandMan->GetLandGateMan().FindLandGate(m_dwStartGate) )`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L868) **return_statement** `return TRUE;`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L871) **return_statement** `return FALSE;`


### GLChar::DoReBirth2StartMap — [L876–1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L876-L1021)

`inline void GLChar::DoReBirth2StartMap ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L878) **init_declarator** `nidSTARTMAP = m_sStartMapID`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L879) **init_declarator** `dwSTARTGATE = m_dwStartGate`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L882) **init_declarator** `*pLandMan=NULL`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L883) **init_declarator** `dwGenGate = 0`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L887) **call_expression** `CheckStartMap()`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L887) **if_statement** `if ( CheckStartMap() )`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L889) **assignment_expression** `pLandMan = GLGaeaServer::GetInstance().GetByMapID ( nidSTARTMAP )`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L889) **call_expression** `GLGaeaServer::GetInstance()`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L889) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( nidSTARTMAP )`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L890) **if_statement** `if ( pLandMan )`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L892) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L892) **call_expression** `GLGaeaServer::GetInstance()`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L892) **call_expression** `GLGaeaServer::GetInstance().RequestReBirth ( m_dwGaeaID, pLandMan->GetMapID(), dwSTARTGATE, D3DXVECTOR3(0,0,0) )`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L892) **call_expression** `pLandMan->GetMapID()`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L892) **init_declarator** `bOk = GLGaeaServer::GetInstance().RequestReBirth ( m_dwGaeaID, pLandMan->GetMapID(), dwSTARTGATE, D3DXVECTOR3(0,0,0) )`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L893) **call_expression** `DEBUGMSG_WRITE ( "<string>" )`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L893) **if_statement** `if ( !bOk )`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L893) **unary_expression** `!bOk`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L894) **return_statement** `return;`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L899) **call_expression** `DEBUGMSG_WRITE ( "<string>" )`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L900) **return_statement** `return;`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L906) **call_expression** `ReSetStartMap()`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L908) **assignment_expression** `pLandMan = GLGaeaServer::GetInstance().GetByMapID ( m_sStartMapID )`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L908) **call_expression** `GLGaeaServer::GetInstance()`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L908) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( m_sStartMapID )`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L909) **if_statement** `if ( pLandMan )`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L911) **call_expression** `pLandMan->GetLandGateMan()`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L911) **init_declarator** `* pLandGateMan = &pLandMan->GetLandGateMan()`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L912) **call_expression** `pLandGateMan->FindLandGate ( m_dwStartGate )`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L912) **if_statement** `if ( !pLandGateMan->FindLandGate ( m_dwStartGate ) )`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L912) **unary_expression** `!pLandGateMan->FindLandGate ( m_dwStartGate )`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L914) **call_expression** `DEBUGMSG_WRITE ( "<string>", m_wSchool )`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L915) **return_statement** `return;`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L920) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L920) **call_expression** `GLGaeaServer::GetInstance()`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L920) **call_expression** `GLGaeaServer::GetInstance().RequestReBirth ( m_dwGaeaID, pLandMan->GetMapID(), m_dwStartGate, D3DXVECTOR3(0,0,0) )`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L920) **call_expression** `pLandMan->GetMapID()`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L920) **init_declarator** `bOk = GLGaeaServer::GetInstance().RequestReBirth ( m_dwGaeaID, pLandMan->GetMapID(), m_dwStartGate, D3DXVECTOR3(0,0,0) )`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L921) **call_expression** `DEBUGMSG_WRITE ( "<string>" )`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L921) **if_statement** `if ( !bOk )`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L921) **unary_expression** `!bOk`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L922) **return_statement** `return;`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L927) **call_expression** `DEBUGMSG_WRITE ( "<string>", m_wSchool )`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L928) **return_statement** `return;`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L932) **return_statement** `return;`


### GLChar::MsgReqReBirth — [L1026–1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1026-L1108)

`inline HRESULT GLChar::MsgReqReBirth ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1028) **call_expression** `IsSTATE(EM_ACT_DIE)`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1028) **if_statement** `if ( !IsSTATE(EM_ACT_DIE) )`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1028) **unary_expression** `!IsSTATE(EM_ACT_DIE)`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1030) **call_expression** `DEBUGMSG_WRITE ( "<string>" )`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1031) **return_statement** `return S_OK;`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1034) **binary_expression** `m_bDeathTimer && GLGaeaServer::GetInstance().IsEmulatorMode()`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1034) **call_expression** `GLGaeaServer::GetInstance()`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1034) **call_expression** `GLGaeaServer::GetInstance().IsEmulatorMode()`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1034) **if_statement** `if( m_bDeathTimer && GLGaeaServer::GetInstance().IsEmulatorMode() )`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1039) **call_expression** `GLGaeaServer::GetInstance()`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1039) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsgFB)`
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1040) **return_statement** `return FALSE;`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1044) **call_expression** `ReSetSTATE(EM_ACT_DIE)`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1047) **cast_expression** `(GLMSG::SNETPC_REQ_REBIRTH *) nmg`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1047) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_REBIRTH *) nmg`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1048) **if_statement** `if( pNetMsg->bRegenEntryFailed )`
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1050) **assignment_expression** `m_sStartMapID = GLCONST_CHAR::nidSTARTMAP[m_wSchool]`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1051) **assignment_expression** `m_dwStartGate = GLCONST_CHAR::dwSTARTGATE[m_wSchool]`
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1052) **assignment_expression** `m_vStartPos = D3DXVECTOR3(0.0f,0.0f,0.0f)`
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1052) **call_expression** `D3DXVECTOR3(0.0f,0.0f,0.0f)`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1057) **call_expression** `DoReBirth2StartMap ()`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1060) **assignment_expression** `m_fGenAge = 0.0f`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1061) **call_expression** `GLCHARLOGIC::INIT_RECOVER()`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1062) **call_expression** `TurnAction ( GLAT_IDLE )`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1065) **call_expression** `ReBirthDecExp ()`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1069) **call_expression** `GLGaeaServer::GetInstance()`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1069) **call_expression** `GLGaeaServer::GetInstance().ReserveDropOutPet ( SDROPOUTPETINFO(m_dwPetGUID,true,true) )`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1069) **call_expression** `SDROPOUTPETINFO(m_dwPetGUID,true,true)`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1071) **call_expression** `GLGaeaServer::GetInstance()`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1071) **call_expression** `GLGaeaServer::GetInstance().SaveVehicle( m_dwClientID, m_dwGaeaID, true )`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1074) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1074) **for_statement** `for ( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1074) **init_declarator** `i=0`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1074) **update_expression** `++i`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1075) **call_expression** `GLGaeaServer::GetInstance()`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1075) **call_expression** `GLGaeaServer::GetInstance().ReserveDropOutSummon ( m_dwSummonGUID_FLD[i] )`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1079) **assignment_expression** `NetMsg.sMapID = m_pLandMan->GetMapID()`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1079) **call_expression** `m_pLandMan->GetMapID()`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1080) **assignment_expression** `NetMsg.vPos = GetPosition()`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1080) **call_expression** `GetPosition()`
- [L1081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1081) **assignment_expression** `NetMsg.wNowHP = m_sHP.wNow`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1082) **assignment_expression** `NetMsg.wNowMP = m_sMP.wNow`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1083) **assignment_expression** `NetMsg.wNowSP = m_sSP.wNow`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1084) **assignment_expression** `NetMsg.bRegenEntryFailed = pNetMsg->bRegenEntryFailed`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1105) **call_expression** `GLGaeaServer::GetInstance()`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1105) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT(m_dwClientID,&NetMsg)`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1107) **return_statement** `return S_OK;`


### GLChar::MsgReqRevive — [L1113–1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1113-L1263)

`inline HRESULT GLChar::MsgReqRevive ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1115) **cast_expression** `(GLMSG::SNETPC_REQ_REVIVE *)nmg`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1115) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_REVIVE *)nmg`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1118) **if_statement** `if ( m_bDeathTimer )`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1122) **call_expression** `GLGaeaServer::GetInstance()`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1122) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsgFB)`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1123) **return_statement** `return FALSE;`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1127) **call_expression** `GET_SLOT_ITEMDATA(SLOT_NECK)`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1127) **init_declarator** `* pITEM = GET_SLOT_ITEMDATA(SLOT_NECK)`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1128) **if_statement** `if ( !pITEM )`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1128) **unary_expression** `!pITEM`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1130) **assignment_expression** `MsgFB.emFB = EMREQ_REVIVE_FB_NOITEM`
- [L1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1131) **call_expression** `GLGaeaServer::GetInstance()`
- [L1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1131) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1132) **return_statement** `return E_FAIL;`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1135) **call_expression** `CheckCoolTime ( pITEM->sBasicOp.sNativeID )`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1135) **if_statement** `if ( CheckCoolTime ( pITEM->sBasicOp.sNativeID ) )`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1137) **assignment_expression** `MsgFB.emFB = EMREQ_REVIVE_FB_COOLTIME`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1138) **call_expression** `GLGaeaServer::GetInstance()`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1138) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1139) **return_statement** `return E_FAIL;`
- [L1152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1152) **binary_expression** `pITEM->sDrugOp.emDrug!=ITEM_DRUG_CALL_REVIVE`
- [L1152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1152) **if_statement** `if ( pITEM->sDrugOp.emDrug!=ITEM_DRUG_CALL_REVIVE )`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1154) **assignment_expression** `MsgFB.emFB = EMREQ_REVIVE_FB_NOITEM`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1155) **call_expression** `GLGaeaServer::GetInstance()`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1155) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1156) **return_statement** `return E_FAIL;`
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1160) **binary_expression** `m_pLandMan && m_pLandMan->m_bGuidBattleMap`
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1160) **if_statement** `if ( m_pLandMan && m_pLandMan->m_bGuidBattleMap )`
- [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1162) **assignment_expression** `MsgFB.emFB = EMREQ_REVIVE_FB_NOTUSE`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1163) **call_expression** `GLGaeaServer::GetInstance()`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1163) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1164) **return_statement** `return E_FAIL;`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1168) **if_statement** `if ( m_pLandMan->m_bClubDeathMatchMap )`
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1170) **assignment_expression** `MsgFB.emFB = EMREQ_REVIVE_FB_NOTUSE`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1171) **call_expression** `GLGaeaServer::GetInstance()`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1171) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1172) **return_statement** `return E_FAIL;`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1176) **if_statement** `if ( m_pLandMan->m_bPVPTyrannyMap )`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1178) **assignment_expression** `MsgFB.emFB = EMREQ_REVIVE_FB_NOTUSE`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1179) **call_expression** `GLGaeaServer::GetInstance()`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1179) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1180) **return_statement** `return E_FAIL;`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1184) **if_statement** `if ( m_pLandMan->m_bPVPSchoolWarsMap )`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1186) **assignment_expression** `MsgFB.emFB = EMREQ_REVIVE_FB_NOTUSE`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1187) **call_expression** `GLGaeaServer::GetInstance()`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1187) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1188) **return_statement** `return E_FAIL;`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1192) **if_statement** `if ( m_pLandMan->m_bPVPCaptureTheFlagMap )`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1194) **assignment_expression** `MsgFB.emFB = EMREQ_REVIVE_FB_NOTUSE`
- [L1195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1195) **call_expression** `GLGaeaServer::GetInstance()`
- [L1195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1195) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1196) **return_statement** `return E_FAIL;`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1204) **call_expression** `DoDrugSlotItem(SLOT_NECK)`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1207) **call_expression** `GLGaeaServer::GetInstance()`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1207) **call_expression** `GLGaeaServer::GetInstance().RequestReBirth ( m_dwGaeaID, m_pLandMan->GetMapID(), UINT_MAX, m_vPos )`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1207) **call_expression** `m_pLandMan->GetMapID()`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1207) **init_declarator** `bOk = GLGaeaServer::GetInstance().RequestReBirth ( m_dwGaeaID, m_pLandMan->GetMapID(), UINT_MAX, m_vPos )`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1208) **if_statement** `if ( !bOk )`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1208) **unary_expression** `!bOk`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1210) **call_expression** `DEBUGMSG_WRITE ( "<string>" )`
- [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1211) **return_statement** `return E_FAIL;`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1215) **call_expression** `ReSetSTATE(EM_ACT_DIE)`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1218) **assignment_expression** `m_fGenAge = 0.0f`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1219) **call_expression** `GLCHARLOGIC::INIT_RECOVER(100)`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1220) **call_expression** `TurnAction ( GLAT_IDLE )`
- [L1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1224) **call_expression** `GLGaeaServer::GetInstance()`
- [L1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1224) **call_expression** `GLGaeaServer::GetInstance().ReserveDropOutPet ( SDROPOUTPETINFO(m_dwPetGUID,true,true) )`
- [L1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1224) **call_expression** `SDROPOUTPETINFO(m_dwPetGUID,true,true)`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1226) **call_expression** `GLGaeaServer::GetInstance()`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1226) **call_expression** `GLGaeaServer::GetInstance().SaveVehicle( m_dwClientID, m_dwGaeaID, true )`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1229) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1229) **for_statement** `for ( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1229) **init_declarator** `i=0`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1229) **update_expression** `++i`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1230) **call_expression** `GLGaeaServer::GetInstance()`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1230) **call_expression** `GLGaeaServer::GetInstance().ReserveDropOutSummon ( m_dwSummonGUID_FLD[i] )`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1234) **assignment_expression** `NetMsg.sMapID = m_pLandMan->GetMapID()`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1234) **call_expression** `m_pLandMan->GetMapID()`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1235) **assignment_expression** `NetMsg.vPos = GetPosition()`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1235) **call_expression** `GetPosition()`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1236) **assignment_expression** `NetMsg.wNowHP = m_sHP.wNow`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1237) **assignment_expression** `NetMsg.wNowMP = m_sMP.wNow`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1238) **assignment_expression** `NetMsg.wNowSP = m_sSP.wNow`
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1240) **call_expression** `GLGaeaServer::GetInstance()`
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1240) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT(m_dwClientID,&NetMsg)`
- [L1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1243) **assignment_expression** `MsgFB.emFB = EMREQ_REVIVE_FB_OK`
- [L1244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1244) **call_expression** `GLGaeaServer::GetInstance()`
- [L1244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1244) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1250) **call_expression** `GLITEMLMT::GetInstance()`
- [L1250–1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1250-L1259) **call_expression** `GLITEMLMT::GetInstance().ReqAction ( m_dwCharID, // 당사자. EMLOGACT_RESTORE, // 행위. ID_CHAR, 0, // 상대방. m_nDECEXP, // exp 0, // bright 0, // life 0 // money )`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1262) **return_statement** `return S_OK;`


### GLChar::MsgReqRecovery — [L1265–1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1265-L1409)

`HRESULT GLChar::MsgReqRecovery ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1268) **if_statement** `if ( !RANPARAM::bFeatureUseRecoveryEXP )`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1268) **return_statement** `return E_FAIL;`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1268) **unary_expression** `!RANPARAM::bFeatureUseRecoveryEXP`
- [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1270) **cast_expression** `(GLMSG::SNETPC_REQ_RECOVERY *)nmg`
- [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1270) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_RECOVERY *)nmg`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1273) **init_declarator** `nReExp = 0`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1274) **init_declarator** `nDecMoney = 0`
- [L1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1276) **assignment_expression** `nReExp = GetReExp()`
- [L1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1276) **call_expression** `GetReExp()`
- [L1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1277) **assignment_expression** `nDecMoney = GetReExpMoney ( nReExp )`
- [L1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1277) **call_expression** `GetReExpMoney ( nReExp )`
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1279) **binary_expression** `nDecMoney > m_lnMoney`
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1279) **if_statement** `if ( nDecMoney > m_lnMoney )`
- [L1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1281) **assignment_expression** `MsgFB.emFB = EMREQ_RECOVERY_FB_NOMONEY`
- [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1282) **call_expression** `GLGaeaServer::GetInstance()`
- [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1282) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1283) **return_statement** `return E_FAIL;`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1286) **binary_expression** `nReExp <= 0`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1286) **if_statement** `if ( nReExp <= 0 )`
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1288) **assignment_expression** `MsgFB.emFB = EMREQ_RECOVERY_FB_NOREEXP`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1289) **call_expression** `GLGaeaServer::GetInstance()`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1289) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1290) **return_statement** `return E_FAIL;`
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1295) **binary_expression** `m_pLandMan && m_pLandMan->m_bGuidBattleMap`
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1295) **if_statement** `if ( m_pLandMan && m_pLandMan->m_bGuidBattleMap )`
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1297) **assignment_expression** `MsgFB.emFB = EMREQ_RECOVERY_FB_NOTUSE`
- [L1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1298) **call_expression** `GLGaeaServer::GetInstance()`
- [L1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1298) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1299) **return_statement** `return E_FAIL;`
- [L1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1303) **if_statement** `if ( m_pLandMan->m_bClubDeathMatchMap )`
- [L1305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1305) **assignment_expression** `MsgFB.emFB = EMREQ_RECOVERY_FB_NOTUSE`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1306) **call_expression** `GLGaeaServer::GetInstance()`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1306) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1307) **return_statement** `return E_FAIL;`
- [L1311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1311) **if_statement** `if ( m_pLandMan->m_bPVPTyrannyMap )`
- [L1313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1313) **assignment_expression** `MsgFB.emFB = EMREQ_RECOVERY_FB_NOTUSE`
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1314) **call_expression** `GLGaeaServer::GetInstance()`
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1314) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1315) **return_statement** `return E_FAIL;`
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1319) **if_statement** `if ( m_pLandMan->m_bPVPSchoolWarsMap )`
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1321) **assignment_expression** `MsgFB.emFB = EMREQ_RECOVERY_FB_NOTUSE`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1322) **call_expression** `GLGaeaServer::GetInstance()`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1322) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1323) **return_statement** `return E_FAIL;`
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1327) **if_statement** `if ( m_pLandMan->m_bPVPCaptureTheFlagMap )`
- [L1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1329) **assignment_expression** `MsgFB.emFB = EMREQ_RECOVERY_FB_NOTUSE`
- [L1330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1330) **call_expression** `GLGaeaServer::GetInstance()`
- [L1330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1330) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1331) **return_statement** `return E_FAIL;`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1335) **call_expression** `GLGaeaServer::GetInstance()`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1335) **call_expression** `GLGaeaServer::GetInstance().RequestReBirth ( m_dwGaeaID, m_pLandMan->GetMapID(), UINT_MAX, m_vPos )`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1335) **call_expression** `m_pLandMan->GetMapID()`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1335) **init_declarator** `bOk = GLGaeaServer::GetInstance().RequestReBirth ( m_dwGaeaID, m_pLandMan->GetMapID(), UINT_MAX, m_vPos )`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1336) **if_statement** `if ( !bOk )`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1336) **unary_expression** `!bOk`
- [L1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1338) **call_expression** `DEBUGMSG_WRITE ( "<string>" )`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1339) **return_statement** `return E_FAIL;`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1343) **call_expression** `ReSetSTATE(EM_ACT_DIE)`
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1346) **assignment_expression** `m_fGenAge = 0.0f`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1347) **call_expression** `GLCHARLOGIC::INIT_RECOVER(100)`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1348) **call_expression** `TurnAction ( GLAT_IDLE )`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1350) **assignment_expression** `m_nDECEXP = m_sExperience.lnNow`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1350) **binary_expression** `m_nDECEXP > m_sExperience.lnNow`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1350) **if_statement** `if ( m_nDECEXP > m_sExperience.lnNow )`
- [L1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1352) **assignment_expression** `m_nDECEXP -= nReExp`
- [L1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1352) **binary_expression** `m_nDECEXP >= nReExp`
- [L1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1352) **if_statement** `if ( m_nDECEXP >= nReExp )`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1354) **call_expression** `CheckMoneyUpdate( m_lnMoney, nDecMoney, FALSE, "<string>" )`
- [L1355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1355) **assignment_expression** `m_bMoneyUpdate = TRUE`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1357) **assignment_expression** `m_lnMoney -= nDecMoney`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1359) **call_expression** `ReBirthDecExp ()`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1361) **assignment_expression** `m_lnReExp = 0`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1365) **call_expression** `GLGaeaServer::GetInstance()`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1365) **call_expression** `GLGaeaServer::GetInstance().ReserveDropOutPet ( SDROPOUTPETINFO(m_dwPetGUID,true,true) )`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1365) **call_expression** `SDROPOUTPETINFO(m_dwPetGUID,true,true)`
- [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1367) **call_expression** `GLGaeaServer::GetInstance()`
- [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1367) **call_expression** `GLGaeaServer::GetInstance().SaveVehicle( m_dwClientID, m_dwGaeaID, true )`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1370) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1370) **for_statement** `for ( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1370) **init_declarator** `i=0`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1370) **update_expression** `++i`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1371) **call_expression** `GLGaeaServer::GetInstance()`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1371) **call_expression** `GLGaeaServer::GetInstance().ReserveDropOutSummon ( m_dwSummonGUID_FLD[i] )`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1375) **assignment_expression** `NetMsg.sMapID = m_pLandMan->GetMapID()`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1375) **call_expression** `m_pLandMan->GetMapID()`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1376) **assignment_expression** `NetMsg.vPos = GetPosition()`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1376) **call_expression** `GetPosition()`
- [L1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1377) **assignment_expression** `NetMsg.wNowHP = m_sHP.wNow`
- [L1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1378) **assignment_expression** `NetMsg.wNowMP = m_sMP.wNow`
- [L1379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1379) **assignment_expression** `NetMsg.wNowSP = m_sSP.wNow`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1381) **call_expression** `GLGaeaServer::GetInstance()`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1381) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT(m_dwClientID,&NetMsg)`
- [L1384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1384) **assignment_expression** `MsgFB.emFB = EMREQ_RECOVERY_FB_OK`
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1385) **assignment_expression** `MsgFB.nReExp = nReExp`
- [L1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1386) **call_expression** `GLGaeaServer::GetInstance()`
- [L1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1386) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1389) **assignment_expression** `NetMsgMoney.lnMoney = m_lnMoney`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1390) **call_expression** `GLGaeaServer::GetInstance()`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1390) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgMoney )`
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1396) **call_expression** `GLITEMLMT::GetInstance()`
- [L1396–1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1396-L1405) **call_expression** `GLITEMLMT::GetInstance().ReqAction ( m_dwCharID, // 당사자. EMLOGACT_RECOVERY, // 행위. ID_CHAR, 0, // 상대방. nReExp, // exp 0, // bright 0, // life (int)nDecMoney // money )`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1404) **cast_expression** `(int)nDecMoney`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1408) **return_statement** `return S_OK;`


### GLChar::MsgReqGetExpRecovery — [L1413–1442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1413-L1442)

`HRESULT GLChar::MsgReqGetExpRecovery ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1416) **if_statement** `if ( m_bDeathTimer )`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1419) **call_expression** `GLGaeaServer::GetInstance()`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1419) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsgFB)`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1420) **return_statement** `return FALSE;`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1422) **cast_expression** `(GLMSG::SNETPC_REQ_GETEXP_RECOVERY *)nmg`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1422) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_GETEXP_RECOVERY *)nmg`
- [L1425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1425) **init_declarator** `nReExp = 0`
- [L1426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1426) **init_declarator** `nDecMoney = 0`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1427) **init_declarator** `nDecExp = 0`
- [L1429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1429) **assignment_expression** `nDecExp = m_nDECEXP`
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1430) **assignment_expression** `nDecExp = m_sExperience.lnNow`
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1430) **binary_expression** `nDecExp > m_sExperience.lnNow`
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1430) **if_statement** `if ( nDecExp > m_sExperience.lnNow )`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1432) **assignment_expression** `nReExp = GetReExp()`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1432) **call_expression** `GetReExp()`
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1433) **assignment_expression** `nDecMoney = GetReExpMoney ( nReExp )`
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1433) **call_expression** `GetReExpMoney ( nReExp )`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1436) **assignment_expression** `MsgFB.nDecExp = nDecExp`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1437) **assignment_expression** `MsgFB.nReExp = nReExp`
- [L1438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1438) **assignment_expression** `MsgFB.nDecMoney = nDecMoney`
- [L1439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1439) **call_expression** `GLGaeaServer::GetInstance()`
- [L1439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1439) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1441) **return_statement** `return S_OK;`


### GLChar::MsgReqGetExpRecoveryNpc — [L1445–1465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1445-L1465)

`HRESULT GLChar::MsgReqGetExpRecoveryNpc ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1448) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM )`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1448) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM )`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1448) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM )`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1448) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM )`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1448) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM ) \|\| defined ( MY_PARAM )`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1448) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM ) \|\| defined ( MY_PARAM ) \|\| defined ( PH_PARAM )`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1448) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM ) \|\| defined ( MY_PARAM ) \|\| defined ( PH_PARAM ) \|\| defined ( CH_PARAM )`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1448) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM ) \|\| defined ( MY_PARAM ) \|\| defined ( PH_PARAM ) \|\| defined ( CH_PARAM ) \|\| defined ( TW_PARAM )`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1448) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM ) \|\| defined ( MY_PARAM ) \|\| defined ( PH_PARAM ) \|\| defined ( CH_PARAM ) \|\| defined ( TW_PARAM ) \|\| defined ( HK_PARAM )`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1448) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM ) \|\| defined ( MY_PARAM ) \|\| defined ( PH_PARAM ) \|\| defined ( CH_PARAM ) \|\| defined ( TW_PARAM ) \|\| defined ( HK_PARAM ) \|\| defined ( GS_PARAM )`
- [L1449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1449) **cast_expression** `(GLMSG::SNETPC_REQ_GETEXP_RECOVERY_NPC *)nmg`
- [L1449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1449) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_GETEXP_RECOVERY_NPC *)nmg`
- [L1452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1452) **init_declarator** `nReExp = 0`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1453) **init_declarator** `nDecMoney = 0`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1455) **assignment_expression** `nReExp = m_lnReExp`
- [L1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1456) **assignment_expression** `nDecMoney = GetReExpMoney ( nReExp )`
- [L1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1456) **call_expression** `GetReExpMoney ( nReExp )`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1458) **assignment_expression** `MsgFB.nReExp = nReExp`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1459) **assignment_expression** `MsgFB.nDecMoney = nDecMoney`
- [L1460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1460) **assignment_expression** `MsgFB.dwNPCID = pNetMsg->dwNPCID`
- [L1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1461) **call_expression** `GLGaeaServer::GetInstance()`
- [L1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1461) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1464) **return_statement** `return S_OK;`


### GLChar::MsgReqRecoveryNpc — [L1468–1552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1468-L1552)

`HRESULT GLChar::MsgReqRecoveryNpc ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1471) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM )`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1471) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM )`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1471) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM )`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1471) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM )`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1471) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM ) \|\| defined ( MY_PARAM )`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1471) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM ) \|\| defined ( MY_PARAM ) \|\| defined ( PH_PARAM )`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1471) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM ) \|\| defined ( MY_PARAM ) \|\| defined ( PH_PARAM ) \|\| defined ( CH_PARAM )`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1471) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM ) \|\| defined ( MY_PARAM ) \|\| defined ( PH_PARAM ) \|\| defined ( CH_PARAM ) \|\| defined ( TW_PARAM )`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1471) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM ) \|\| defined ( MY_PARAM ) \|\| defined ( PH_PARAM ) \|\| defined ( CH_PARAM ) \|\| defined ( TW_PARAM ) \|\| defined ( HK_PARAM )`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1471) **binary_expression** `defined( _RELEASED ) \|\| defined ( KRT_PARAM ) \|\| defined ( KR_PARAM ) \|\| defined ( TH_PARAM ) \|\| defined ( MYE_PARAM ) \|\| defined ( MY_PARAM ) \|\| defined ( PH_PARAM ) \|\| defined ( CH_PARAM ) \|\| defined ( TW_PARAM ) \|\| defined ( HK_PARAM ) \|\| defined ( GS_PARAM )`
- [L1472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1472) **cast_expression** `(GLMSG::SNETPC_REQ_RECOVERY_NPC *)nmg`
- [L1472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1472) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_RECOVERY_NPC *)nmg`
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1475) **init_declarator** `nReExp = 0`
- [L1476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1476) **init_declarator** `nDecMoney = 0`
- [L1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1478) **assignment_expression** `nReExp = m_lnReExp`
- [L1479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1479) **assignment_expression** `nDecMoney = GetReExpMoney ( nReExp )`
- [L1479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1479) **call_expression** `GetReExpMoney ( nReExp )`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1481) **binary_expression** `nDecMoney > m_lnMoney`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1481) **if_statement** `if ( nDecMoney > m_lnMoney )`
- [L1483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1483) **assignment_expression** `MsgFB.emFB = EMREQ_RECOVERY_NPC_FB_NOMONEY`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1484) **call_expression** `GLGaeaServer::GetInstance()`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1484) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1485) **return_statement** `return E_FAIL;`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1488) **binary_expression** `nReExp <= 0`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1488) **if_statement** `if ( nReExp <= 0 )`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1490) **assignment_expression** `MsgFB.emFB = EMREQ_RECOVERY_NPC_FB_NOREEXP`
- [L1491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1491) **call_expression** `GLGaeaServer::GetInstance()`
- [L1491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1491) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1492) **return_statement** `return E_FAIL;`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1496) **call_expression** `m_pLandMan->GetCrow ( pNetMsg->dwNPCID )`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1496) **init_declarator** `pCrow = m_pLandMan->GetCrow ( pNetMsg->dwNPCID )`
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1497) **if_statement** `if ( !pCrow )`
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1497) **unary_expression** `!pCrow`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1499) **assignment_expression** `MsgFB.emFB = EMREQ_RECOVERY_NPC_FB_FAIL`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1500) **call_expression** `GLGaeaServer::GetInstance()`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1500) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1501) **return_statement** `return E_FAIL;`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1504) **binary_expression** `m_vPos-pCrow->GetPosition()`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1504) **call_expression** `D3DXVECTOR3(m_vPos-pCrow->GetPosition())`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1504) **call_expression** `D3DXVec3Length ( &D3DXVECTOR3(m_vPos-pCrow->GetPosition()) )`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1504) **call_expression** `pCrow->GetPosition()`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1504) **init_declarator** `fDist = D3DXVec3Length ( &D3DXVECTOR3(m_vPos-pCrow->GetPosition()) )`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1505) **binary_expression** `pCrow->GetBodyRadius() + GETBODYRADIUS()`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1505) **binary_expression** `pCrow->GetBodyRadius() + GETBODYRADIUS() + 30`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1505) **call_expression** `GETBODYRADIUS()`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1505) **call_expression** `pCrow->GetBodyRadius()`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1505) **cast_expression** `(float) (pCrow->GetBodyRadius() + GETBODYRADIUS() + 30)`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1505) **init_declarator** `fTalkRange = (float) (pCrow->GetBodyRadius() + GETBODYRADIUS() + 30)`
- [L1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1506) **binary_expression** `fTalkRange + 20`
- [L1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1506) **init_declarator** `fTalkableDis = fTalkRange + 20`
- [L1508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1508) **binary_expression** `fDist>fTalkableDis`
- [L1508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1508) **if_statement** `if ( fDist>fTalkableDis )`
- [L1510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1510) **assignment_expression** `MsgFB.emFB = EMREQ_RECOVERY_NPC_FB_NOTUSE`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1511) **call_expression** `GLGaeaServer::GetInstance()`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1511) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1512) **return_statement** `return E_FAIL;`
- [L1515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1515) **call_expression** `CheckMoneyUpdate( m_lnMoney, nDecMoney, FALSE, "<string>" )`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1516) **assignment_expression** `m_bMoneyUpdate = TRUE`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1518) **assignment_expression** `m_sExperience.lnNow += m_lnReExp`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1519) **assignment_expression** `m_lnMoney -= nDecMoney`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1520) **assignment_expression** `m_lnReExp = 0`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1523) **assignment_expression** `MsgFB.emFB = EMREQ_RECOVERY_NPC_FB_OK`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1524) **assignment_expression** `MsgFB.nReExp = nReExp`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1525) **call_expression** `GLGaeaServer::GetInstance()`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1525) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&MsgFB)`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1528) **assignment_expression** `NetMsgMoney.lnMoney = m_lnMoney`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1529) **call_expression** `GLGaeaServer::GetInstance()`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1529) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgMoney )`
- [L1535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1535) **call_expression** `GLITEMLMT::GetInstance()`
- [L1535–1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1535-L1544) **call_expression** `GLITEMLMT::GetInstance().ReqAction ( m_dwCharID, // 당사자. EMLOGACT_RECOVERY_NPC, // 행위. ID_CHAR, 0, // 상대방. nReExp, // exp 0, // bright 0, // life (int)nDecMoney // money )`
- [L1543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1543) **cast_expression** `(int)nDecMoney`
- [L1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1549) **return_statement** `return S_OK;`


### GLChar::MsgReqFriendFld — [L1557–1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1557-L1746)

`inline HRESULT GLChar::MsgReqFriendFld ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1559) **cast_expression** `(GLMSG::SNETPC_2_FRIEND_FLD *)nmg`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1559) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_2_FRIEND_FLD *)nmg`
- [L1563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1563) **call_expression** `m_cInventory.GetItem ( pNetMsg->wItemPosX, pNetMsg->wItemPosY )`
- [L1563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1563) **init_declarator** `*pINVENITEM = m_cInventory.GetItem ( pNetMsg->wItemPosX, pNetMsg->wItemPosY )`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1564) **if_statement** `if ( !pINVENITEM )`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1564) **unary_expression** `!pINVENITEM`
- [L1566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1566) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_NO_ITEM`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1567) **call_expression** `GLGaeaServer::GetInstance()`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1567) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1568) **return_statement** `return S_FALSE;`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1571) **call_expression** `CheckCoolTime( pINVENITEM->sItemCustom.sNativeID )`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1571) **if_statement** `if ( CheckCoolTime( pINVENITEM->sItemCustom.sNativeID ) )`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1571) **return_statement** `return S_FALSE;`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1573) **call_expression** `GLItemMan::GetInstance()`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1573) **call_expression** `GLItemMan::GetInstance().GetItem ( pINVENITEM->sItemCustom.sNativeID )`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1573) **init_declarator** `*pITEM_DATA = GLItemMan::GetInstance().GetItem ( pINVENITEM->sItemCustom.sNativeID )`
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1574) **if_statement** `if ( !pITEM_DATA )`
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1574) **unary_expression** `!pITEM_DATA`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1576) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_NO_ITEM`
- [L1577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1577) **call_expression** `GLGaeaServer::GetInstance()`
- [L1577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1577) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1578) **return_statement** `return S_FALSE;`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1581) **binary_expression** `pITEM_DATA->sBasicOp.emItemType!=ITEM_2FRIEND`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1581) **if_statement** `if ( pITEM_DATA->sBasicOp.emItemType!=ITEM_2FRIEND )`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1583) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_NO_ITEM`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1584) **call_expression** `GLGaeaServer::GetInstance()`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1584) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1585) **return_statement** `return S_FALSE;`
- [L1589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1589) **call_expression** `IsValidBody()`
- [L1589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1589) **if_statement** `if ( !IsValidBody() )`
- [L1589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1589) **unary_expression** `!IsValidBody()`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1591) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_MY_CONDITION`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1592) **call_expression** `GLGaeaServer::GetInstance()`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1592) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1593) **return_statement** `return FALSE;`
- [L1597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1597) **call_expression** `m_sCONFTING.IsCONFRONTING()`
- [L1597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1597) **if_statement** `if ( m_sCONFTING.IsCONFRONTING() )`
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1599) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_MY_CONDITION`
- [L1600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1600) **call_expression** `GLGaeaServer::GetInstance()`
- [L1600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1600) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1601) **return_statement** `return FALSE;`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1605) **call_expression** `m_sTrade.Valid()`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1605) **if_statement** `if ( m_sTrade.Valid() )`
- [L1607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1607) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_MY_CONDITION`
- [L1608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1608) **call_expression** `GLGaeaServer::GetInstance()`
- [L1608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1608) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1609) **return_statement** `return FALSE;`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1612) **call_expression** `GLGaeaServer::GetInstance()`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1612) **call_expression** `GLGaeaServer::GetInstance().FindMapNode ( pNetMsg->sFriendMapID )`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1612) **init_declarator** `*pMapNode = GLGaeaServer::GetInstance().FindMapNode ( pNetMsg->sFriendMapID )`
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1613) **if_statement** `if ( !pMapNode )`
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1613) **unary_expression** `!pMapNode`
- [L1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1615) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_FAIL`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1616) **call_expression** `GLGaeaServer::GetInstance()`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1616) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1617) **return_statement** `return FALSE;`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1620) **if_statement** `if ( pMapNode->bBattleZone )`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1622) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_MAP_CONDITION`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1623) **call_expression** `GLGaeaServer::GetInstance()`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1623) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1624) **return_statement** `return FALSE;`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1627) **if_statement** `if ( pMapNode->bCDMZone )`
- [L1629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1629) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_MAP_CONDITION`
- [L1630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1630) **call_expression** `GLGaeaServer::GetInstance()`
- [L1630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1630) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1631) **return_statement** `return FALSE;`
- [L1635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1635) **if_statement** `if ( pMapNode->bPVPTyrannyZone )`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1637) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_MAP_CONDITION`
- [L1638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1638) **call_expression** `GLGaeaServer::GetInstance()`
- [L1638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1638) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1639) **return_statement** `return FALSE;`
- [L1643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1643) **if_statement** `if ( pMapNode->bPVPSchoolWarsZone )`
- [L1645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1645) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_MAP_CONDITION`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1646) **call_expression** `GLGaeaServer::GetInstance()`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1646) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1647) **return_statement** `return FALSE;`
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1651) **if_statement** `if ( pMapNode->bPVPCaptureTheFlagZone )`
- [L1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1653) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_MAP_CONDITION`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1654) **call_expression** `GLGaeaServer::GetInstance()`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1654) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1655) **return_statement** `return FALSE;`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1659) **call_expression** `GLGaeaServer::GetInstance()`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1659) **call_expression** `GLGaeaServer::GetInstance().GetLevelRequire(pNetMsg->sFriendMapID)`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1659) **init_declarator** `* pLEVEL_REQUIRE = GLGaeaServer::GetInstance().GetLevelRequire(pNetMsg->sFriendMapID)`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1660) **if_statement** `if ( !pLEVEL_REQUIRE )`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1660) **unary_expression** `!pLEVEL_REQUIRE`
- [L1662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1662) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_FAIL`
- [L1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1663) **call_expression** `GLGaeaServer::GetInstance()`
- [L1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1663) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1664) **return_statement** `return FALSE;`
- [L1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1667) **binary_expression** `m_dwUserLvl < USER_GM3`
- [L1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1667) **if_statement** `if ( m_dwUserLvl < USER_GM3 )`
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1669) **binary_expression** `pLEVEL_REQUIRE->ISCOMPLETE(this)!=EMREQUIRE_COMPLETE`
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1669) **call_expression** `pLEVEL_REQUIRE->ISCOMPLETE(this)`
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1669) **if_statement** `if ( pLEVEL_REQUIRE->ISCOMPLETE(this)!=EMREQUIRE_COMPLETE )`
- [L1671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1671) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_MAP_CONDITION`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1672) **call_expression** `GLGaeaServer::GetInstance()`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1672) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1673) **return_statement** `return FALSE;`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1679) **call_expression** `GET_PK_LEVEL()`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1679) **init_declarator** `dwPK_LEVEL = GET_PK_LEVEL()`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1680) **binary_expression** `dwPK_LEVEL != UINT_MAX`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1680) **binary_expression** `dwPK_LEVEL != UINT_MAX && dwPK_LEVEL>GLCONST_CHAR::dwPK_RECALL_ENABLE_LEVEL`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1680) **binary_expression** `dwPK_LEVEL>GLCONST_CHAR::dwPK_RECALL_ENABLE_LEVEL`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1680) **if_statement** `if ( dwPK_LEVEL != UINT_MAX && dwPK_LEVEL>GLCONST_CHAR::dwPK_RECALL_ENABLE_LEVEL )`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1682) **assignment_expression** `MsgFB.emFB = EM2FRIEND_FB_PK_CONDITION`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1683) **call_expression** `GLGaeaServer::GetInstance()`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1683) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1684) **return_statement** `return E_FAIL;`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1688) **call_expression** `DoDrugInvenItem ( pNetMsg->wItemPosX, pNetMsg->wItemPosY, true )`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1690) **init_declarator** `sMAPID = pNetMsg->sFriendMapID`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1692) **init_declarator** `vPOS = pNetMsg->vFriendPos`
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1696) **call_expression** `GLGaeaServer::GetInstance()`
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1696) **call_expression** `GLGaeaServer::GetInstance().ReserveDropOutPet ( SDROPOUTPETINFO(m_dwPetGUID,true,true) )`
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1696) **call_expression** `SDROPOUTPETINFO(m_dwPetGUID,true,true)`
- [L1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1698) **call_expression** `GLGaeaServer::GetInstance()`
- [L1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1698) **call_expression** `GLGaeaServer::GetInstance().SaveVehicle( m_dwClientID, m_dwGaeaID, true )`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1701) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1701) **for_statement** `for ( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1701) **init_declarator** `i=0`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1701) **update_expression** `++i`
- [L1702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1702) **call_expression** `GLGaeaServer::GetInstance()`
- [L1702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1702) **call_expression** `GLGaeaServer::GetInstance().ReserveDropOutSummon ( m_dwSummonGUID_FLD[i] )`
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1705) **binary_expression** `pMapNode->dwFieldSID!=GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1705) **call_expression** `GLGaeaServer::GetInstance()`
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1705) **call_expression** `GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1705) **if_statement** `if ( pMapNode->dwFieldSID!=GLGaeaServer::GetInstance().GetFieldSvrID() )`
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1708) **assignment_expression** `NetMsgAg.sMAPID = sMAPID`
- [L1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1709) **assignment_expression** `NetMsgAg.dwGATEID = dwGATEID`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1710) **assignment_expression** `NetMsgAg.vPOS = vPOS`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1711) **call_expression** `GLGaeaServer::GetInstance()`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1711) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( m_dwClientID, &NetMsgAg )`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1717) **init_declarator** `sCurMapID = m_sMapID`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1719) **call_expression** `GLGaeaServer::GetInstance()`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1719) **call_expression** `GLGaeaServer::GetInstance().RequestInvenRecallThisSvr ( this, sMAPID, dwGATEID, vPOS )`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1719) **init_declarator** `bOK = GLGaeaServer::GetInstance().RequestInvenRecallThisSvr ( this, sMAPID, dwGATEID, vPOS )`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1720) **if_statement** `if ( !bOK )`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1720) **unary_expression** `!bOK`
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1722) **assignment_expression** `NetMsgFB.emFB = EMREQ_RECALL_FB_FAIL`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1723) **call_expression** `GLGaeaServer::GetInstance()`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1723) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgFB )`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1724) **return_statement** `return FALSE;`
- [L1728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1728) **binary_expression** `sCurMapID != sMAPID`
- [L1728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1728) **if_statement** `if ( sCurMapID != sMAPID )`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1730) **binary_expression** `i<EMBLOW_MULTI`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1730) **call_expression** `DISABLEBLOW ( i )`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1730) **for_statement** `for ( int i=0; i<EMBLOW_MULTI; ++i )`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1730) **init_declarator** `i=0`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1730) **update_expression** `++i`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1731) **binary_expression** `i<SKILLFACT_SIZE`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1731) **call_expression** `DISABLESKEFF ( i )`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1731) **for_statement** `for ( int i=0; i<SKILLFACT_SIZE; ++i )`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1731) **init_declarator** `i=0`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1731) **update_expression** `++i`
- [L1732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1732) **call_expression** `DISABLEALLLANDEFF()`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1735) **call_expression** `ResetAction()`
- [L1739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1739) **assignment_expression** `NetMsgFB.emFB = EMREQ_RECALL_FB_OK`
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1740) **assignment_expression** `NetMsgFB.sMAPID = sMAPID`
- [L1741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1741) **assignment_expression** `NetMsgFB.vPOS = m_vPos`
- [L1742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1742) **call_expression** `GLGaeaServer::GetInstance()`
- [L1742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1742) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( m_dwClientID, &NetMsgFB )`
- [L1745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1745) **return_statement** `return S_OK;`


### GLChar::MsgReqMove2CharFld — [L1748–1841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1748-L1841)

`inline HRESULT GLChar::MsgReqMove2CharFld ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1750) **cast_expression** `(GLMSG::SNETPC_GM_MOVE2CHAR_FLD *)nmg`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1750) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_GM_MOVE2CHAR_FLD *)nmg`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1754) **call_expression** `IsValidBody()`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1754) **if_statement** `if ( !IsValidBody() )`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1754) **unary_expression** `!IsValidBody()`
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1756) **assignment_expression** `MsgFB.emFB = EMGM_MOVE2CHAR_FB_MY_CONDITION`
- [L1757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1757) **call_expression** `GLGaeaServer::GetInstance()`
- [L1757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1757) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1758) **return_statement** `return FALSE;`
- [L1762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1762) **call_expression** `m_sCONFTING.IsCONFRONTING()`
- [L1762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1762) **if_statement** `if ( m_sCONFTING.IsCONFRONTING() )`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1764) **assignment_expression** `MsgFB.emFB = EMGM_MOVE2CHAR_FB_MY_CONDITION`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1765) **call_expression** `GLGaeaServer::GetInstance()`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1765) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1766) **return_statement** `return FALSE;`
- [L1770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1770) **call_expression** `m_sTrade.Valid()`
- [L1770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1770) **if_statement** `if ( m_sTrade.Valid() )`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1772) **assignment_expression** `MsgFB.emFB = EMGM_MOVE2CHAR_FB_MY_CONDITION`
- [L1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1773) **call_expression** `GLGaeaServer::GetInstance()`
- [L1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1773) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1774) **return_statement** `return FALSE;`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1777) **call_expression** `GLGaeaServer::GetInstance()`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1777) **call_expression** `GLGaeaServer::GetInstance().FindMapNode ( pNetMsg->sToMapID )`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1777) **init_declarator** `*pMapNode = GLGaeaServer::GetInstance().FindMapNode ( pNetMsg->sToMapID )`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1778) **if_statement** `if ( !pMapNode )`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1778) **unary_expression** `!pMapNode`
- [L1780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1780) **assignment_expression** `MsgFB.emFB = EMGM_MOVE2CHAR_FB_FAIL`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1781) **call_expression** `GLGaeaServer::GetInstance()`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1781) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &MsgFB )`
- [L1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1782) **return_statement** `return FALSE;`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1785) **init_declarator** `sMAPID = pNetMsg->sToMapID`
- [L1787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1787) **init_declarator** `vPOS = pNetMsg->vToPos`
- [L1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1791) **call_expression** `GLGaeaServer::GetInstance()`
- [L1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1791) **call_expression** `GLGaeaServer::GetInstance().ReserveDropOutPet ( SDROPOUTPETINFO(m_dwPetGUID,false,true) )`
- [L1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1791) **call_expression** `SDROPOUTPETINFO(m_dwPetGUID,false,true)`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1793) **call_expression** `GLGaeaServer::GetInstance()`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1793) **call_expression** `GLGaeaServer::GetInstance().SetActiveVehicle( m_dwClientID, m_dwGaeaID, false )`
- [L1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1796) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1796) **for_statement** `for ( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1796) **init_declarator** `i=0`
- [L1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1796) **update_expression** `++i`
- [L1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1797) **call_expression** `GLGaeaServer::GetInstance()`
- [L1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1797) **call_expression** `GLGaeaServer::GetInstance().ReserveDropOutSummon ( m_dwSummonGUID_FLD[i] )`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1800) **binary_expression** `pMapNode->dwFieldSID!=GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1800) **call_expression** `GLGaeaServer::GetInstance()`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1800) **call_expression** `GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1800) **if_statement** `if ( pMapNode->dwFieldSID!=GLGaeaServer::GetInstance().GetFieldSvrID() )`
- [L1803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1803) **assignment_expression** `NetMsgAg.sMAPID = sMAPID`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1804) **assignment_expression** `NetMsgAg.dwGATEID = dwGATEID`
- [L1805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1805) **assignment_expression** `NetMsgAg.vPOS = vPOS`
- [L1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1806) **call_expression** `GLGaeaServer::GetInstance()`
- [L1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1806) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( m_dwClientID, &NetMsgAg )`
- [L1812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1812) **init_declarator** `sCurMapID = m_sMapID`
- [L1814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1814) **call_expression** `GLGaeaServer::GetInstance()`
- [L1814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1814) **call_expression** `GLGaeaServer::GetInstance().RequestInvenRecallThisSvr ( this, sMAPID, dwGATEID, vPOS )`
- [L1814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1814) **init_declarator** `bOK = GLGaeaServer::GetInstance().RequestInvenRecallThisSvr ( this, sMAPID, dwGATEID, vPOS )`
- [L1815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1815) **if_statement** `if ( !bOK )`
- [L1815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1815) **unary_expression** `!bOK`
- [L1817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1817) **assignment_expression** `NetMsgFB.emFB = EMREQ_RECALL_FB_FAIL`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1818) **call_expression** `GLGaeaServer::GetInstance()`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1818) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgFB )`
- [L1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1819) **return_statement** `return FALSE;`
- [L1823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1823) **binary_expression** `sCurMapID != sMAPID`
- [L1823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1823) **if_statement** `if ( sCurMapID != sMAPID )`
- [L1825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1825) **binary_expression** `i<EMBLOW_MULTI`
- [L1825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1825) **call_expression** `DISABLEBLOW ( i )`
- [L1825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1825) **for_statement** `for ( int i=0; i<EMBLOW_MULTI; ++i )`
- [L1825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1825) **init_declarator** `i=0`
- [L1825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1825) **update_expression** `++i`
- [L1826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1826) **binary_expression** `i<SKILLFACT_SIZE`
- [L1826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1826) **call_expression** `DISABLESKEFF ( i )`
- [L1826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1826) **for_statement** `for ( int i=0; i<SKILLFACT_SIZE; ++i )`
- [L1826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1826) **init_declarator** `i=0`
- [L1826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1826) **update_expression** `++i`
- [L1827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1827) **call_expression** `DISABLEALLLANDEFF()`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1830) **call_expression** `ResetAction()`
- [L1834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1834) **assignment_expression** `NetMsgFB.emFB = EMREQ_RECALL_FB_OK`
- [L1835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1835) **assignment_expression** `NetMsgFB.sMAPID = sMAPID`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1836) **assignment_expression** `NetMsgFB.vPOS = m_vPos`
- [L1837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1837) **call_expression** `GLGaeaServer::GetInstance()`
- [L1837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1837) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( m_dwClientID, &NetMsgFB )`
- [L1840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1840) **return_statement** `return S_OK;`


### GLChar::MsgReqLevelUp — [L1843–1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1843-L1973)

`inline HRESULT GLChar::MsgReqLevelUp ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1845) **call_expression** `GLGaeaServer::GetInstance()`
- [L1845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1845) **if_statement** `if( GLGaeaServer::GetInstance().m_bEmptyMsg )`
- [L1845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1845) **return_statement** `return S_OK;`
- [L1846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1846) **call_expression** `VALID_LEVELUP()`
- [L1846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1846) **if_statement** `if ( VALID_LEVELUP() )`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1850) **call_expression** `LEVLEUP ( !m_bVietnamLevelUp )`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1850) **unary_expression** `!m_bVietnamLevelUp`
- [L1854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1854) **call_expression** `QuestStartFromGetLEVEL ( m_wLevel )`
- [L1858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1858) **call_expression** `DoQuestLevel ()`
- [L1861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1861) **call_expression** `DoActivityLevel()`
- [L1865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1865) **assignment_expression** `NetMsg.wLevel = m_wLevel`
- [L1866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1866) **assignment_expression** `NetMsg.wStatsPoint = m_wStatsPoint`
- [L1867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1867) **assignment_expression** `NetMsg.dwSkillPoint = m_dwSkillPoint`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1868) **assignment_expression** `NetMsg.bInitNowLevel = !m_bVietnamLevelUp`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1868) **unary_expression** `!m_bVietnamLevelUp`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1869) **assignment_expression** `NetMsg.sMapID = m_sMapID`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1870) **call_expression** `GLGaeaServer::GetInstance()`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1870) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(m_dwClientID,&NetMsg)`
- [L1874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1874) **assignment_expression** `NetMsgBrd.dwGaeaID = m_dwGaeaID`
- [L1875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1875) **call_expression** `SendMsgViewAround ( reinterpret_cast<NET_MSG_GENERIC*>(&NetMsgBrd) )`
- [L1875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1875) **call_expression** `reinterpret_cast<NET_MSG_GENERIC*>(&NetMsgBrd)`
- [L1878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1878) **call_expression** `MsgSendUpdateState()`
- [L1882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1882) **binary_expression** `m_wLevel > 20`
- [L1882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1882) **if_statement** `if( m_wLevel > 20 )`
- [L1884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1884) **call_expression** `GLITEMLMT::GetInstance()`
- [L1884–1890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1884-L1890) **call_expression** `GLITEMLMT::GetInstance().ReqAction( m_dwCharID, // 당사자. EMLOGACT_LEV_UP, // 행위. ID_CHAR, 0, // 상대방. m_sExperience.lnNow, // exp 0, // bright 0, // life 0 )`
- [L1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1893) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1893) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1893) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1894) **if_statement** `if( m_bTracingUser )`
- [L1897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1897) **assignment_expression** `TracingMsg.nUserNum = GetUserID()`
- [L1897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1897) **call_expression** `GetUserID()`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1898) **binary_expression** `USR_ID_LENGTH+1`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1898) **call_expression** `StringCchCopy( TracingMsg.szAccount, USR_ID_LENGTH+1, m_szUID )`
- [L1901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1901) **call_expression** `strTemp.Format( "<string>", m_szUID, m_szName, m_wLevel )`
- [L1903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1903) **call_expression** `StringCchCopy( TracingMsg.szLogMsg, TRACING_LOG_SIZE, strTemp.GetString() )`
- [L1903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1903) **call_expression** `strTemp.GetString()`
- [L1905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1905) **call_expression** `m_pGLGaeaServer->SENDTOAGENT( m_dwClientID, &TracingMsg )`
- [L1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1911) **call_expression** `GLGaeaServer::GetInstance()`
- [L1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1911) **init_declarator** `sEventState = GLGaeaServer::GetInstance().m_sEventState`
- [L1912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1912) **if_statement** `if( sEventState.bEventStart )`
- [L1914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1914) **binary_expression** `m_bEventApply == TRUE`
- [L1914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1914) **if_statement** `if( m_bEventApply == TRUE )`
- [L1916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1916) **binary_expression** `sEventState.MaxEventLevel < GETLEVEL()`
- [L1916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1916) **binary_expression** `sEventState.MinEventLevel > GETLEVEL()`
- [L1916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1916) **binary_expression** `sEventState.MinEventLevel > GETLEVEL() \|\| sEventState.MaxEventLevel < GETLEVEL()`
- [L1916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1916) **call_expression** `GETLEVEL()`
- [L1916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1916) **if_statement** `if( sEventState.MinEventLevel > GETLEVEL() \|\| sEventState.MaxEventLevel < GETLEVEL() )`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1918) **assignment_expression** `m_bEventApply = FALSE`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1921) **binary_expression** `sEventState.MaxEventLevel >= GETLEVEL()`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1921) **binary_expression** `sEventState.MinEventLevel <= GETLEVEL()`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1921) **binary_expression** `sEventState.MinEventLevel <= GETLEVEL() && sEventState.MaxEventLevel >= GETLEVEL()`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1921) **call_expression** `GETLEVEL()`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1921) **if_statement** `if( sEventState.MinEventLevel <= GETLEVEL() && sEventState.MaxEventLevel >= GETLEVEL() )`
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1923) **call_expression** `CTime::GetCurrentTime()`
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1923) **init_declarator** `crtTime = CTime::GetCurrentTime()`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1924) **assignment_expression** `m_sEventTime.loginTime = crtTime.GetTime()`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1924) **call_expression** `crtTime.GetTime()`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1927) **assignment_expression** `NetMsg.restartTime = crtTime.GetTime()`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1927) **call_expression** `crtTime.GetTime()`
- [L1928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1928) **call_expression** `GLGaeaServer::GetInstance()`
- [L1928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1928) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT(m_dwClientID,&NetMsg)`
- [L1929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1929) **assignment_expression** `m_bEventApply = TRUE`
- [L1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1934) **if_statement** `if( m_bVietnamLevelUp )`
- [L1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1936) **call_expression** `m_sExperience.ISOVER()`
- [L1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1936) **if_statement** `if ( m_sExperience.ISOVER() )`
- [L1941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1941) **call_expression** `MsgReqLevelUp ( (NET_MSG_GENERIC*) &NetMsg )`
- [L1941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1941) **cast_expression** `(NET_MSG_GENERIC*) &NetMsg`
- [L1943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1943) **assignment_expression** `m_lnLastSendExp = m_sExperience.lnNow`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1949) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1949) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1949) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_W`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1949) **if_statement** `if( m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W )`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1951) **binary_expression** `m_wLevel > GLCONST_CHAR::wMAX_EXTREME_LEVEL`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1951) **if_statement** `if ( m_wLevel > GLCONST_CHAR::wMAX_EXTREME_LEVEL )`
- [L1953–1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1953-L1954) **call_expression** `HACKINGLOG_WRITE( "<string>", m_szUID, m_szName, m_wLevel, m_sExperience.lnNow, m_sExperience.lnMax )`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1956) **assignment_expression** `m_sExperience.lnMax = GLOGICEX::GLNEEDEXP2(GLCONST_CHAR::wMAX_EXTREME_LEVEL)`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1956) **call_expression** `GLOGICEX::GLNEEDEXP2(GLCONST_CHAR::wMAX_EXTREME_LEVEL)`
- [L1959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1959) **binary_expression** `m_wLevel > GLCONST_CHAR::wMAX_LEVEL`
- [L1959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1959) **if_statement** `if ( m_wLevel > GLCONST_CHAR::wMAX_LEVEL )`
- [L1961–1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp#L1961-L1962) **call_expression** `HACKINGLOG_WRITE( "<string>", m_szUID, m_szName, m_wLevel, m_sExperience.lnNow, m_sExperience.lnMax )`
