# RanSource/Lib_Client/G-Logic/GLCrow.cpp — part 2

[Back to file index](GLCrow.cpp.md)

- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L938) **call_expression** `int(m_fIdleTime*UNITANIKEY_PERSEC)`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L938) **init_declarator** `wThisKey = int(m_fIdleTime*UNITANIKEY_PERSEC)`
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L940) **binary_expression** `wThisKey >= wTotalKeys`
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L940) **if_statement** `if ( wThisKey >= wTotalKeys )`
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L940) **return_statement** `return FALSE;`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L942) **return_statement** `return TRUE;`


### GLCrow::ReqNetMsg_Drop — [L945–1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L945-L1001)

`NET_MSG_GENERIC* GLCrow::ReqNetMsg_Drop ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L948) **assignment_expression** `NetMsg = GLMSG::SNETDROP_CROW()`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L948) **call_expression** `GLMSG::SNETDROP_CROW()`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L950) **init_declarator** `&dropCrow = NetMsg.Data`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L951) **assignment_expression** `dropCrow.sNativeID = m_sNativeID`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L953) **assignment_expression** `dropCrow.sMapID = m_sMapID`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L954) **assignment_expression** `dropCrow.dwCeID = m_dwCeID`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L955) **assignment_expression** `dropCrow.dwGlobID = m_dwGlobID`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L956) **assignment_expression** `dropCrow.vPos = m_vPos`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L957) **assignment_expression** `dropCrow.vDir = m_vDir`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L959) **assignment_expression** `dropCrow.dwNowHP = m_dwNowHP`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L960) **assignment_expression** `dropCrow.wNowMP = m_wNowMP`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L962) **assignment_expression** `dropCrow.fScale = m_fScale`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L964) **binary_expression** `m_fAge < 0.6f`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L964) **if_statement** `if ( m_fAge < 0.6f )`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L965) **assignment_expression** `dropCrow.dwFLAGS \|= SDROP_CROW::CROW_GEM`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L967) **assignment_expression** `dropCrow.emAction = m_Action`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L968) **assignment_expression** `dropCrow.dwActState = m_dwActState`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L969) **assignment_expression** `dropCrow.TargetID = m_TargetID`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L972) **assignment_expression** `dropCrow.m_wTyrannyOwner = m_wTyrannyOwner`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L975) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L975) **for_statement** `for( int i=0; i<TYRANNY_SCHOOL_SIZE; ++i )`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L975) **init_declarator** `i=0`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L975) **update_expression** `++i`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L976) **assignment_expression** `dropCrow.m_fTyrannyDamage[i] = m_fTyrannyDamage[i]`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L979) **assignment_expression** `dropCrow.m_bCaptureTheFlagCrowHide = m_bCaptureTheFlagCrowHide`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L981) **binary_expression** `dropCrow.emAction==GLAT_MOVE`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L981) **if_statement** `if ( dropCrow.emAction==GLAT_MOVE )`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L983) **call_expression** `m_actorMove.PathIsActive()`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L983) **if_statement** `if ( m_actorMove.PathIsActive() )`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L985) **assignment_expression** `dropCrow.TargetID.vPos = m_actorMove.GetTargetPosition()`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L985) **call_expression** `m_actorMove.GetTargetPosition()`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L988) **assignment_expression** `dropCrow.vStartPos = m_vStartPos`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L989) **assignment_expression** `dropCrow.sNextWaypoint = m_actorMove.GetNextWayPoint ()`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L989) **call_expression** `m_actorMove.GetNextWayPoint ()`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L993) **assignment_expression** `dropCrow.emAction = GLAT_IDLE`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L997) **binary_expression** `i<SKILLFACT_SIZE`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L997) **call_expression** `dropCrow.sSKILLFACT[i].Assign ( m_sSKILLFACT[i], i )`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L997) **for_statement** `for ( int i=0; i<SKILLFACT_SIZE; ++i )`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L997) **init_declarator** `i=0`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L997) **update_expression** `++i`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L998) **assignment_expression** `dropCrow.sSTATEBLOWS[i] = m_sSTATEBLOWS[i]`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L998) **binary_expression** `i<EMBLOW_MULTI`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L998) **for_statement** `for ( int i=0; i<EMBLOW_MULTI; ++i )`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L998) **init_declarator** `i=0`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L998) **update_expression** `++i`
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1000) **cast_expression** `(NET_MSG_GENERIC*) &NetMsg`
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1000) **return_statement** `return (NET_MSG_GENERIC*) &NetMsg;`


### GLCrow::INSERT_PC_VIEW — [L1003–1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1003-L1009)

`inline void GLCrow::INSERT_PC_VIEW ( DWORD dwGAEAID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1005) **binary_expression** `m_dwPC_AMOUNT+16`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1005) **binary_expression** `m_vecPC_VIEW.size() < m_dwPC_AMOUNT+16`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1005) **call_expression** `m_vecPC_VIEW.size()`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1005) **if_statement** `if ( m_vecPC_VIEW.size() < m_dwPC_AMOUNT+16 )`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1006) **binary_expression** `m_dwPC_AMOUNT+16`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1006) **call_expression** `m_vecPC_VIEW.resize(m_dwPC_AMOUNT+16)`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1008) **assignment_expression** `m_vecPC_VIEW[m_dwPC_AMOUNT++] = dwGAEAID`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1008) **update_expression** `m_dwPC_AMOUNT++`


### GLCrow::UpdateViewAround — [L1011–1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1011-L1057)

`HRESULT GLCrow::UpdateViewAround ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1015) **assignment_expression** `m_dwPC_AMOUNT = 0`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1019) **assignment_expression** `nX = int ( m_vPos.x )`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1019) **call_expression** `int ( m_vPos.x )`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1020) **assignment_expression** `nZ = int ( m_vPos.z )`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1020) **call_expression** `int ( m_vPos.z )`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1021) **init_declarator** `* pQuadHead = NULL`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1022) **binary_expression** `nX+MAX_VIEWRANGE`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1022) **binary_expression** `nX-MAX_VIEWRANGE`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1022) **binary_expression** `nZ+MAX_VIEWRANGE`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1022) **binary_expression** `nZ-MAX_VIEWRANGE`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1022) **init_declarator** `bRect(nX+MAX_VIEWRANGE,nZ+MAX_VIEWRANGE,nX-MAX_VIEWRANGE,nZ-MAX_VIEWRANGE)`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1023) **call_expression** `m_pLandMan->GetLandTree()`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1023) **call_expression** `m_pLandMan->GetLandTree()->FindNodes ( bRect, m_pLandMan->GetLandTree()->GetRootNode(), &pQuadHead )`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1023) **call_expression** `m_pLandMan->GetLandTree()->GetRootNode()`
- [L1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1025) **call_expression** `GLGaeaServer::GetInstance()`
- [L1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1025) **init_declarator** `& glGaeaServer = GLGaeaServer::GetInstance()`
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1027) **init_declarator** `* pQuadNode = pQuadHead`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1028) **assignment_expression** `pQuadNode = pQuadNode->pFindNext`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1028) **for_statement** `for ( ; pQuadNode; pQuadNode = pQuadNode->pFindNext )`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1030) **init_declarator** `*pLandNode = pQuadNode->pData`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1031) **continue_statement** `continue;`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1031) **if_statement** `if( !pLandNode )`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1031) **unary_expression** `!pLandNode`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1032) **binary_expression** `pQuadNode->pData->m_PCList.m_dwAmount==0`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1032) **continue_statement** `continue;`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1032) **if_statement** `if ( pQuadNode->pData->m_PCList.m_dwAmount==0 )`
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1036) **init_declarator** `*pCharNode = pQuadNode->pData->m_PCList.m_pHead`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1037) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1037) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1039) **init_declarator** `*pPChar = pCharNode->Data`
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1040) **continue_statement** `continue;`
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1040) **if_statement** `if( !pPChar )`
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1040) **unary_expression** `!pPChar`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1043) **if_statement** `if ( !pPChar )`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1043) **unary_expression** `!pPChar`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1044) **continue_statement** `continue;`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1046) **call_expression** `glGaeaServer.GetChar ( pPChar->m_dwGaeaID )`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1046) **if_statement** `if ( !glGaeaServer.GetChar ( pPChar->m_dwGaeaID ) )`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1046) **unary_expression** `!glGaeaServer.GetChar ( pPChar->m_dwGaeaID )`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1047) **continue_statement** `continue;`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1049) **call_expression** `bRect.IsWithIn(nX,nZ)`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1049) **if_statement** `if ( bRect.IsWithIn(nX,nZ) )`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1051) **call_expression** `INSERT_PC_VIEW ( pPChar->m_dwGaeaID )`
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1056) **return_statement** `return S_OK;`


### GLCrow::SendMsgViewAround — [L1059–1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1059-L1078)

`HRESULT GLCrow::SendMsgViewAround ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1061) **init_declarator** `dwGAEAID = 0`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1062) **init_declarator** `* pPChar = NULL`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1064) **call_expression** `GLGaeaServer::GetInstance()`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1064) **init_declarator** `& glGaeaServer = GLGaeaServer::GetInstance()`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1065) **call_expression** `m_vecPC_VIEW.size()`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1065) **cast_expression** `(DWORD)m_vecPC_VIEW.size()`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1065) **init_declarator** `wSize = (DWORD)m_vecPC_VIEW.size()`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1067) **binary_expression** `i<m_dwPC_AMOUNT`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1067) **binary_expression** `i<m_dwPC_AMOUNT && i<wSize`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1067) **binary_expression** `i<wSize`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1067) **for_statement** `for ( DWORD i=0; i<m_dwPC_AMOUNT && i<wSize; ++i )`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1067) **init_declarator** `i=0`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1067) **update_expression** `++i`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1070) **assignment_expression** `pPChar = glGaeaServer.GetChar ( m_vecPC_VIEW[i] )`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1070) **call_expression** `glGaeaServer.GetChar ( m_vecPC_VIEW[i] )`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1071) **if_statement** `if ( pPChar )`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1073) **call_expression** `glGaeaServer.SENDTOCLIENT ( pPChar->m_dwClientID, nmg )`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1077) **return_statement** `return S_OK;`


### GLCrow::IsValidBody — [L1080–1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1080-L1083)

`BOOL GLCrow::IsValidBody () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1082) **binary_expression** `m_Action < GLAT_FALLING`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1082) **return_statement** `return ( m_Action < GLAT_FALLING );`


### GLCrow::IsDie — [L1085–1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1085-L1091)

`BOOL GLCrow::IsDie () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1087) **binary_expression** `m_Action==GLAT_DIE`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1087) **if_statement** `if ( m_Action==GLAT_DIE )`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1088) **return_statement** `return TRUE;`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1090) **return_statement** `return FALSE;`


### GLCrow::UpateAnimation — [L1094–1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1094-L1192)

`HRESULT GLCrow::UpateAnimation ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1096) **init_declarator** `hr=S_OK`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1098) **init_declarator** `fAnimation = fElapsedTime`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1100) **call_expression** `m_pSkinChar->GETCURMTYPE()`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1100) **init_declarator** `MType = m_pSkinChar->GETCURMTYPE()`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1101) **call_expression** `m_pSkinChar->GETCURSTYPE()`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1101) **init_declarator** `SType = m_pSkinChar->GETCURSTYPE()`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1102) **call_expression** `m_pSkinChar->GETCURANITIME()`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1102) **init_declarator** `fLIFETIME = m_pSkinChar->GETCURANITIME()`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1104) **switch_statement** `switch ( m_Action )`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1106) **case_statement** `case GLAT_IDLE`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1108) **call_expression** `m_pSkinChar->SELECTANI ( AN_GUARD_N, AN_SUB_NONE )`
- [L1111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1111) **if_statement** `if ( m_pSkinChar->m_pVehicle )`
- [L1112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1112) **call_expression** `m_pSkinChar->m_pVehicle->SELECTANI( AN_VEHICLE_STAY , AN_SUB_NONE )`
- [L1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1114) **break_statement** `break;`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1116) **case_statement** `case GLAT_TALK`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1117) **call_expression** `m_pSkinChar->SELECTANI ( AN_TALK, AN_SUB_NONE )`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1118) **call_expression** `TurnAction ( GLAT_IDLE )`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1118) **call_expression** `m_pSkinChar->ISENDANIM()`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1118) **if_statement** `if ( m_pSkinChar->ISENDANIM() )`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1119) **break_statement** `break;`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1121) **case_statement** `case GLAT_MOVE`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1123) **call_expression** `IsSTATE(EM_ACT_RUN)`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1123) **call_expression** `m_pSkinChar->SELECTANI ( AN_RUN, AN_SUB_NONE )`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1123) **if_statement** `if ( IsSTATE(EM_ACT_RUN) )`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1124) **call_expression** `m_pSkinChar->SELECTANI ( AN_WALK, AN_SUB_NONE )`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1127) **if_statement** `if ( m_pSkinChar->m_pVehicle )`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1128) **call_expression** `IsSTATE(EM_ACT_RUN)`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1128) **call_expression** `m_pSkinChar->m_pVehicle->SELECTANI( IsSTATE(EM_ACT_RUN) ? AN_VEHICLE_RUN : AN_VEHICLE_WALK, AN_SUB_NONE )`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1128) **conditional_expression** `IsSTATE(EM_ACT_RUN) ? AN_VEHICLE_RUN : AN_VEHICLE_WALK`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1130) **break_statement** `break;`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1132) **case_statement** `case GLAT_ATTACK`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1134) **call_expression** `m_pSkinChar->SELECTANI ( AN_ATTACK, AN_SUB_NONE )`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1135) **call_expression** `m_pSkinChar->ISENDANIM()`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1135) **if_statement** `if ( m_pSkinChar->ISENDANIM() )`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1137) **call_expression** `TurnAction ( GLAT_IDLE )`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1139) **break_statement** `break;`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1141) **case_statement** `case GLAT_SHOCK`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1143) **call_expression** `ShockProcess ( fElapsedTime )`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1143) **call_expression** `TurnAction ( GLAT_IDLE )`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1143) **if_statement** `if ( !ShockProcess ( fElapsedTime ) )`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1143) **unary_expression** `!ShockProcess ( fElapsedTime )`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1146) **if_statement** `if ( m_pSkinChar->m_pVehicle )`
- [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1147) **call_expression** `m_pSkinChar->m_pVehicle->SELECTANI( AN_VEHICLE_SHOCK, AN_SUB_NONE )`
- [L1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1149) **break_statement** `break;`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1151) **case_statement** `case GLAT_FALLING`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1154) **if_statement** `if ( m_pSkinChar->m_pVehicle )`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1155) **call_expression** `m_pSkinChar->m_pVehicle->SELECTANI( AN_VEHICLE_DOWN, AN_SUB_NONE )`
- [L1157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1157) **call_expression** `m_pSkinChar->SELECTANI ( AN_DIE, AN_SUB_NONE, EMANI_ENDFREEZE )`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1158) **call_expression** `TurnAction ( GLAT_DIE )`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1158) **call_expression** `m_pSkinChar->ISENDANIM()`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1158) **if_statement** `if ( m_pSkinChar->ISENDANIM() )`
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1159) **break_statement** `break;`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1161) **case_statement** `case GLAT_DIE`
- [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1162) **assignment_expression** `fAnimation = 0.0f`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1163) **call_expression** `m_pSkinChar->TOENDTIME()`
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1164) **break_statement** `break;`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1166) **case_statement** `case GLAT_GATHERING`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1167) **call_expression** `m_pSkinChar->SELECTANI ( AN_GATHERING, AN_SUB_NONE )`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1168) **call_expression** `TurnAction ( GLAT_IDLE )`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1168) **call_expression** `m_pSkinChar->ISENDANIM()`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1168) **if_statement** `if ( m_pSkinChar->ISENDANIM() )`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1169) **break_statement** `break;`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1174) **init_declarator** `fSkinAniElap = fElapsedTime`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1176) **switch_statement** `switch ( m_Action )`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1178) **case_statement** `case GLAT_MOVE`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1179) **assignment_expression** `fSkinAniElap *= GLCROWLOGIC::GETMOVEVELO()`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1179) **call_expression** `GLCROWLOGIC::GETMOVEVELO()`
- [L1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1180) **break_statement** `break;`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1182) **case_statement** `case GLAT_ATTACK`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1183) **case_statement** `case GLAT_SKILL`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1184) **assignment_expression** `fSkinAniElap *= GETATTVELO()`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1184) **call_expression** `GETATTVELO()`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1185) **break_statement** `break;`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1188) **call_expression** `m_pSkinChar->SetPosition ( m_vPos )`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1189) **call_expression** `m_pSkinChar->FrameMove ( fTime, fSkinAniElap )`
- [L1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1191) **return_statement** `return S_OK;`


### GLCrow::GetMoveVelo — [L1194–1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1194-L1198)

`float GLCrow::GetMoveVelo ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1196) **call_expression** `IsSTATE(EM_ACT_RUN)`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1196) **conditional_expression** `IsSTATE(EM_ACT_RUN) ? m_pCrowData->m_sAction.m_fRunVelo : m_pCrowData->m_sAction.m_fWalkVelo`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1196) **init_declarator** `fDefaultVelo = IsSTATE(EM_ACT_RUN) ? m_pCrowData->m_sAction.m_fRunVelo : m_pCrowData->m_sAction.m_fWalkVelo`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1197) **binary_expression** `fDefaultVelo * GLCROWLOGIC::GETMOVEVELO()`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1197) **call_expression** `GLCROWLOGIC::GETMOVEVELO()`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1197) **return_statement** `return fDefaultVelo * GLCROWLOGIC::GETMOVEVELO();`


### GLCrow::FrameMove — [L1200–1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1200-L1615)

`HRESULT GLCrow::FrameMove ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1203) **call_expression** `GASSERT(m_pCrowData)`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1204) **call_expression** `GASSERT(m_pLandMan)`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1208) **call_expression** `m_pLandMan->MoveCrow ( m_dwGlobID, m_vPos )`
- [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1209) **call_expression** `UpdateViewAround ()`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1212) **binary_expression** `(m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_BOSS)==NULL`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1212) **binary_expression** `m_dwPC_AMOUNT==0`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1212) **binary_expression** `m_dwPC_AMOUNT==0 && !m_pSkinChar`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1212) **binary_expression** `m_dwPC_AMOUNT==0 && !m_pSkinChar && (m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_BOSS)==NULL`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1212) **binary_expression** `m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_BOSS`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1212) **if_statement** `if ( m_dwPC_AMOUNT==0 && !m_pSkinChar && (m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_BOSS)==NULL)`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1212) **return_statement** `return S_OK;`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1212) **unary_expression** `!m_pSkinChar`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1214) **binary_expression** `m_dwAType<SCROWDATA::EMMAXATTACK`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1214) **call_expression** `GASSERT(m_dwAType<SCROWDATA::EMMAXATTACK)`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1215) **assignment_expression** `m_pAttackProp = &(m_pCrowData->m_sCrowAttack[m_dwAType])`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1217) **assignment_expression** `m_fAge += fElapsedTime`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1218) **binary_expression** `i<SCROWDATA::EMMAXATTACK`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1218) **for_statement** `for ( int i=0; i<SCROWDATA::EMMAXATTACK; ++i )`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1218) **init_declarator** `i=0`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1218) **update_expression** `++i`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1220) **binary_expression** `m_fACTIONDELAY[i] > 0.0f`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1220) **if_statement** `if ( m_fACTIONDELAY[i] > 0.0f )`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1221) **assignment_expression** `m_fACTIONDELAY[i] -= fElapsedTime`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1226) **if_statement** `if ( m_pLandMan )`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1228) **call_expression** `m_mapContinuousDamage.begin()`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1228) **for_statement** `for( CONTINUOUS_DAMAGE_DATA_MAP_ITER iterdamage = m_mapContinuousDamage.begin(); iterdamage != m_mapContinuousDamage.end(); ++iterdamage )`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1228) **init_declarator** `iterdamage = m_mapContinuousDamage.begin()`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1229) **binary_expression** `iterdamage != m_mapContinuousDamage.end()`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1229) **call_expression** `m_mapContinuousDamage.end()`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1229) **update_expression** `++iterdamage`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1231) **init_declarator** `& sContinuousDamageData = (*iterdamage).second`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1232) **assignment_expression** `sContinuousDamageData.fAge += fElapsedTime`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1234) **binary_expression** `sContinuousDamageData.fAge >= sContinuousDamageData.fInterval`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1234) **if_statement** `if ( sContinuousDamageData.fAge >= sContinuousDamageData.fInterval )`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1237) **assignment_expression** `sSKILLACTCD.sID.dwID = sContinuousDamageData.dwCrowID`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1238) **assignment_expression** `sSKILLACTCD.sID.emCrow = (EMCROW)sContinuousDamageData.wCrow`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1238) **cast_expression** `(EMCROW)sContinuousDamageData.wCrow`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1239) **assignment_expression** `sSKILLACTCD.sID.vPos = m_vPos`
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1240) **assignment_expression** `sSKILLACTCD.sID_TAR.dwID = m_dwGlobID`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1241) **assignment_expression** `sSKILLACTCD.sID_TAR.emCrow = GETCROW()`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1241) **call_expression** `GETCROW()`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1242) **assignment_expression** `sSKILLACTCD.sID_TAR.vPos = m_vPos`
- [L1244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1244) **assignment_expression** `sSKILLACTCD.fDELAY = 0.0f`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1245) **assignment_expression** `sSKILLACTCD.emAPPLY = SKILL::EMAPPLY_PHY_LONG`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1246) **assignment_expression** `sSKILLACTCD.nVAR_HP = (int)-sContinuousDamageData.fVar`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1246) **cast_expression** `(int)-sContinuousDamageData.fVar`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1246) **unary_expression** `-sContinuousDamageData.fVar`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1247) **assignment_expression** `sSKILLACTCD.dwDamageFlag = DAMAGE_TYPE_NONE`
- [L1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1249) **call_expression** `sSKILLACTCD.VALID()`
- [L1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1249) **if_statement** `if ( sSKILLACTCD.VALID() )`
- [L1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1251) **call_expression** `m_pLandMan->RegSkillAct ( sSKILLACTCD )`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1254) **assignment_expression** `sContinuousDamageData.fAge = 0.0f`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1258) **assignment_expression** `m_fContinuousDamageCheck += fElapsedTime`
- [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1259) **binary_expression** `m_fContinuousDamageCheck >= 1.0f`
- [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1259) **if_statement** `if ( m_fContinuousDamageCheck >= 1.0f )`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1261) **call_expression** `m_mapContinuousDamage.begin()`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1261) **for_statement** `for( CONTINUOUS_DAMAGE_DATA_MAP_ITER iterdamage = m_mapContinuousDamage.begin(); iterdamage != m_mapContinuousDamage.end(); ++iterdamage )`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1261) **init_declarator** `iterdamage = m_mapContinuousDamage.begin()`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1262) **binary_expression** `iterdamage != m_mapContinuousDamage.end()`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1262) **call_expression** `m_mapContinuousDamage.end()`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1262) **update_expression** `++iterdamage`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1264) **init_declarator** `sContinuousDamageData = (*iterdamage).second`
- [L1266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1266) **init_declarator** `_bFIND = FALSE`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1267) **binary_expression** `_sf<SKILLFACT_SIZE`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1267) **for_statement** `for( int _sf=0; _sf<SKILLFACT_SIZE; ++_sf )`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1267) **init_declarator** `_sf=0`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1267) **update_expression** `++_sf`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1269) **binary_expression** `m_sSKILLFACT[_sf].sNATIVEID != NATIVEID_NULL()`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1269) **call_expression** `NATIVEID_NULL()`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1269) **if_statement** `if ( m_sSKILLFACT[_sf].sNATIVEID != NATIVEID_NULL() && m_sSKILLFACT[_sf].sNATIVEID == sContinuousDamageData.sidSkill )`
- [L1269–1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1269-L1270) **binary_expression** `m_sSKILLFACT[_sf].sNATIVEID != NATIVEID_NULL() && m_sSKILLFACT[_sf].sNATIVEID == sContinuousDamageData.sidSkill`
- [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1270) **binary_expression** `m_sSKILLFACT[_sf].sNATIVEID == sContinuousDamageData.sidSkill`
- [L1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1271) **assignment_expression** `_bFIND = TRUE`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1274) **if_statement** `if ( !_bFIND )`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1274) **unary_expression** `!_bFIND`
- [L1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1275) **call_expression** `CONTINUOUSDAMAGE_DELETE( sContinuousDamageData.sidSkill )`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1278) **assignment_expression** `m_fContinuousDamageCheck = 0.0f`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1283) **binary_expression** `m_bBlockBackDamage && RANPARAM::bFeatureBlockDamageBack`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1283) **if_statement** `if ( m_bBlockBackDamage && RANPARAM::bFeatureBlockDamageBack )`
- [L1285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1285) **assignment_expression** `m_fBlockBackDamageTime += fElapsedTime`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1286) **binary_expression** `m_fBlockBackDamageTime >= RANPARAM::fFeatureBlockDamageBackTimer`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1286) **if_statement** `if ( m_fBlockBackDamageTime >= RANPARAM::fFeatureBlockDamageBackTimer )`
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1288) **assignment_expression** `m_bBlockBackDamage = false`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1289) **assignment_expression** `m_fBlockBackDamageTime = 0.0f`
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1295) **assignment_expression** `m_vMax = m_vPos + m_vMaxOrg`
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1295) **binary_expression** `m_vPos + m_vMaxOrg`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1296) **assignment_expression** `m_vMin = m_vPos + m_vMinOrg`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1296) **binary_expression** `m_vPos + m_vMinOrg`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1301) **init_declarator** `bVALID_TAR(true)`
- [L1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1303) **call_expression** `GLGaeaServer::GetInstance()`
- [L1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1303) **call_expression** `GLGaeaServer::GetInstance().ValidCheckTarget(m_pLandMan,m_TargetID)`
- [L1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1303) **init_declarator** `bCHECK_TAR = GLGaeaServer::GetInstance().ValidCheckTarget(m_pLandMan,m_TargetID)`
- [L1304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1304) **assignment_expression** `bCHECK_TAR = false`
- [L1304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1304) **if_statement** `if ( !bCHECK_TAR )`
- [L1304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1304) **unary_expression** `!bCHECK_TAR`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1306) **binary_expression** `bCHECK_TAR && m_TargetID.emCrow==CROW_PC`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1306) **binary_expression** `m_TargetID.emCrow==CROW_PC`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1306) **if_statement** `if ( bCHECK_TAR && m_TargetID.emCrow==CROW_PC )`
- [L1308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1308) **call_expression** `GLGaeaServer::GetInstance()`
- [L1308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1308) **call_expression** `GLGaeaServer::GetInstance().GetChar ( m_TargetID.dwID )`
- [L1308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1308) **init_declarator** `pCHAR = GLGaeaServer::GetInstance().GetChar ( m_TargetID.dwID )`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1309) **if_statement** `if ( pCHAR )`
- [L1312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1312) **assignment_expression** `bVALID_TAR = false`
- [L1312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1312) **call_expression** `pCHAR->GETCONFTING()`
- [L1312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1312) **call_expression** `pCHAR->GETCONFTING()->IsCONFRONTING()`
- [L1312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1312) **if_statement** `if ( pCHAR->GETCONFTING()->IsCONFRONTING() )`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1315) **assignment_expression** `bVALID_TAR = false`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1315) **call_expression** `pCHAR->IsVisibleDetect(m_bRECVISIBLE)`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1315) **if_statement** `if ( !pCHAR->IsVisibleDetect(m_bRECVISIBLE) )`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1315) **unary_expression** `!pCHAR->IsVisibleDetect(m_bRECVISIBLE)`
- [L1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1318) **assignment_expression** `bVALID_TAR = false`
- [L1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1318) **call_expression** `pCHAR->IsSafeZone()`
- [L1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1318) **if_statement** `if ( pCHAR->IsSafeZone() )`
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1321) **call_expression** `m_pLandMan->GetLevelEtcFunc()`
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1321) **init_declarator** `*pLevelEtcFunc = m_pLandMan->GetLevelEtcFunc()`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1322) **binary_expression** `pLevelEtcFunc && pLevelEtcFunc->m_bUseFunction[EMETCFUNC_MOBCHASE]`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1322) **if_statement** `if( !(pLevelEtcFunc && pLevelEtcFunc->m_bUseFunction[EMETCFUNC_MOBCHASE]) )`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1322) **unary_expression** `!(pLevelEtcFunc && pLevelEtcFunc->m_bUseFunction[EMETCFUNC_MOBCHASE])`
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1327) **binary_expression** `bVALID_TAR && m_pCrowData->m_sAction.m_bRun`
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1327) **if_statement** `if ( bVALID_TAR && m_pCrowData->m_sAction.m_bRun )`
- [L1330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1330) **call_expression** `pCHAR->GetARoundSlot()`
- [L1330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1330) **call_expression** `pCHAR->GetARoundSlot().GetAmount()`
- [L1330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1330) **init_declarator** `dwAmount = pCHAR->GetARoundSlot().GetAmount()`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1332) **binary_expression** `dwAmount > GLCONST_CHAR::wMAXMOB_TRACKING`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1332) **if_statement** `if ( dwAmount > GLCONST_CHAR::wMAXMOB_TRACKING )`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1335) **binary_expression** `m_vPos - m_vOrgTarPos`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1335) **init_declarator** `vDist = m_vPos - m_vOrgTarPos`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1336) **call_expression** `D3DXVec3Length(&vDist)`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1336) **init_declarator** `fDist = D3DXVec3Length(&vDist)`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1339) **binary_expression** `fDist > GLCONST_CHAR::fMOB_TRACING`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1339) **if_statement** `if ( fDist > GLCONST_CHAR::fMOB_TRACING )`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1341) **assignment_expression** `bVALID_TAR = false`
- [L1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1344) **if_statement** `if ( m_pCrowData->m_sAction.m_bRun )`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1347) **call_expression** `ToRun()`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1351) **call_expression** `MoveTo ( m_vGenPos )`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1359) **binary_expression** `bCHECK_TAR && m_TargetID.emCrow==CROW_SUMMON`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1359) **binary_expression** `m_TargetID.emCrow==CROW_SUMMON`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1359) **if_statement** `if ( bCHECK_TAR && m_TargetID.emCrow==CROW_SUMMON )`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1361) **call_expression** `GLGaeaServer::GetInstance()`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1361) **call_expression** `GLGaeaServer::GetInstance().GetSummon( m_TargetID.dwID )`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1361) **init_declarator** `pSummon = GLGaeaServer::GetInstance().GetSummon( m_TargetID.dwID )`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1362) **call_expression** `GLGaeaServer::GetInstance()`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1362) **call_expression** `GLGaeaServer::GetInstance().GetChar ( pSummon->m_dwOwner )`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1362) **init_declarator** `pCHAR = GLGaeaServer::GetInstance().GetChar ( pSummon->m_dwOwner )`
- [L1363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1363) **if_statement** `if ( pCHAR )`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1366) **assignment_expression** `bVALID_TAR = false`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1366) **call_expression** `pCHAR->GETCONFTING()`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1366) **call_expression** `pCHAR->GETCONFTING()->IsCONFRONTING()`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1366) **if_statement** `if ( pCHAR->GETCONFTING()->IsCONFRONTING() )`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1369) **assignment_expression** `bVALID_TAR = false`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1369) **call_expression** `pCHAR->IsVisibleDetect(m_bRECVISIBLE)`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1369) **if_statement** `if ( !pCHAR->IsVisibleDetect(m_bRECVISIBLE) )`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1369) **unary_expression** `!pCHAR->IsVisibleDetect(m_bRECVISIBLE)`
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1372) **call_expression** `m_pLandMan->GetLevelEtcFunc()`
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1372) **init_declarator** `*pLevelEtcFunc = m_pLandMan->GetLevelEtcFunc()`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1373) **binary_expression** `pLevelEtcFunc && pLevelEtcFunc->m_bUseFunction[EMETCFUNC_MOBCHASE]`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1373) **if_statement** `if( !(pLevelEtcFunc && pLevelEtcFunc->m_bUseFunction[EMETCFUNC_MOBCHASE]) )`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1373) **unary_expression** `!(pLevelEtcFunc && pLevelEtcFunc->m_bUseFunction[EMETCFUNC_MOBCHASE])`
- [L1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1378) **binary_expression** `bVALID_TAR && m_pCrowData->m_sAction.m_bRun`
- [L1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1378) **if_statement** `if ( bVALID_TAR && m_pCrowData->m_sAction.m_bRun )`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1381) **call_expression** `pSummon->GetARoundSlot()`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1381) **call_expression** `pSummon->GetARoundSlot().GetAmount()`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1381) **init_declarator** `dwAmount = pSummon->GetARoundSlot().GetAmount()`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1383) **binary_expression** `dwAmount > GLCONST_CHAR::wMAXMOB_TRACKING`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1383) **if_statement** `if ( dwAmount > GLCONST_CHAR::wMAXMOB_TRACKING )`
- [L1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1386) **binary_expression** `m_vPos - m_vOrgTarPos`
- [L1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1386) **init_declarator** `vDist = m_vPos - m_vOrgTarPos`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1387) **call_expression** `D3DXVec3Length(&vDist)`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1387) **init_declarator** `fDist = D3DXVec3Length(&vDist)`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1390) **binary_expression** `fDist > GLCONST_CHAR::fMOB_TRACING`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1390) **if_statement** `if ( fDist > GLCONST_CHAR::fMOB_TRACING )`
- [L1392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1392) **assignment_expression** `bVALID_TAR = false`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1395) **if_statement** `if ( m_pCrowData->m_sAction.m_bRun )`
- [L1398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1398) **call_expression** `ToRun()`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1402) **call_expression** `MoveTo ( m_vGenPos )`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1411) **binary_expression** `!bCHECK_TAR \|\| !bVALID_TAR`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1411) **if_statement** `if ( !bCHECK_TAR \|\| !bVALID_TAR )`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1411) **unary_expression** `!bCHECK_TAR`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1411) **unary_expression** `!bVALID_TAR`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1413) **assignment_expression** `m_dwAttPosSlot = GLARoundSlot::SLOT_SIZE`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1416) **call_expression** `ReSetFLAG(EMTARGET)`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1417) **assignment_expression** `m_TargetID = STARGETID(CROW_PC,GAEAID_NULL)`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1417) **call_expression** `STARGETID(CROW_PC,GAEAID_NULL)`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1420) **call_expression** `IsGroupMember()`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1420) **if_statement** `if( IsGroupMember() )`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1422) **binary_expression** `m_pLandMan->GET_GROUPTARGET( GetGroupName() ).dwID != EMTARGET_NULL`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1422) **call_expression** `GetGroupName()`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1422) **call_expression** `m_pLandMan->GET_GROUPTARGET( GetGroupName() )`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1422) **if_statement** `if( m_pLandMan->GET_GROUPTARGET( GetGroupName() ).dwID != EMTARGET_NULL )`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1424) **call_expression** `GetGroupName()`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1424) **call_expression** `NewTarget( m_pLandMan->GET_GROUPTARGET( GetGroupName() ) )`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1424) **call_expression** `m_pLandMan->GET_GROUPTARGET( GetGroupName() )`
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1431) **call_expression** `IsValidBody()`
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1431) **if_statement** `if ( IsValidBody() )`
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1433) **binary_expression** `m_dwNowHP==0`
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1433) **if_statement** `if ( m_dwNowHP==0 )`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1436) **call_expression** `GenerateReward ()`
- [L1439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1439) **call_expression** `TurnAction ( GLAT_FALLING )`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1444) **binary_expression** `!IsACTION(GLAT_SHOCK) && !IsACTION(GLAT_PUSHPULL)`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1444) **binary_expression** `!IsACTION(GLAT_SHOCK) && !IsACTION(GLAT_PUSHPULL) && !IsACTION(GLAT_SKILLMOVE)`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1444) **binary_expression** `!IsACTION(GLAT_SHOCK) && !IsACTION(GLAT_PUSHPULL) && !IsACTION(GLAT_SKILLMOVE) && !IsACTION(GLAT_SKILLDASH)`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1444) **call_expression** `IsACTION(GLAT_PUSHPULL)`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1444) **call_expression** `IsACTION(GLAT_SHOCK)`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1444) **call_expression** `IsACTION(GLAT_SKILLDASH)`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1444) **call_expression** `IsACTION(GLAT_SKILLMOVE)`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1444) **if_statement** `if ( !IsACTION(GLAT_SHOCK) && !IsACTION(GLAT_PUSHPULL) && !IsACTION(GLAT_SKILLMOVE) && !IsACTION(GLAT_SKILLDASH) )`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1444) **unary_expression** `!IsACTION(GLAT_PUSHPULL)`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1444) **unary_expression** `!IsACTION(GLAT_SHOCK)`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1444) **unary_expression** `!IsACTION(GLAT_SKILLDASH)`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1444) **unary_expression** `!IsACTION(GLAT_SKILLMOVE)`
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1446) **binary_expression** `!IsFLAG(EMTARGET) && IsACTION(GLAT_ATTACK)`
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1446) **call_expression** `IsACTION(GLAT_ATTACK)`
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1446) **call_expression** `IsFLAG(EMTARGET)`
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1446) **if_statement** `if ( !IsFLAG(EMTARGET) && IsACTION(GLAT_ATTACK) )`
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1446) **unary_expression** `!IsFLAG(EMTARGET)`
- [L1449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1449) **call_expression** `TurnAction ( GLAT_IDLE, false )`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1453) **call_expression** `GLCROWLOGIC::UPDATE_DATA ( fTime, fElapsedTime )`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1455) **if_statement** `if ( !m_bSTATE_STUN )`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1455) **unary_expression** `!m_bSTATE_STUN`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1458) **call_expression** `RunSchedule ( fTime, fElapsedTime)`
- [L1465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1465) **switch_statement** `switch ( m_Action )`
- [L1467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1467) **case_statement** `case GLAT_IDLE`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1468) **assignment_expression** `m_fIdleTime += fElapsedTime`
- [L1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1469) **break_statement** `break;`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1471) **case_statement** `case GLAT_TALK`
- [L1472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1472) **break_statement** `break;`
- [L1474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1474) **case_statement** `case GLAT_MOVE`
- [L1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1478) **call_expression** `GetMoveVelo()`
- [L1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1478) **call_expression** `m_actorMove.SetMaxSpeed ( GetMoveVelo() )`
- [L1479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1479) **assignment_expression** `hr = m_actorMove.Update ( fElapsedTime )`
- [L1479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1479) **call_expression** `m_actorMove.Update ( fElapsedTime )`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1480) **call_expression** `FAILED(hr)`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1480) **if_statement** `if ( FAILED(hr) )`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1480) **return_statement** `return E_FAIL;`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1482) **call_expression** `m_actorMove.PathIsActive()`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1482) **if_statement** `if ( !m_actorMove.PathIsActive() )`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1482) **unary_expression** `!m_actorMove.PathIsActive()`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1484) **call_expression** `m_actorMove.Stop ()`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1485) **call_expression** `TurnAction ( GLAT_IDLE, false )`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1490) **assignment_expression** `m_vPos = m_actorMove.Position()`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1490) **call_expression** `m_actorMove.Position()`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1494) **call_expression** `m_actorMove.NextPosition()`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1494) **init_declarator** `vMovement = m_actorMove.NextPosition()`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1495) **binary_expression** `vMovement.x != FLT_MAX`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1495) **binary_expression** `vMovement.x != FLT_MAX && vMovement.y != FLT_MAX`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1495) **binary_expression** `vMovement.x != FLT_MAX && vMovement.y != FLT_MAX && vMovement.z != FLT_MAX`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1495) **binary_expression** `vMovement.y != FLT_MAX`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1495) **binary_expression** `vMovement.z != FLT_MAX`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1495) **if_statement** `if ( vMovement.x != FLT_MAX && vMovement.y != FLT_MAX && vMovement.z != FLT_MAX )`
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1497) **binary_expression** `vMovement - m_vPos`
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1497) **init_declarator** `vDirection = vMovement - m_vPos`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1498) **call_expression** `DxIsMinVector(vDirection,0.2f)`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1498) **if_statement** `if ( !DxIsMinVector(vDirection,0.2f) )`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1498) **unary_expression** `!DxIsMinVector(vDirection,0.2f)`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1500) **call_expression** `D3DXVec3Normalize ( &vDirection, &vDirection )`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1501) **assignment_expression** `m_vDir = vDirection`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1505) **break_statement** `break;`
- [L1507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1507) **case_statement** `case GLAT_ATTACK`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1509) **call_expression** `AttackProcess ( fElapsedTime )`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1509) **if_statement** `if ( !AttackProcess ( fElapsedTime ) )`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1509) **unary_expression** `!AttackProcess ( fElapsedTime )`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1511) **call_expression** `TurnAction ( GLAT_IDLE, false )`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1516) **call_expression** `GLGaeaServer::GetInstance()`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1516) **call_expression** `GLGaeaServer::GetInstance().GetTarget ( m_pLandMan, m_TargetID )`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1516) **init_declarator** `* pACTOR = GLGaeaServer::GetInstance().GetTarget ( m_pLandMan, m_TargetID )`
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1517) **if_statement** `if ( pACTOR )`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1519) **binary_expression** `pACTOR->GetPosition() - m_vPos`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1519) **call_expression** `pACTOR->GetPosition()`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1519) **init_declarator** `vDirection = pACTOR->GetPosition() - m_vPos`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1520) **call_expression** `D3DXVec3Normalize ( &vDirection, &vDirection )`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1521) **assignment_expression** `m_vDir = vDirection`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1524) **break_statement** `break;`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1526) **case_statement** `case GLAT_SKILL`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1528) **call_expression** `SkillProcess ( fElapsedTime )`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1528) **if_statement** `if ( !SkillProcess ( fElapsedTime ) )`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1528) **unary_expression** `!SkillProcess ( fElapsedTime )`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1530) **call_expression** `TurnAction ( GLAT_IDLE, false )`
- [L1533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1533) **break_statement** `break;`
- [L1535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1535) **case_statement** `case GLAT_SHOCK`
- [L1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1536) **call_expression** `ShockProcess ( fElapsedTime )`
- [L1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1536) **call_expression** `TurnAction ( GLAT_IDLE, false )`
- [L1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1536) **if_statement** `if ( !ShockProcess ( fElapsedTime ) )`
- [L1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1536) **unary_expression** `!ShockProcess ( fElapsedTime )`
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1537) **break_statement** `break;`
- [L1539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1539) **case_statement** `case GLAT_FALLING`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1541) **assignment_expression** `m_fIdleTime += fElapsedTime`
- [L1543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1543) **if_statement** `if( m_pCrowData->m_sAction.m_bMobLink )`
- [L1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1545) **binary_expression** `m_fIdleTime > m_pCrowData->m_sAction.m_fMobLinkDelay`
- [L1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1545) **if_statement** `if ( m_fIdleTime > m_pCrowData->m_sAction.m_fMobLinkDelay )`
- [L1547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1547) **call_expression** `TurnAction ( GLAT_DIE )`
- [L1548–1553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1548-L1553) **call_expression** `m_pLandMan->DropCrow( m_pMobSchedule, m_pCrowData->m_sAction.m_sMobLinkID, m_vPos.x, m_vPos.z, m_pCrowData->m_sAction.m_fMobLinkScale )`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1559) **binary_expression** `m_fIdleTime > 4.0f`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1559) **if_statement** `if ( m_fIdleTime > 4.0f )`
- [L1561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1561) **call_expression** `TurnAction ( GLAT_DIE )`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1565) **break_statement** `break;`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1567) **case_statement** `case GLAT_PUSHPULL`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1568) **case_statement** `case GLAT_SKILLMOVE`
- [L1569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1569) **case_statement** `case GLAT_SKILLDASH`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1572) **call_expression** `m_actorMove.Update ( fElapsedTime )`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1573) **call_expression** `m_actorMove.PathIsActive()`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1573) **if_statement** `if ( !m_actorMove.PathIsActive() )`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1573) **unary_expression** `!m_actorMove.PathIsActive()`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1575) **call_expression** `m_actorMove.Stop ()`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1576) **call_expression** `TurnAction ( GLAT_IDLE, false )`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1581) **assignment_expression** `m_vPos = m_actorMove.Position()`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1581) **call_expression** `m_actorMove.Position()`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1583) **break_statement** `break;`
- [L1585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1585) **case_statement** `case GLAT_DIE`
- [L1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1588) **break_statement** `break;`
- [L1589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1589) **case_statement** `case GLAT_GATHERING`
- [L1590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1590) **break_statement** `break;`
- [L1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1595) **assignment_expression** `m_vPos = m_actorMove.Position()`
- [L1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1595) **call_expression** `m_actorMove.Position()`
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1599) **if_statement** `if ( !m_pd3dDevice )`
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1599) **return_statement** `return S_OK;`
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1599) **unary_expression** `!m_pd3dDevice`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1603) **call_expression** `UpateAnimation( fTime, fElapsedTime )`
- [L1608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1608) **call_expression** `D3DXMatrixTranslation ( &matTrans, m_vPos.x, m_vPos.y, m_vPos.z )`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1609) **call_expression** `DXGetThetaYFromDirection ( m_vDir, vDIRORIG )`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1609) **init_declarator** `fThetaY = DXGetThetaYFromDirection ( m_vDir, vDIRORIG )`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1610) **call_expression** `D3DXMatrixRotationY ( &matYRot, fThetaY )`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1612) **assignment_expression** `m_matTrans = matYRot * matTrans`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1612) **binary_expression** `matYRot * matTrans`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1614) **return_statement** `return S_OK;`


### GLCrow::Render — [L1617–1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1617-L1634)

`HRESULT GLCrow::Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv, BOOL bRendAABB )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1621) **call_expression** `COLLISION::IsCollisionVolume ( cv, m_vMax, m_vMin )`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1621) **if_statement** `if ( !COLLISION::IsCollisionVolume ( cv, m_vMax, m_vMin ) )`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1621) **return_statement** `return S_OK;`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1621) **unary_expression** `!COLLISION::IsCollisionVolume ( cv, m_vMax, m_vMin )`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1622) **call_expression** `EDITMESHS::RENDERAABB ( pd3dDevice, m_vMax, m_vMin )`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1622) **if_statement** `if ( bRendAABB )`
- [L1625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1625) **if_statement** `if ( m_pSkinChar->m_pVehicle )`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1626) **assignment_expression** `hr = m_pSkinChar->RenderVehicle( pd3dDevice, m_matTrans )`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1626) **call_expression** `m_pSkinChar->RenderVehicle( pd3dDevice, m_matTrans )`
- [L1628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1628) **assignment_expression** `hr = m_pSkinChar->Render ( pd3dDevice, m_matTrans )`
- [L1628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1628) **call_expression** `m_pSkinChar->Render ( pd3dDevice, m_matTrans )`
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1631) **call_expression** `FAILED(hr)`
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1631) **if_statement** `if ( FAILED(hr) )`
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1631) **return_statement** `return hr;`
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1633) **return_statement** `return S_OK;`


### GLCrow::ReceivePushPull — [L1638–1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1638-L1711)

`void GLCrow::ReceivePushPull ( const D3DXVECTOR3 &vMovePos, float fSpeed, bool bSkillMove, bool bReverseDir, bool bSkillDash, WORD wActionAnim )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1640) **call_expression** `IsValidBody ()`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1640) **if_statement** `if ( !IsValidBody () )`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1640) **return_statement** `return;`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1640) **unary_expression** `!IsValidBody ()`
- [L1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1641) **call_expression** `m_pCrowData->IsIgnoreShock()`
- [L1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1641) **if_statement** `if ( m_pCrowData->IsIgnoreShock())`
- [L1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1641) **return_statement** `return;`
- [L1645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1645) **binary_expression** `m_pCrowData && m_pCrowData->IsPosHold()`
- [L1645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1645) **call_expression** `m_pCrowData->IsPosHold()`
- [L1645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1645) **if_statement** `if ( m_pCrowData && m_pCrowData->IsPosHold() )`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1646) **return_statement** `return;`
- [L1650–1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1650-L1654) **call_expression** `m_actorMove.GotoLocation ( D3DXVECTOR3(vMovePos.x,vMovePos.y+5,vMovePos.z), D3DXVECTOR3(vMovePos.x,vMovePos.y-5,vMovePos.z) )`
- [L1650–1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1650-L1654) **init_declarator** `bSucceed = m_actorMove.GotoLocation ( D3DXVECTOR3(vMovePos.x,vMovePos.y+5,vMovePos.z), D3DXVECTOR3(vMovePos.x,vMovePos.y-5,vMovePos.z) )`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1652) **binary_expression** `vMovePos.y+5`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1652) **call_expression** `D3DXVECTOR3(vMovePos.x,vMovePos.y+5,vMovePos.z)`
- [L1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1653) **binary_expression** `vMovePos.y-5`
- [L1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1653) **call_expression** `D3DXVECTOR3(vMovePos.x,vMovePos.y-5,vMovePos.z)`
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1656) **if_statement** `if ( bSucceed )`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1660) **assignment_expression** `m_TargetID.vPos = vMovePos`
- [L1662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1662) **if_statement** `if ( bSkillDash )`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1665) **call_expression** `TurnAction( GLAT_SKILLDASH )`
- [L1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1667) **if_statement** `if ( bSkillMove )`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1670) **call_expression** `TurnAction ( GLAT_SKILLMOVE )`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1672) **call_expression** `TurnAction ( GLAT_PUSHPULL )`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1676) **binary_expression** `bSkillMove && vMovePos.x != FLT_MAX`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1676) **binary_expression** `bSkillMove && vMovePos.x != FLT_MAX && vMovePos.y != FLT_MAX`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1676) **binary_expression** `bSkillMove && vMovePos.x != FLT_MAX && vMovePos.y != FLT_MAX && vMovePos.z != FLT_MAX`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1676) **binary_expression** `vMovePos.x != FLT_MAX`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1676) **binary_expression** `vMovePos.y != FLT_MAX`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1676) **binary_expression** `vMovePos.z != FLT_MAX`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1676) **if_statement** `if ( bSkillMove && vMovePos.x != FLT_MAX && vMovePos.y != FLT_MAX && vMovePos.z != FLT_MAX )`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1678) **binary_expression** `m_vPos - vMovePos`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1678) **init_declarator** `vNewDirection = m_vPos - vMovePos`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1679) **assignment_expression** `vNewDirection = vMovePos - m_vPos`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1679) **binary_expression** `vMovePos - m_vPos`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1679) **if_statement** `if ( bReverseDir )`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1680) **call_expression** `DxIsMinVector(vNewDirection,0.2f)`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1680) **if_statement** `if ( !DxIsMinVector(vNewDirection,0.2f) )`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1680) **unary_expression** `!DxIsMinVector(vNewDirection,0.2f)`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1682) **call_expression** `D3DXVec3Normalize ( &vNewDirection, &vNewDirection )`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1683) **assignment_expression** `m_vDir = vNewDirection`
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1689) **call_expression** `m_actorMove.SetMaxSpeed ( fSpeed )`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1694) **assignment_expression** `NetMsgBRD.emCrow = GETCROW()`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1694) **call_expression** `GETCROW()`
- [L1695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1695) **assignment_expression** `NetMsgBRD.dwID = m_dwGlobID`
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1696) **assignment_expression** `NetMsgBRD.vMovePos = vMovePos`
- [L1699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1699) **assignment_expression** `NetMsgBRD.fSpeed = fSpeed`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1700) **assignment_expression** `NetMsgBRD.bSkillMove = bSkillMove`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1701) **assignment_expression** `NetMsgBRD.bReverseDir = bReverseDir`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1704) **assignment_expression** `NetMsgBRD.bSkillDash = bSkillDash`
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1705) **assignment_expression** `NetMsgBRD.wActionAnim = wActionAnim`
- [L1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1709) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgBRD )`
- [L1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1709) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBRD`


### GLCrow::ReceiveDamage — [L1714–1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1714-L1830)

`DWORD GLCrow::ReceiveDamage ( const EMCROW emACrow, const DWORD dwAID, const DWORD dwDamage, const BOOL bShock )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1717) **binary_expression** `m_dwNowHP > 0`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1717) **if_statement** `if ( m_dwNowHP > 0 )`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1720) **call_expression** `GLCROWLOGIC::RECEIVE_DAMAGE ( (WORD)dwDamage )`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1720) **cast_expression** `(WORD)dwDamage`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1720) **init_declarator** `dwDxHp = GLCROWLOGIC::RECEIVE_DAMAGE ( (WORD)dwDamage )`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1723) **binary_expression** `emACrow == CROW_PC`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1723) **if_statement** `if ( emACrow == CROW_PC )`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1725) **call_expression** `GLGaeaServer::GetInstance()`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1725) **call_expression** `GLGaeaServer::GetInstance().GetChar ( dwAID )`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1725) **init_declarator** `pChar = GLGaeaServer::GetInstance().GetChar ( dwAID )`
- [L1726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1726) **call_expression** `AddDamageLog ( m_cDamageLog, dwAID, pChar->GetUserID(), dwDxHp )`
- [L1726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1726) **call_expression** `pChar->GetUserID()`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1727) **call_expression** `AddDamageLogParty ( m_cDamageLogParty, pChar->m_dwPartyID, dwDxHp )`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1731) **binary_expression** `emACrow == CROW_SUMMON`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1731) **if_statement** `if ( emACrow == CROW_SUMMON )`
- [L1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1733) **call_expression** `GLGaeaServer::GetInstance()`
- [L1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1733) **call_expression** `GLGaeaServer::GetInstance().GetSummon ( dwAID )`
- [L1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1733) **init_declarator** `pSummon = GLGaeaServer::GetInstance().GetSummon ( dwAID )`
- [L1734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1734) **if_statement** `if( pSummon )`
- [L1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1736) **call_expression** `AddDamageLog ( m_cSummonDamageLog, dwAID, pSummon->GetCtrlID(), dwDxHp )`
- [L1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1736) **call_expression** `pSummon->GetCtrlID()`
- [L1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1737) **call_expression** `AddDamageLogParty ( m_cDamageLogParty, pSummon->m_pOwner->m_dwPartyID, dwDxHp )`
- [L1742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1742) **call_expression** `m_pCrowData->IsIgnoreShock()`
- [L1742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1742) **if_statement** `if( !m_pCrowData->IsIgnoreShock() )`
- [L1742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1742) **unary_expression** `!m_pCrowData->IsIgnoreShock()`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1744) **if_statement** `if ( bShock )`
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1746) **call_expression** `TurnAction ( GLAT_SHOCK )`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1750) **assignment_expression** `m_sAssault.emCrow = emACrow`
- [L1751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1751) **assignment_expression** `m_sAssault.dwID = dwAID`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1754) **binary_expression** `emACrow == CROW_PC`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1754) **binary_expression** `emACrow == CROW_PC && m_pCrowData`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1754) **binary_expression** `emACrow == CROW_PC && m_pCrowData && m_pCrowData->m_emNPCType == EMNPC_TYPE_EVENT_TOWER`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1754) **binary_expression** `m_pCrowData->m_emNPCType == EMNPC_TYPE_EVENT_TOWER`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1754) **if_statement** `if ( emACrow == CROW_PC && m_pCrowData && m_pCrowData->m_emNPCType == EMNPC_TYPE_EVENT_TOWER )`
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1756) **call_expression** `GLGaeaServer::GetInstance()`
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1756) **call_expression** `GLGaeaServer::GetInstance().GetChar ( dwAID )`
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1756) **init_declarator** `_pchar = GLGaeaServer::GetInstance().GetChar ( dwAID )`
- [L1758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1758) **binary_expression** `_pchar && _pchar->m_wSchool != m_wTyrannyOwner`
- [L1758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1758) **binary_expression** `_pchar->m_wSchool != m_wTyrannyOwner`
- [L1758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1758) **if_statement** `if ( _pchar && _pchar->m_wSchool != m_wTyrannyOwner )`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1760) **assignment_expression** `m_dwTyrannyDamage[_pchar->m_wSchool] += dwDxHp`
- [L1761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1761) **call_expression** `TyrannyDamageCheck()`
- [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1763) **binary_expression** `m_pLandMan && m_pLandMan->m_bPVPTyrannyMap`
- [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1763) **if_statement** `if ( m_pLandMan && m_pLandMan->m_bPVPTyrannyMap )`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1764) **call_expression** `GLPVPTyrannyField::GetInstance()`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1764) **call_expression** `GLPVPTyrannyField::GetInstance().ScoreDamage( _pchar->m_dwCharID, dwDxHp )`
- [L1770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1770) **binary_expression** `emACrow == CROW_SUMMON`
- [L1770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1770) **binary_expression** `emACrow == CROW_SUMMON && m_pCrowData`
- [L1770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1770) **binary_expression** `emACrow == CROW_SUMMON && m_pCrowData && m_pCrowData->m_emNPCType == EMNPC_TYPE_EVENT_TOWER`
- [L1770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1770) **binary_expression** `m_pCrowData->m_emNPCType == EMNPC_TYPE_EVENT_TOWER`
- [L1770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1770) **if_statement** `if ( emACrow == CROW_SUMMON && m_pCrowData && m_pCrowData->m_emNPCType == EMNPC_TYPE_EVENT_TOWER )`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1772) **call_expression** `GLGaeaServer::GetInstance()`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1772) **call_expression** `GLGaeaServer::GetInstance().GetSummon( dwAID )`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1772) **init_declarator** `psummon_field = GLGaeaServer::GetInstance().GetSummon( dwAID )`
- [L1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1773) **binary_expression** `psummon_field && psummon_field->m_pOwner`
- [L1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1773) **if_statement** `if ( psummon_field && psummon_field->m_pOwner )`
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1775) **binary_expression** `psummon_field->m_pOwner && psummon_field->m_pOwner->m_wSchool != m_wTyrannyOwner`
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1775) **binary_expression** `psummon_field->m_pOwner->m_wSchool != m_wTyrannyOwner`
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1775) **if_statement** `if ( psummon_field->m_pOwner && psummon_field->m_pOwner->m_wSchool != m_wTyrannyOwner )`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1777) **assignment_expression** `m_dwTyrannyDamage[psummon_field->m_pOwner->m_wSchool] += dwDxHp`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1778) **call_expression** `TyrannyDamageCheck()`
- [L1780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1780) **binary_expression** `m_pLandMan && m_pLandMan->m_bPVPTyrannyMap`
- [L1780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1780) **if_statement** `if ( m_pLandMan && m_pLandMan->m_bPVPTyrannyMap )`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1781) **call_expression** `GLPVPTyrannyField::GetInstance()`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1781) **call_expression** `GLPVPTyrannyField::GetInstance().ScoreDamage( psummon_field->m_pOwner->m_dwCharID, dwDxHp )`
- [L1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1791) **init_declarator** `hrESCAPE = S_OK`
- [L1792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1792) **call_expression** `GetActPattern()`
- [L1792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1792) **init_declarator** `emCROWACT = GetActPattern()`
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1794) **binary_expression** `EMCROWACT_UP_ESCAPE == emCROWACT`
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1794) **if_statement** `if ( EMCROWACT_UP_ESCAPE == emCROWACT )`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1795) **assignment_expression** `hrESCAPE = ESCAPE ( STARGETID(emACrow,dwAID), dwDamage )`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1795) **call_expression** `ESCAPE ( STARGETID(emACrow,dwAID), dwDamage )`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1795) **call_expression** `STARGETID(emACrow,dwAID)`
- [L1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1797) **binary_expression** `EMCROWACT_UP_ESCAPE != emCROWACT`
- [L1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1797) **binary_expression** `EMCROWACT_UP_ESCAPE != emCROWACT \|\| hrESCAPE!=S_OK`
- [L1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1797) **binary_expression** `hrESCAPE!=S_OK`
- [L1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1797) **if_statement** `if ( EMCROWACT_UP_ESCAPE != emCROWACT \|\| hrESCAPE!=S_OK )`
- [L1799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1799) **init_declarator** `bChangeTar = FALSE`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1800) **assignment_expression** `bChangeTar = TRUE`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1800) **call_expression** `IsFLAG(EMTARGET)`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1800) **if_statement** `if ( !IsFLAG(EMTARGET) )`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1800) **unary_expression** `!IsFLAG(EMTARGET)`
- [L1801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1801) **assignment_expression** `bChangeTar = TRUE`
- [L1801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1801) **binary_expression** `m_pCrowData->IsTarShort() && (!IsFLAG(EMATTACKABLE))`
- [L1801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1801) **call_expression** `IsFLAG(EMATTACKABLE)`
- [L1801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1801) **call_expression** `m_pCrowData->IsTarShort()`
- [L1801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1801) **if_statement** `if ( m_pCrowData->IsTarShort() && (!IsFLAG(EMATTACKABLE)) )`
- [L1801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1801) **unary_expression** `!IsFLAG(EMATTACKABLE)`
- [L1803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1803) **binary_expression** `bChangeTar \|\| CheckGroupAttack()`
- [L1803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1803) **call_expression** `CheckGroupAttack()`
- [L1803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1803) **if_statement** `if ( bChangeTar \|\| CheckGroupAttack() )`
- [L1805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1805) **binary_expression** `emACrow==CROW_PC`
- [L1805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1805) **if_statement** `if ( emACrow==CROW_PC )`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1807) **call_expression** `GLGaeaServer::GetInstance()`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1807) **call_expression** `GLGaeaServer::GetInstance().GetChar(dwAID)`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1807) **init_declarator** `pTarget = GLGaeaServer::GetInstance().GetChar(dwAID)`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1808) **if_statement** `if ( pTarget )`
- [L1810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1810) **call_expression** `pTarget->GetCtrlID()`
- [L1810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1810) **call_expression** `pTarget->GetPosition()`
- [L1810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1810) **init_declarator** `sTARID(CROW_PC,pTarget->GetCtrlID(),pTarget->GetPosition())`
- [L1811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1811) **call_expression** `NewTarget ( sTARID, TRUE )`
- [L1816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1816) **binary_expression** `emACrow==CROW_SUMMON`
- [L1816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1816) **if_statement** `if ( emACrow==CROW_SUMMON )`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1818) **call_expression** `GLGaeaServer::GetInstance()`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1818) **call_expression** `GLGaeaServer::GetInstance().GetSummon(dwAID)`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1818) **init_declarator** `psummon_field = GLGaeaServer::GetInstance().GetSummon(dwAID)`
- [L1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1819) **if_statement** `if ( psummon_field )`
- [L1821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1821) **call_expression** `psummon_field->GetCtrlID()`
- [L1821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1821) **call_expression** `psummon_field->GetPosition()`
- [L1821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1821) **init_declarator** `sTARID(CROW_SUMMON,psummon_field->GetCtrlID(),psummon_field->GetPosition())`
- [L1822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1822) **call_expression** `NewTarget ( sTARID, TRUE )`
- [L1829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1829) **return_statement** `return m_dwNowHP;`


### GLCrow::TyrannyResetTower — [L1833–1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1833-L1859)

`void GLCrow::TyrannyResetTower()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1835) **if_statement** `if ( !m_pCrowData )`
- [L1835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1835) **return_statement** `return;`
- [L1835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1835) **unary_expression** `!m_pCrowData`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1836) **binary_expression** `m_pCrowData->m_emNPCType != EMNPC_TYPE_EVENT_TOWER`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1836) **if_statement** `if ( m_pCrowData->m_emNPCType != EMNPC_TYPE_EVENT_TOWER )`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1836) **return_statement** `return;`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1838) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1838) **for_statement** `for ( int i=0; i<TYRANNY_SCHOOL_SIZE; ++i )`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1838) **init_declarator** `i=0`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1838) **update_expression** `++i`
- [L1840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1840) **assignment_expression** `m_fTyrannyDamageLast[i] = 0.0f`
- [L1841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1841) **assignment_expression** `m_fTyrannyDamage[i] = 0.0f`
- [L1842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1842) **assignment_expression** `m_dwTyrannyDamage[i] = 0`
- [L1845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1845) **assignment_expression** `m_wTyrannyOwner = TYRANNY_SCHOOL_SIZE`
- [L1848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1848) **assignment_expression** `netmsgowner.dwGlobID = m_dwGlobID`
- [L1849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1849) **assignment_expression** `netmsgowner.wTyrannyOwner = m_wTyrannyOwner`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1850) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &netmsgowner )`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1850) **cast_expression** `(NET_MSG_GENERIC*) &netmsgowner`
- [L1853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1853) **assignment_expression** `netmsgdamage.dwGlobID = m_dwGlobID`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1855) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1855) **for_statement** `for ( int i=0; i<TYRANNY_SCHOOL_SIZE; ++i )`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1855) **init_declarator** `i=0`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1855) **update_expression** `++i`
- [L1856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1856) **assignment_expression** `netmsgdamage.fTyrannyDamage[i] = m_fTyrannyDamage[i]`
- [L1858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1858) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &netmsgdamage )`
- [L1858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1858) **cast_expression** `(NET_MSG_GENERIC*) &netmsgdamage`


### GLCrow::TyrannyDamageCheck — [L1862–1929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1862-L1929)

`void GLCrow::TyrannyDamageCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1864) **call_expression** `GLPVPTyrannyField::GetInstance()`
- [L1864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1864) **init_declarator** `emstate = GLPVPTyrannyField::GetInstance().m_emState`
- [L1865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1865) **binary_expression** `emstate != TYRANNY_STATE_BATTLE`
- [L1865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1865) **if_statement** `if ( emstate != TYRANNY_STATE_BATTLE )`
- [L1865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1865) **return_statement** `return;`
- [L1867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1867) **call_expression** `GLPVPTyrannyField::GetInstance()`
- [L1867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1867) **init_declarator** `dwTyrannyDamageMax = GLPVPTyrannyField::GetInstance().m_dwDamageCapture`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1869) **init_declarator** `ncapture = TYRANNY_SCHOOL_SIZE`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1870) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1870) **for_statement** `for ( int i=0; i<TYRANNY_SCHOOL_SIZE; ++i )`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1870) **init_declarator** `i=0`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1870) **update_expression** `++i`
- [L1872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1872) **binary_expression** `i != m_wTyrannyOwner`
- [L1872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1872) **binary_expression** `m_dwTyrannyDamage[i] >= dwTyrannyDamageMax`
- [L1872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1872) **binary_expression** `m_dwTyrannyDamage[i] >= dwTyrannyDamageMax && i != m_wTyrannyOwner`
- [L1872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1872) **if_statement** `if ( m_dwTyrannyDamage[i] >= dwTyrannyDamageMax && i != m_wTyrannyOwner )`
- [L1873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1873) **assignment_expression** `ncapture = i`
- [L1877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1877) **binary_expression** `ncapture != TYRANNY_SCHOOL_SIZE`
- [L1877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1877) **if_statement** `if ( ncapture != TYRANNY_SCHOOL_SIZE )`
- [L1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1879) **call_expression** `GLPVPTyrannyField::GetInstance()`
- [L1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1879) **init_declarator** `dwTyrannyDamageBase = GLPVPTyrannyField::GetInstance().m_dwDamageBase`
- [L1881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1881) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L1881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1881) **for_statement** `for ( int i=0; i<TYRANNY_SCHOOL_SIZE; ++i )`
- [L1881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1881) **init_declarator** `i=0`
- [L1881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1881) **update_expression** `++i`
- [L1883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1883) **binary_expression** `ncapture == i`
- [L1883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1883) **if_statement** `if ( ncapture == i )`
- [L1884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1884) **assignment_expression** `m_dwTyrannyDamage[i] = dwTyrannyDamageMax`
- [L1886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1886) **assignment_expression** `m_dwTyrannyDamage[i] = dwTyrannyDamageBase`
- [L1889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1889) **assignment_expression** `m_wTyrannyOwner = (WORD)ncapture`
- [L1889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1889) **cast_expression** `(WORD)ncapture`
- [L1892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1892) **assignment_expression** `netmsgowner.dwGlobID = m_dwGlobID`
- [L1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1893) **assignment_expression** `netmsgowner.wTyrannyOwner = m_wTyrannyOwner`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1894) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &netmsgowner )`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1894) **cast_expression** `(NET_MSG_GENERIC*) &netmsgowner`
- [L1896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1896) **if_statement** `if ( m_pCrowData )`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1898) **call_expression** `GLPVPTyrannyField::GetInstance()`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1898) **call_expression** `GLPVPTyrannyField::GetInstance().TowerCapture( m_pCrowData->sNativeID, (WORD)ncapture )`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1898) **cast_expression** `(WORD)ncapture`
- [L1904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1904) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L1904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1904) **for_statement** `for ( int i=0; i<TYRANNY_SCHOOL_SIZE; ++i )`
- [L1904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1904) **init_declarator** `i=0`
- [L1904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1904) **update_expression** `++i`
- [L1905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1905) **assignment_expression** `m_fTyrannyDamage[i] = float(m_dwTyrannyDamage[i]) / float(dwTyrannyDamageMax) * 100.0f`
- [L1905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1905) **binary_expression** `float(m_dwTyrannyDamage[i]) / float(dwTyrannyDamageMax)`
- [L1905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1905) **binary_expression** `float(m_dwTyrannyDamage[i]) / float(dwTyrannyDamageMax) * 100.0f`
- [L1905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1905) **call_expression** `float(dwTyrannyDamageMax)`
- [L1905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1905) **call_expression** `float(m_dwTyrannyDamage[i])`
- [L1908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1908) **init_declarator** `bupdate = false`
- [L1909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1909) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L1909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1909) **for_statement** `for ( int i=0; i<TYRANNY_SCHOOL_SIZE; ++i )`
- [L1909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1909) **init_declarator** `i=0`
- [L1909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1909) **update_expression** `++i`
- [L1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1911) **call_expression** `floor( m_fTyrannyDamage[i] )`
- [L1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1911) **cast_expression** `(float)floor( m_fTyrannyDamage[i] )`
- [L1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1911) **init_declarator** `fdamage = (float)floor( m_fTyrannyDamage[i] )`
- [L1912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1912) **binary_expression** `fdamage != m_fTyrannyDamageLast[i]`
- [L1912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1912) **if_statement** `if ( fdamage != m_fTyrannyDamageLast[i] )`
- [L1914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1914) **assignment_expression** `m_fTyrannyDamageLast[i] = fdamage`
- [L1915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1915) **assignment_expression** `bupdate = true`
- [L1919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1919) **if_statement** `if ( bupdate )`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1922) **assignment_expression** `netmsgdamage.dwGlobID = m_dwGlobID`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1924) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1924) **for_statement** `for ( int i=0; i<TYRANNY_SCHOOL_SIZE; ++i )`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1924) **init_declarator** `i=0`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1924) **update_expression** `++i`
- [L1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1925) **assignment_expression** `netmsgdamage.fTyrannyDamage[i] = m_fTyrannyDamage[i]`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1927) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &netmsgdamage )`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1927) **cast_expression** `(NET_MSG_GENERIC*) &netmsgdamage`


### GLCrow::SetBlockDamageBack — [L1932–1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1932-L1936)

`void GLCrow::SetBlockDamageBack( bool bSet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1934) **assignment_expression** `m_bBlockBackDamage = bSet`
- [L1935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1935) **assignment_expression** `m_fBlockBackDamageTime = 0.0f`


### GLCrow::CaptureTheFlagSetHide — [L1939–1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1939-L1951)

`void GLCrow::CaptureTheFlagSetHide( bool bHide )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1941) **if_statement** `if ( !m_pCrowData )`
- [L1941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1941) **return_statement** `return;`
- [L1941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1941) **unary_expression** `!m_pCrowData`
- [L1942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1942) **binary_expression** `m_pCrowData->m_emCTFType != EMNPC_CTF_FLAG_TYPE_A`
- [L1942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1942) **if_statement** `if ( m_pCrowData->m_emCTFType != EMNPC_CTF_FLAG_TYPE_A && m_pCrowData->m_emCTFType != EMNPC_CTF_FLAG_TYPE_B )`
- [L1942–1943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1942-L1943) **binary_expression** `m_pCrowData->m_emCTFType != EMNPC_CTF_FLAG_TYPE_A && m_pCrowData->m_emCTFType != EMNPC_CTF_FLAG_TYPE_B`
- [L1943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1943) **binary_expression** `m_pCrowData->m_emCTFType != EMNPC_CTF_FLAG_TYPE_B`
- [L1943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1943) **return_statement** `return;`
- [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1945) **assignment_expression** `m_bCaptureTheFlagCrowHide = bHide`
- [L1948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1948) **assignment_expression** `netmsgcrow.dwGlobID = m_dwGlobID`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1949) **assignment_expression** `netmsgcrow.bHide = m_bCaptureTheFlagCrowHide`
- [L1950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1950) **call_expression** `SendMsgViewAround ( (NET_MSG_GENERIC*) &netmsgcrow )`
- [L1950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1950) **cast_expression** `(NET_MSG_GENERIC*) &netmsgcrow`


## Call-name cross-reference candidates
- [`AddDamageLog`](../../../symbols/c5.md#sym-c5aa61e34818e7fb37bd2b7d9ab0d7025ba1773f): [L1726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1726), [L1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1736)
- [`AddDamageLogParty`](../../../symbols/68.md#sym-6896528382dce8a09293b2f7e2c52060809cb547): [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1727), [L1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1737)
- [`Assign`](../../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa): [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L997)
- [`AttackProcess`](../../../symbols/14.md#sym-146c2e71b97aea790475ed9368ee031067047a64): [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L1509)
- [`AvoidProc`](../../../symbols/d8.md#sym-d8f32cba1ba3b6276373f46e190b9cc5f578801b): [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L891), [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L915)
- [`CALCDAMAGE`](../../../symbols/61.md#sym-6178f0b5c76931f6e3aabd36c7c26f130b6b8cca): [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L888), [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L912)
- [`CHECKHIT`](../../../symbols/2a.md#sym-2a23399a87c1bc3059ec9560dc7a561b34a19c12): [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L796), [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp#L842)
