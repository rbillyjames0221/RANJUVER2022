# RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp — part 7

[Back to file index](GLGaeaServerMsg.cpp.md)

- [L5679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5679) **assignment_expression** `NetMsgAG.dwCOMMAND_CHARID = pNetMsg->dwCOMMAND_CHARID`
- [L5680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5680) **assignment_expression** `NetMsgAG.dwTO_CHARID = pNetMsg->dwTO_CHARID`
- [L5683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5683) **call_expression** `GetCharID ( pNetMsg->dwTO_CHARID )`
- [L5683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5683) **init_declarator** `pTO_CHAR = GetCharID ( pNetMsg->dwTO_CHARID )`
- [L5684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5684) **if_statement** `if ( !pTO_CHAR )`
- [L5684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5684) **unary_expression** `!pTO_CHAR`
- [L5686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5686) **assignment_expression** `NetMsgAG.emFB = EMGM_MOVE2CHAR_FB_TO_CONDITION`
- [L5687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5687) **call_expression** `SENDTOAGENT ( &NetMsgAG )`
- [L5688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5688) **return_statement** `return FALSE;`
- [L5692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5692) **binary_expression** `pTO_CHAR->m_pLandMan==NULL`
- [L5692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5692) **if_statement** `if ( pTO_CHAR->m_pLandMan==NULL )`
- [L5694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5694) **assignment_expression** `NetMsgAG.emFB = EMGM_MOVE2CHAR_FB_TO_CONDITION`
- [L5695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5695) **call_expression** `SENDTOAGENT ( &NetMsgAG )`
- [L5696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5696) **return_statement** `return FALSE;`
- [L5699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5699) **init_declarator** `bCoB(FALSE)`
- [L5700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5700) **init_declarator** `dwCoB(0)`
- [L5701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5701) **init_declarator** `vCoB(0,0,0)`
- [L5703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5703) **init_declarator** `vec2POS = pTO_CHAR->m_vPos`
- [L5705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5705) **assignment_expression** `fAngle += D3DX_PI/4.0f`
- [L5705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5705) **binary_expression** `D3DX_PI*2`
- [L5705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5705) **binary_expression** `D3DX_PI/4.0f`
- [L5705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5705) **binary_expression** `fAngle<D3DX_PI*2`
- [L5705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5705) **for_statement** `for ( float fAngle=0.0f; fAngle<D3DX_PI*2; fAngle += D3DX_PI/4.0f )`
- [L5705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5705) **init_declarator** `fAngle=0.0f`
- [L5707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5707) **init_declarator** `vecDIR(1,0,0)`
- [L5708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5708) **call_expression** `D3DXMatrixRotationY ( &matRotY, fAngle )`
- [L5710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5710) **call_expression** `D3DXVec3TransformCoord ( &vecDIR, &vecDIR, &matRotY )`
- [L5711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5711) **binary_expression** `pTO_CHAR->m_vPos + vecDIR*10.0f`
- [L5711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5711) **binary_expression** `vecDIR*10.0f`
- [L5711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5711) **init_declarator** `vPos = pTO_CHAR->m_vPos + vecDIR*10.0f`
- [L5713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5713) **call_expression** `pTO_CHAR->m_pLandMan->GetNavi()`
- [L5713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5713) **init_declarator** `* pNavi = pTO_CHAR->m_pLandMan->GetNavi()`
- [L5715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5715) **binary_expression** `vPos.y+20.0f`
- [L5715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5715) **binary_expression** `vPos.y-30.0f`
- [L5715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5715) **call_expression** `D3DXVECTOR3(vPos.x,vPos.y+20.0f,vPos.z)`
- [L5715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5715) **call_expression** `D3DXVECTOR3(vPos.x,vPos.y-30.0f,vPos.z)`
- [L5715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5715) **call_expression** `pNavi->IsCollision ( D3DXVECTOR3(vPos.x,vPos.y+20.0f,vPos.z), D3DXVECTOR3(vPos.x,vPos.y-30.0f,vPos.z), vCoB, dwCoB, bCoB )`
- [L5716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5716) **if_statement** `if ( bCoB )`
- [L5718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5718) **assignment_expression** `vec2POS = vCoB`
- [L5719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5719) **break_statement** `break;`
- [L5724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5724) **assignment_expression** `NetMsgAG.emFB = EMGM_MOVE2CHAR_FB_OK`
- [L5725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5725) **assignment_expression** `NetMsgAG.sToMapID = pTO_CHAR->m_sMapID`
- [L5726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5726) **assignment_expression** `NetMsgAG.vToPos = vec2POS`
- [L5727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5727) **call_expression** `SENDTOAGENT ( &NetMsgAG )`
- [L5729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5729) **return_statement** `return TRUE;`


### GLGaeaServer::RequestClubRank2Fld — [L5732–5803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5732-L5803)

`BOOL GLGaeaServer::RequestClubRank2Fld ( GLMSG::SNET_CLUB_RANK_2FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5734) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L5734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5734) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L5735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5735) **if_statement** `if ( !pCLUB )`
- [L5735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5735) **return_statement** `return FALSE;`
- [L5735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5735) **unary_expression** `!pCLUB`
- [L5736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5736) **binary_expression** `GLCONST_CHAR::dwMAX_CLUBRANK-1`
- [L5736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5736) **binary_expression** `pNetMsg->dwRank > (GLCONST_CHAR::dwMAX_CLUBRANK-1)`
- [L5736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5736) **if_statement** `if ( pNetMsg->dwRank > (GLCONST_CHAR::dwMAX_CLUBRANK-1) )`
- [L5736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5736) **return_statement** `return FALSE;`
- [L5738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5738) **assignment_expression** `pCLUB->m_dwRank = pNetMsg->dwRank`
- [L5741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5741) **assignment_expression** `NetMsg.dwRank = pCLUB->m_dwRank`
- [L5745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5745) **call_expression** `GetCharID ( pCLUB->m_dwMasterID )`
- [L5745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5745) **init_declarator** `pMASTER = GetCharID ( pCLUB->m_dwMasterID )`
- [L5746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5746) **if_statement** `if ( pMASTER )`
- [L5748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5748) **init_declarator** `lnPAY = GLCONST_CHAR::sCLUBRANK[NetMsg.dwRank].m_dwPay`
- [L5750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5750) **call_expression** `pMASTER->CheckMoneyUpdate( pMASTER->m_lnMoney, lnPAY, FALSE, "<string>" )`
- [L5751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5751) **assignment_expression** `pMASTER->m_bMoneyUpdate = TRUE`
- [L5753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5753) **binary_expression** `pMASTER->m_lnMoney >= lnPAY`
- [L5753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5753) **if_statement** `if ( pMASTER->m_lnMoney >= lnPAY )`
- [L5755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5755) **assignment_expression** `pMASTER->m_lnMoney -= lnPAY`
- [L5759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5759) **assignment_expression** `pMASTER->m_lnMoney = 0`
- [L5765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5765) **call_expression** `GLITEMLMT::GetInstance()`
- [L5765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5765) **call_expression** `GLITEMLMT::GetInstance().ReqMoneyExc( ID_CHAR, pMASTER->m_dwCharID, ID_CLUB, 0, -lnPAY, EMITEM_ROUTE_DELETE )`
- [L5765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5765) **unary_expression** `-lnPAY`
- [L5766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5766) **call_expression** `GLITEMLMT::GetInstance()`
- [L5766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5766) **call_expression** `GLITEMLMT::GetInstance().ReqMoneyExc( ID_CHAR, pMASTER->m_dwCharID, ID_CHAR, 0, pMASTER->m_lnMoney, EMITEM_ROUTE_CHAR )`
- [L5770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5770) **assignment_expression** `NetMsg.lnMoney = pMASTER->m_lnMoney`
- [L5771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5771) **call_expression** `GLGaeaServer::GetInstance()`
- [L5771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5771) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( pMASTER->m_dwClientID, &NetMsg )`
- [L5774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5774) **call_expression** `SENDTOCLIENT ( pMASTER->m_dwClientID, &NetMsg )`
- [L5777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5777) **call_expression** `GLITEMLMT::GetInstance()`
- [L5777–5786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5777-L5786) **call_expression** `GLITEMLMT::GetInstance().ReqAction ( pMASTER->m_dwCharID, // 당사자. EMLOGACT_CLUB_LEV_UP, // 행위. ID_CLUB, pCLUB->m_dwID, // 상대방. 0, // exp. 0, // bright. 0, // life. (int)-lnPAY // money. )`
- [L5785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5785) **cast_expression** `(int)-lnPAY`
- [L5785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5785) **unary_expression** `-lnPAY`
- [L5789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5789) **call_expression** `pCLUB->m_mapMembers.begin()`
- [L5789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5789) **init_declarator** `pos = pCLUB->m_mapMembers.begin()`
- [L5790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5790) **call_expression** `pCLUB->m_mapMembers.end()`
- [L5790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5790) **init_declarator** `end = pCLUB->m_mapMembers.end()`
- [L5791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5791) **init_declarator** `pMEMBER = NULL`
- [L5792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5792) **binary_expression** `pos!=end`
- [L5792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5792) **for_statement** `for ( ; pos!=end; ++pos )`
- [L5792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5792) **update_expression** `++pos`
- [L5794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5794) **assignment_expression** `pMEMBER = GetCharID ( (*pos).first )`
- [L5794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5794) **call_expression** `GetCharID ( (*pos).first )`
- [L5795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5795) **if_statement** `if ( pMEMBER )`
- [L5798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5798) **call_expression** `SENDTOCLIENT ( pMEMBER->m_dwClientID, &NetMsg )`
- [L5802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5802) **return_statement** `return TRUE;`


### GLGaeaServer::RequestClubInfo — [L5805–5904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5805-L5904)

`BOOL GLGaeaServer::RequestClubInfo ( GLMSG::SNET_CLUB_INFO_2FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5810) **assignment_expression** `cCLUB.m_dwID = pNetMsg->dwClubID`
- [L5811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5811) **call_expression** `StringCchCopy ( cCLUB.m_szName, CHAR_SZNAME, pNetMsg->szClubName )`
- [L5813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5813) **assignment_expression** `cCLUB.m_dwMasterID = pNetMsg->dwMasterID`
- [L5814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5814) **call_expression** `StringCchCopy ( cCLUB.m_szMasterName, CHAR_SZNAME, pNetMsg->szMasterName )`
- [L5815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5815) **assignment_expression** `cCLUB.m_dwCDCertifior = pNetMsg->dwCDCertifior`
- [L5817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5817) **assignment_expression** `cCLUB.m_dwRank = pNetMsg->dwRank`
- [L5818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5818) **assignment_expression** `cCLUB.m_dwMarkVER = pNetMsg->dwMarkVER`
- [L5820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5820) **assignment_expression** `cCLUB.m_tOrganize = pNetMsg->tOrganize`
- [L5821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5821) **assignment_expression** `cCLUB.m_tDissolution = pNetMsg->tDissolution`
- [L5823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5823) **binary_expression** `i<pNetMsg->dwMemberNum`
- [L5823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5823) **for_statement** `for ( DWORD i=0; i<pNetMsg->dwMemberNum; ++i )`
- [L5823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5823) **init_declarator** `i=0`
- [L5823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5823) **update_expression** `++i`
- [L5826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5826) **assignment_expression** `cMEMBER.dwID = pNetMsg->aMembers[i]`
- [L5827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5827) **call_expression** `StringCchCopy ( cMEMBER.m_szName, CHAR_SZNAME, pNetMsg->szMemberName[i] )`
- [L5828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5828) **call_expression** `cCLUB.m_mapMembers.insert ( std::make_pair(cMEMBER.dwID,cMEMBER) )`
- [L5828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5828) **call_expression** `std::make_pair(cMEMBER.dwID,cMEMBER)`
- [L5831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5831) **call_expression** `m_cClubMan.AddClub ( cCLUB )`
- [L5836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5836) **assignment_expression** `NetMsg2Clt.dwClubID = cCLUB.m_dwID`
- [L5837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5837) **call_expression** `StringCchCopy ( NetMsg2Clt.szClubName, CHAR_SZNAME, cCLUB.m_szName )`
- [L5839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5839) **assignment_expression** `NetMsg2Clt.dwMasterID = cCLUB.m_dwMasterID`
- [L5840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5840) **call_expression** `StringCchCopy ( NetMsg2Clt.szMasterName, CHAR_SZNAME, cCLUB.m_szMasterName )`
- [L5841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5841) **assignment_expression** `NetMsg2Clt.dwCDCertifior = cCLUB.m_dwCDCertifior`
- [L5843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5843) **assignment_expression** `NetMsg2Clt.dwMarkVER = cCLUB.m_dwMarkVER`
- [L5844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5844) **assignment_expression** `NetMsg2Clt.dwRank = cCLUB.m_dwRank`
- [L5846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5846) **assignment_expression** `NetMsg2Clt.tOrganize = cCLUB.m_tOrganize`
- [L5847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5847) **assignment_expression** `NetMsg2Clt.tDissolution = cCLUB.m_tDissolution`
- [L5850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5850) **binary_expression** `i<EMMAXCLUBMEMBER_NEW`
- [L5850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5850) **for_statement** `for ( int i=0; i<EMMAXCLUBMEMBER_NEW; ++i )`
- [L5850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5850) **init_declarator** `i=0`
- [L5850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5850) **update_expression** `++i`
- [L5852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5852) **binary_expression** `pNetMsg->aMembers[i]==0`
- [L5852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5852) **continue_statement** `continue;`
- [L5852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5852) **if_statement** `if ( pNetMsg->aMembers[i]==0 )`
- [L5853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5853) **call_expression** `NetMsgMember.ADDMEMBER ( pNetMsg->aMembers[i], NULL, pNetMsg->szMemberName[i] )`
- [L5858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5858) **assignment_expression** `NetMsgBrd.dwClubID = cCLUB.m_dwID`
- [L5859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5859) **assignment_expression** `NetMsgBrd.dwMarkVer = cCLUB.m_dwMarkVER`
- [L5863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5863) **call_expression** `GetCharID ( cCLUB.m_dwMasterID )`
- [L5863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5863) **init_declarator** `pMASTER = GetCharID ( cCLUB.m_dwMasterID )`
- [L5864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5864) **if_statement** `if ( pMASTER )`
- [L5867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5867) **assignment_expression** `pMASTER->m_dwGuild = cCLUB.m_dwID`
- [L5869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5869) **call_expression** `StringCchCopy ( pMASTER->m_szNick, CHAR_SZNAME, cCLUB.m_szName )`
- [L5870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5870) **call_expression** `StringCchCopy ( NetMsg2Clt.szNickName, CHAR_SZNAME, pMASTER->m_szNick )`
- [L5871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5871) **call_expression** `SENDTOCLIENT ( pMASTER->m_dwClientID, &NetMsg2Clt )`
- [L5873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5873) **call_expression** `SENDTOCLIENT ( pMASTER->m_dwClientID, &NetMsgMember )`
- [L5876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5876) **assignment_expression** `NetMsgBrd.dwGaeaID = pMASTER->m_dwGaeaID`
- [L5877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5877) **call_expression** `StringCchCopy ( NetMsgBrd.szNickName, CHAR_SZNAME, pMASTER->m_szNick )`
- [L5878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5878) **call_expression** `pMASTER->SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgBrd )`
- [L5878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5878) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBrd`
- [L5881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5881) **init_declarator** `pMEMBER = NULL`
- [L5882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5882) **binary_expression** `i<pNetMsg->dwMemberNum`
- [L5882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5882) **for_statement** `for ( DWORD i=0; i<pNetMsg->dwMemberNum; ++i )`
- [L5882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5882) **init_declarator** `i=0`
- [L5882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5882) **update_expression** `++i`
- [L5884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5884) **assignment_expression** `pMEMBER = GetCharID ( pNetMsg->aMembers[i] )`
- [L5884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5884) **call_expression** `GetCharID ( pNetMsg->aMembers[i] )`
- [L5885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5885) **if_statement** `if ( pMEMBER )`
- [L5888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5888) **assignment_expression** `pMEMBER->m_dwGuild = cCLUB.m_dwID`
- [L5890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5890) **call_expression** `StringCchCopy ( pMEMBER->m_szNick, CHAR_SZNAME, cCLUB.m_szName )`
- [L5891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5891) **call_expression** `StringCchCopy ( NetMsg2Clt.szNickName, CHAR_SZNAME, pMEMBER->m_szNick )`
- [L5892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5892) **call_expression** `SENDTOCLIENT ( pMEMBER->m_dwClientID, &NetMsg2Clt )`
- [L5894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5894) **call_expression** `SENDTOCLIENT ( pMEMBER->m_dwClientID, &NetMsgMember )`
- [L5897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5897) **assignment_expression** `NetMsgBrd.dwGaeaID = pMEMBER->m_dwGaeaID`
- [L5898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5898) **call_expression** `StringCchCopy ( NetMsgBrd.szNickName, CHAR_SZNAME, pMEMBER->m_szNick )`
- [L5899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5899) **call_expression** `pMEMBER->SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgBrd )`
- [L5899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5899) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBrd`
- [L5903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5903) **return_statement** `return TRUE;`


### GLGaeaServer::RequestClubDissolution2Fld — [L5909–5962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5909-L5962)

`BOOL GLGaeaServer::RequestClubDissolution2Fld ( GLMSG::SNET_CLUB_DISSOLUTION_2FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5911) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L5911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5911) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L5912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5912) **if_statement** `if ( !pCLUB )`
- [L5912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5912) **return_statement** `return FALSE;`
- [L5912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5912) **unary_expression** `!pCLUB`
- [L5914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5914) **call_expression** `pCLUB->DoDissolution ( pNetMsg->tDissolution )`
- [L5919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5919) **assignment_expression** `NetMsg2Clt.tDissolution = pCLUB->m_tDissolution`
- [L5923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5923) **call_expression** `GetCharID ( pCLUB->m_dwMasterID )`
- [L5923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5923) **init_declarator** `pMASTER = GetCharID ( pCLUB->m_dwMasterID )`
- [L5924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5924) **init_declarator** `tDisTime( pNetMsg->tDissolution )`
- [L5925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5925) **if_statement** `if ( pMASTER )`
- [L5928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5928) **binary_expression** `tDisTime.GetYear() != 1970`
- [L5928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5928) **call_expression** `tDisTime.GetYear()`
- [L5928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5928) **if_statement** `if ( tDisTime.GetYear() != 1970 )`
- [L5932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5932) **assignment_expression** `nDECEXP = __int64 ( GLOGICEX::GLDIE_DECEXP(pMASTER->GETLEVEL()) * 0.01f * pMASTER->GET_LEVELUP_EXP() )`
- [L5932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5932) **binary_expression** `GLOGICEX::GLDIE_DECEXP(pMASTER->GETLEVEL()) * 0.01f`
- [L5932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5932) **binary_expression** `GLOGICEX::GLDIE_DECEXP(pMASTER->GETLEVEL()) * 0.01f * pMASTER->GET_LEVELUP_EXP()`
- [L5932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5932) **call_expression** `GLOGICEX::GLDIE_DECEXP(pMASTER->GETLEVEL())`
- [L5932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5932) **call_expression** `__int64 ( GLOGICEX::GLDIE_DECEXP(pMASTER->GETLEVEL()) * 0.01f * pMASTER->GET_LEVELUP_EXP() )`
- [L5932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5932) **call_expression** `pMASTER->GETLEVEL()`
- [L5932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5932) **call_expression** `pMASTER->GET_LEVELUP_EXP()`
- [L5933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5933) **assignment_expression** `nDECEXP = __int64 ( nDECEXP * pMASTER->GET_PK_DECEXP_RATE()*0.01f )`
- [L5933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5933) **binary_expression** `nDECEXP * pMASTER->GET_PK_DECEXP_RATE()`
- [L5933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5933) **binary_expression** `nDECEXP * pMASTER->GET_PK_DECEXP_RATE()*0.01f`
- [L5933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5933) **call_expression** `__int64 ( nDECEXP * pMASTER->GET_PK_DECEXP_RATE()*0.01f )`
- [L5933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5933) **call_expression** `pMASTER->GET_PK_DECEXP_RATE()`
- [L5934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5934) **call_expression** `pMASTER->SET_DECEXP ( nDECEXP )`
- [L5937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5937) **init_declarator** `nReExp = pMASTER->m_lnReExp`
- [L5939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5939) **call_expression** `pMASTER->ReBirthDecExp ()`
- [L5941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5941) **assignment_expression** `pMASTER->m_lnReExp = nReExp`
- [L5945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5945) **call_expression** `SENDTOCLIENT ( pMASTER->m_dwClientID, &NetMsg2Clt )`
- [L5948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5948) **call_expression** `pCLUB->m_mapMembers.begin()`
- [L5948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5948) **init_declarator** `pos = pCLUB->m_mapMembers.begin()`
- [L5949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5949) **call_expression** `pCLUB->m_mapMembers.end()`
- [L5949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5949) **init_declarator** `end = pCLUB->m_mapMembers.end()`
- [L5950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5950) **init_declarator** `pMEMBER = NULL`
- [L5951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5951) **binary_expression** `pos!=end`
- [L5951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5951) **for_statement** `for ( ; pos!=end; ++pos )`
- [L5951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5951) **update_expression** `++pos`
- [L5953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5953) **assignment_expression** `pMEMBER = GetCharID ( (*pos).first )`
- [L5953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5953) **call_expression** `GetCharID ( (*pos).first )`
- [L5954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5954) **if_statement** `if ( pMEMBER )`
- [L5957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5957) **call_expression** `SENDTOCLIENT ( pMEMBER->m_dwClientID, &NetMsg2Clt )`
- [L5961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5961) **return_statement** `return TRUE;`


### GLGaeaServer::RequestClubDel2Fld — [L5964–6018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5964-L6018)

`BOOL GLGaeaServer::RequestClubDel2Fld ( GLMSG::SNET_CLUB_DEL_2FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5966) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L5966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5966) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L5967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5967) **if_statement** `if ( !pCLUB )`
- [L5967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5967) **return_statement** `return FALSE;`
- [L5967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5967) **unary_expression** `!pCLUB`
- [L5969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5969) **call_expression** `GetCharID ( pCLUB->m_dwMasterID )`
- [L5969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5969) **init_declarator** `pCHAR = GetCharID ( pCLUB->m_dwMasterID )`
- [L5970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5970) **if_statement** `if ( pCHAR )`
- [L5973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5973) **assignment_expression** `pCHAR->m_dwGuild = CLUB_NULL`
- [L5978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5978) **call_expression** `SENDTOCLIENT ( pCHAR->m_dwClientID, &NetMsgClt )`
- [L5982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5982) **assignment_expression** `NetMsgBrd.dwGaeaID = pCHAR->m_dwGaeaID`
- [L5983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5983) **call_expression** `pCHAR->SendMsgViewAround ( (NET_MSG_GENERIC*)&NetMsgBrd )`
- [L5983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5983) **cast_expression** `(NET_MSG_GENERIC*)&NetMsgBrd`
- [L5986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5986) **call_expression** `pCLUB->m_mapMembers.begin()`
- [L5986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5986) **init_declarator** `pos = pCLUB->m_mapMembers.begin()`
- [L5987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5987) **call_expression** `pCLUB->m_mapMembers.end()`
- [L5987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5987) **init_declarator** `end = pCLUB->m_mapMembers.end()`
- [L5988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5988) **init_declarator** `pMember = NULL`
- [L5991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5991) **binary_expression** `pos!=end`
- [L5991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5991) **for_statement** `for ( ; pos!=end; ++pos )`
- [L5991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5991) **update_expression** `++pos`
- [L5993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5993) **init_declarator** `&cMEMBER = (*pos).second`
- [L5994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5994) **assignment_expression** `pMember = GetCharID ( cMEMBER.dwID )`
- [L5994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5994) **call_expression** `GetCharID ( cMEMBER.dwID )`
- [L5995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5995) **if_statement** `if ( !pMember )`
- [L5995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5995) **unary_expression** `!pMember`
- [L5997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L5997) **continue_statement** `continue;`
- [L6002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6002) **assignment_expression** `pMember->m_dwGuild = CLUB_NULL`
- [L6006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6006) **call_expression** `SENDTOCLIENT ( pMember->m_dwClientID, &NetMsgClt )`
- [L6009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6009) **assignment_expression** `NetMsgBrd.dwGaeaID = pMember->m_dwGaeaID`
- [L6010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6010) **call_expression** `pMember->SendMsgViewAround ( (NET_MSG_GENERIC*)&NetMsgBrd )`
- [L6010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6010) **cast_expression** `(NET_MSG_GENERIC*)&NetMsgBrd`
- [L6015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6015) **call_expression** `m_cClubMan.DelClub ( pNetMsg->dwClubID )`
- [L6017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6017) **return_statement** `return TRUE;`


### GLGaeaServer::RequestClubAdd2Fld — [L6020–6071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6020-L6071)

`BOOL GLGaeaServer::RequestClubAdd2Fld ( GLMSG::SNET_CLUB_MEMBER_ADD_2FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6022) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L6022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6022) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L6023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6023) **if_statement** `if ( !pCLUB )`
- [L6023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6023) **return_statement** `return FALSE;`
- [L6023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6023) **unary_expression** `!pCLUB`
- [L6025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6025) **call_expression** `pCLUB->AddMember ( pNetMsg->dwMember, pNetMsg->szMember, NULL )`
- [L6028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6028) **call_expression** `NetMsgMember.ADDMEMBER ( pNetMsg->dwMember, NULL, pNetMsg->szMember )`
- [L6030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6030) **call_expression** `GetCharID ( pCLUB->m_dwMasterID )`
- [L6030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6030) **init_declarator** `pMASTER = GetCharID ( pCLUB->m_dwMasterID )`
- [L6031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6031) **if_statement** `if ( pMASTER )`
- [L6034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6034) **call_expression** `SENDTOCLIENT ( pMASTER->m_dwClientID, &NetMsgMember )`
- [L6037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6037) **call_expression** `pCLUB->m_mapMembers.begin()`
- [L6037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6037) **init_declarator** `pos = pCLUB->m_mapMembers.begin()`
- [L6038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6038) **call_expression** `pCLUB->m_mapMembers.end()`
- [L6038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6038) **init_declarator** `end = pCLUB->m_mapMembers.end()`
- [L6039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6039) **init_declarator** `pMember = NULL`
- [L6040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6040) **binary_expression** `pos!=end`
- [L6040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6040) **for_statement** `for ( ; pos!=end; ++pos )`
- [L6040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6040) **update_expression** `++pos`
- [L6042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6042) **init_declarator** `&cMEMBER = (*pos).second`
- [L6043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6043) **binary_expression** `cMEMBER.dwID==pNetMsg->dwMember`
- [L6043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6043) **continue_statement** `continue;`
- [L6043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6043) **if_statement** `if ( cMEMBER.dwID==pNetMsg->dwMember )`
- [L6045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6045) **assignment_expression** `pMember = GetCharID ( cMEMBER.dwID )`
- [L6045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6045) **call_expression** `GetCharID ( cMEMBER.dwID )`
- [L6046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6046) **continue_statement** `continue;`
- [L6046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6046) **if_statement** `if ( !pMember )`
- [L6046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6046) **unary_expression** `!pMember`
- [L6049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6049) **call_expression** `SENDTOCLIENT ( pMember->m_dwClientID, &NetMsgMember )`
- [L6053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6053) **call_expression** `GetCharID ( pNetMsg->dwMember )`
- [L6053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6053) **init_declarator** `pNEW_MEMBER = GetCharID ( pNetMsg->dwMember )`
- [L6054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6054) **if_statement** `if ( pNEW_MEMBER )`
- [L6056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6056) **assignment_expression** `pNEW_MEMBER->m_dwGuild = pCLUB->m_dwID`
- [L6059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6059) **call_expression** `pNEW_MEMBER->MsgClubInfo ()`
- [L6063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6063) **assignment_expression** `NetMsgBrd.dwGaeaID = pNEW_MEMBER->m_dwGaeaID`
- [L6064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6064) **assignment_expression** `NetMsgBrd.dwClubID = pNEW_MEMBER->m_dwGuild`
- [L6065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6065) **assignment_expression** `NetMsgBrd.dwMarkVer = pCLUB->m_dwMarkVER`
- [L6066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6066) **call_expression** `StringCchCopy( NetMsgBrd.szNickName, CHAR_SZNAME, pNEW_MEMBER->m_szNick )`
- [L6067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6067) **call_expression** `pNEW_MEMBER->SendMsgViewAround ( (NET_MSG_GENERIC*)&NetMsgBrd )`
- [L6067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6067) **cast_expression** `(NET_MSG_GENERIC*)&NetMsgBrd`
- [L6070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6070) **return_statement** `return TRUE;`


### GLGaeaServer::RequestClubDel — [L6073–6136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6073-L6136)

`BOOL GLGaeaServer::RequestClubDel ( GLMSG::SNET_CLUB_MEMBER_DEL_2FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6075) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwClub )`
- [L6075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6075) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( pNetMsg->dwClub )`
- [L6076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6076) **if_statement** `if ( !pCLUB )`
- [L6076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6076) **return_statement** `return FALSE;`
- [L6076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6076) **unary_expression** `!pCLUB`
- [L6078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6078) **call_expression** `pCLUB->SetMemberCDMFlag(pNetMsg->dwMember, FALSE)`
- [L6081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6081) **call_expression** `pCLUB->DelMember ( pNetMsg->dwMember )`
- [L6083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6083) **call_expression** `GetCharID ( pNetMsg->dwMember )`
- [L6083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6083) **init_declarator** `pCHAR = GetCharID ( pNetMsg->dwMember )`
- [L6084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6084) **if_statement** `if ( pCHAR )`
- [L6087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6087) **assignment_expression** `pCHAR->m_dwGuild = CLUB_NULL`
- [L6090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6090) **assignment_expression** `pCHAR->m_tSECEDE = pNetMsg->tSECEDE`
- [L6094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6094) **call_expression** `SENDTOCLIENT ( pCHAR->m_dwClientID, &NetMsgInfo )`
- [L6098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6098) **assignment_expression** `NetMsgBrd.dwGaeaID = pCHAR->m_dwGaeaID`
- [L6099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6099) **call_expression** `pCHAR->SendMsgViewAround ( (NET_MSG_GENERIC*)&NetMsgBrd )`
- [L6099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6099) **cast_expression** `(NET_MSG_GENERIC*)&NetMsgBrd`
- [L6105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6105) **assignment_expression** `NetMsgClt.dwClub = pNetMsg->dwClub`
- [L6106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6106) **assignment_expression** `NetMsgClt.dwMember = pNetMsg->dwMember`
- [L6108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6108) **call_expression** `GetCharID ( pCLUB->m_dwMasterID )`
- [L6108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6108) **init_declarator** `pMASTER = GetCharID ( pCLUB->m_dwMasterID )`
- [L6109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6109) **if_statement** `if ( pMASTER )`
- [L6112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6112) **call_expression** `SENDTOCLIENT ( pMASTER->m_dwClientID, &NetMsgClt )`
- [L6115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6115) **call_expression** `pCLUB->m_mapMembers.begin()`
- [L6115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6115) **init_declarator** `pos = pCLUB->m_mapMembers.begin()`
- [L6116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6116) **call_expression** `pCLUB->m_mapMembers.end()`
- [L6116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6116) **init_declarator** `end = pCLUB->m_mapMembers.end()`
- [L6117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6117) **init_declarator** `pMember = NULL`
- [L6118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6118) **binary_expression** `pos!=end`
- [L6118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6118) **for_statement** `for ( ; pos!=end; ++pos )`
- [L6118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6118) **update_expression** `++pos`
- [L6120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6120) **init_declarator** `&cMEMBER = (*pos).second`
- [L6121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6121) **binary_expression** `cMEMBER.dwID==pNetMsg->dwMember`
- [L6121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6121) **continue_statement** `continue;`
- [L6121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6121) **if_statement** `if ( cMEMBER.dwID==pNetMsg->dwMember )`
- [L6123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6123) **assignment_expression** `pMember = GetCharID ( cMEMBER.dwID )`
- [L6123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6123) **call_expression** `GetCharID ( cMEMBER.dwID )`
- [L6124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6124) **if_statement** `if ( !pMember )`
- [L6124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6124) **unary_expression** `!pMember`
- [L6126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6126) **continue_statement** `continue;`
- [L6131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6131) **call_expression** `SENDTOCLIENT ( pMember->m_dwClientID, &NetMsgClt )`
- [L6135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6135) **return_statement** `return TRUE;`


### GLGaeaServer::RequestClubMarkChange — [L6138–6164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6138-L6164)

`BOOL GLGaeaServer::RequestClubMarkChange ( GLMSG::SNET_CLUB_MARK_CHANGE_2FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6140) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwClub )`
- [L6140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6140) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( pNetMsg->dwClub )`
- [L6141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6141) **if_statement** `if ( !pCLUB )`
- [L6141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6141) **return_statement** `return FALSE;`
- [L6141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6141) **unary_expression** `!pCLUB`
- [L6143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6143) **assignment_expression** `pCLUB->m_dwMarkVER = pNetMsg->dwMarkVER`
- [L6144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6144) **binary_expression** `sizeof(DWORD)*EMCLUB_MARK_SX`
- [L6144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6144) **binary_expression** `sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY`
- [L6144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6144) **call_expression** `memcpy ( pCLUB->m_aryMark, pNetMsg->aryMark, sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY )`
- [L6144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6144) **sizeof_expression** `sizeof(DWORD)`
- [L6147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6147) **assignment_expression** `NetMsgBrd.dwMarkVer = pCLUB->m_dwMarkVER`
- [L6149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6149) **call_expression** `pCLUB->m_mapMembers.begin()`
- [L6149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6149) **init_declarator** `pos = pCLUB->m_mapMembers.begin()`
- [L6150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6150) **call_expression** `pCLUB->m_mapMembers.end()`
- [L6150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6150) **init_declarator** `end = pCLUB->m_mapMembers.end()`
- [L6151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6151) **binary_expression** `pos!=end`
- [L6151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6151) **for_statement** `for ( ; pos!=end; ++pos )`
- [L6151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6151) **update_expression** `++pos`
- [L6153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6153) **init_declarator** `&cMEMBER = (*pos).second`
- [L6154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6154) **call_expression** `GetCharID ( cMEMBER.dwID )`
- [L6154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6154) **init_declarator** `pMember = GetCharID ( cMEMBER.dwID )`
- [L6155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6155) **continue_statement** `continue;`
- [L6155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6155) **if_statement** `if ( !pMember )`
- [L6155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6155) **unary_expression** `!pMember`
- [L6157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6157) **assignment_expression** `NetMsgBrd.dwGaeaID = pMember->m_dwGaeaID`
- [L6160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6160) **call_expression** `pMember->SendMsgViewAround ( (NET_MSG_GENERIC*)&NetMsgBrd )`
- [L6160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6160) **cast_expression** `(NET_MSG_GENERIC*)&NetMsgBrd`
- [L6163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6163) **return_statement** `return TRUE;`


### GLGaeaServer::RequestClubSubMaster — [L6166–6199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6166-L6199)

`BOOL GLGaeaServer::RequestClubSubMaster ( GLMSG::SNET_CLUB_SUBMASTER_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6168) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L6168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6168) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L6169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6169) **if_statement** `if ( !pCLUB )`
- [L6169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6169) **return_statement** `return FALSE;`
- [L6169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6169) **unary_expression** `!pCLUB`
- [L6171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6171) **call_expression** `pCLUB->SetMemberFlag ( pNetMsg->dwCharID, pNetMsg->dwFlags )`
- [L6172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6172) **assignment_expression** `pCLUB->m_dwCDCertifior = pNetMsg->dwCDCertifior`
- [L6174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6174) **init_declarator** `dwCHARID = pNetMsg->dwCharID`
- [L6175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6175) **call_expression** `GetCharID ( dwCHARID )`
- [L6175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6175) **init_declarator** `pSUB = GetCharID ( dwCHARID )`
- [L6176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6176) **if_statement** `if ( pSUB )`
- [L6179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6179) **assignment_expression** `NetMsgBrd.dwGaeaID = pSUB->m_dwGaeaID`
- [L6180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6180) **assignment_expression** `NetMsgBrd.dwFLAGS \|= SDROP_CHAR::CLUB_CD`
- [L6180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6180) **call_expression** `pCLUB->IsMemberFlgCDCertify(dwCHARID)`
- [L6180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6180) **if_statement** `if ( pCLUB->IsMemberFlgCDCertify(dwCHARID) )`
- [L6181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6181) **assignment_expression** `NetMsgBrd.dwFLAGS = NULL`
- [L6183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6183) **call_expression** `pSUB->SendMsgViewAround ( (NET_MSG_GENERIC*)&NetMsgBrd )`
- [L6183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6183) **cast_expression** `(NET_MSG_GENERIC*)&NetMsgBrd`
- [L6186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6186) **assignment_expression** `dwCHARID = pCLUB->m_dwMasterID`
- [L6187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6187) **call_expression** `GetCharID ( dwCHARID )`
- [L6187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6187) **init_declarator** `pMASTER = GetCharID ( dwCHARID )`
- [L6188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6188) **if_statement** `if ( pMASTER )`
- [L6191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6191) **assignment_expression** `NetMsgBrd.dwGaeaID = pMASTER->m_dwGaeaID`
- [L6192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6192) **assignment_expression** `NetMsgBrd.dwFLAGS \|= SDROP_CHAR::CLUB_CD`
- [L6192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6192) **call_expression** `pCLUB->IsMemberFlgCDCertify(dwCHARID)`
- [L6192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6192) **if_statement** `if ( pCLUB->IsMemberFlgCDCertify(dwCHARID) )`
- [L6193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6193) **assignment_expression** `NetMsgBrd.dwFLAGS = NULL`
- [L6195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6195) **call_expression** `pMASTER->SendMsgViewAround ( (NET_MSG_GENERIC*)&NetMsgBrd )`
- [L6195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6195) **cast_expression** `(NET_MSG_GENERIC*)&NetMsgBrd`
- [L6198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6198) **return_statement** `return TRUE;`


### GLGaeaServer::RequestClubAuthority — [L6201–6237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6201-L6237)

`BOOL GLGaeaServer::RequestClubAuthority ( GLMSG::SNET_CLUB_AUTHORITY_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6203) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L6203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6203) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( pNetMsg->dwClubID )`
- [L6204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6204) **if_statement** `if ( !pCLUB )`
- [L6204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6204) **return_statement** `return FALSE;`
- [L6204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6204) **unary_expression** `!pCLUB`
- [L6206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6206) **binary_expression** `pNetMsg->dwCharID == GAEAID_NULL`
- [L6206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6206) **if_statement** `if ( pNetMsg->dwCharID == GAEAID_NULL )`
- [L6206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6206) **return_statement** `return FALSE;`
- [L6208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6208) **call_expression** `pCLUB->GetMember( pNetMsg->dwCharID )`
- [L6208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6208) **init_declarator** `* pMember = pCLUB->GetMember( pNetMsg->dwCharID )`
- [L6209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6209) **if_statement** `if ( !pMember )`
- [L6209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6209) **return_statement** `return FALSE;`
- [L6209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6209) **unary_expression** `!pMember`
- [L6211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6211) **assignment_expression** `pCLUB->m_dwMasterID = pNetMsg->dwCharID`
- [L6212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6212) **call_expression** `StringCchCopy( pCLUB->m_szMasterName, CHAR_SZNAME, pMember->m_szName )`
- [L6217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6217) **assignment_expression** `NetMsgClt.dwCharID = pCLUB->m_dwMasterID`
- [L6218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6218) **assignment_expression** `NetMsgBrd.dwCharID = pCLUB->m_dwMasterID`
- [L6220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6220) **call_expression** `pCLUB->m_mapMembers.begin()`
- [L6220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6220) **init_declarator** `pos = pCLUB->m_mapMembers.begin()`
- [L6221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6221) **call_expression** `pCLUB->m_mapMembers.end()`
- [L6221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6221) **init_declarator** `end = pCLUB->m_mapMembers.end()`
- [L6222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6222) **binary_expression** `pos!=end`
- [L6222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6222) **for_statement** `for ( ; pos!=end; ++pos )`
- [L6222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6222) **update_expression** `++pos`
- [L6224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6224) **init_declarator** `&cMEMBER = (*pos).second`
- [L6225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6225) **call_expression** `GetCharID ( cMEMBER.dwID )`
- [L6225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6225) **init_declarator** `pMember = GetCharID ( cMEMBER.dwID )`
- [L6226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6226) **continue_statement** `continue;`
- [L6226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6226) **if_statement** `if ( !pMember )`
- [L6226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6226) **unary_expression** `!pMember`
- [L6228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6228) **call_expression** `SENDTOCLIENT ( pMember->m_dwClientID, &NetMsgClt )`
- [L6230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6230) **assignment_expression** `NetMsgBrd.dwGaeaID = pMember->m_dwGaeaID`
- [L6233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6233) **call_expression** `pMember->SendMsgViewAround ( (NET_MSG_GENERIC*)&NetMsgBrd )`
- [L6233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6233) **cast_expression** `(NET_MSG_GENERIC*)&NetMsgBrd`
- [L6236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6236) **return_statement** `return TRUE;`


### GLGaeaServer::ReqClubMemberRename — [L6239–6266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6239-L6266)

`BOOL GLGaeaServer::ReqClubMemberRename ( GLMSG::SNET_CLUB_MEMBER_RENAME_FLD* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6242) **call_expression** `GetClubMan()`
- [L6242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6242) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwClubID )`
- [L6242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6242) **init_declarator** `* pCLUB = GetClubMan().GetClub ( pNetMsg->dwClubID )`
- [L6245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6245) **if_statement** `if ( pCLUB )`
- [L6247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6247) **call_expression** `pCLUB->GetMember ( pNetMsg->dwCharID )`
- [L6247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6247) **init_declarator** `* pClubMember = pCLUB->GetMember ( pNetMsg->dwCharID )`
- [L6249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6249) **call_expression** `pCLUB->IsMaster ( pNetMsg->dwCharID )`
- [L6249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6249) **if_statement** `if ( pCLUB->IsMaster ( pNetMsg->dwCharID ) )`
- [L6251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6251) **call_expression** `StringCchCopy ( pCLUB->m_szMasterName , CHAR_SZNAME, pNetMsg->szName )`
- [L6253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6253) **if_statement** `if ( pClubMember )`
- [L6255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6255) **call_expression** `StringCchCopy ( pClubMember->m_szName , CHAR_SZNAME, pNetMsg->szName )`
- [L6259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6259) **call_expression** `GLGaeaServer::GetInstance()`
- [L6259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6259) **call_expression** `GLGaeaServer::GetInstance().GetCharID ( pNetMsg->dwCharID )`
- [L6259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6259) **init_declarator** `pCHAR = GLGaeaServer::GetInstance().GetCharID ( pNetMsg->dwCharID )`
- [L6260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6260) **if_statement** `if ( pCHAR )`
- [L6262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6262) **call_expression** `GLGaeaServer::GetInstance()`
- [L6262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6262) **call_expression** `GLGaeaServer::GetInstance().ChangeNameMap ( pCHAR, pCHAR->m_szName, pNetMsg->szName )`
- [L6265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6265) **return_statement** `return TRUE;`


### GLGaeaServer::CheckMarketState — [L6268–6278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6268-L6278)

`void GLGaeaServer::CheckMarketState( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNETPC_MARKETCHECK *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6270) **binary_expression** `dwGaeaID == GAEAID_NULL`
- [L6270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6270) **if_statement** `if ( dwGaeaID == GAEAID_NULL )`
- [L6270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6270) **return_statement** `return;`
- [L6272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6272) **call_expression** `GetChar ( dwGaeaID )`
- [L6272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6272) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L6274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6274) **binary_expression** `pChar == NULL`
- [L6274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6274) **if_statement** `if( pChar == NULL )`
- [L6276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6276) **call_expression** `GetConsoleMsg()`
- [L6276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6276) **call_expression** `GetConsoleMsg()->Write ( LOG_TEXT_CONSOLE, "<string>", dwGaeaID )`


### GLGaeaServer::RequestNpcRecall — [L6280–6357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6280-L6357)

`BOOL GLGaeaServer::RequestNpcRecall( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_INVEN_NPC_RECALL *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6283) **call_expression** `GetChar(dwGaeaID)`
- [L6283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6283) **init_declarator** `* pChar = GetChar(dwGaeaID)`
- [L6284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6284) **if_statement** `if ( !pChar )`
- [L6284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6284) **return_statement** `return FALSE;`
- [L6284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6284) **unary_expression** `!pChar`
- [L6290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6290) **call_expression** `pChar->m_cInventory.FindPosItem ( pNetMsg->wPosX, pNetMsg->wPosY )`
- [L6290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6290) **init_declarator** `*pINVENITEM = pChar->m_cInventory.FindPosItem ( pNetMsg->wPosX, pNetMsg->wPosY )`
- [L6291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6291) **if_statement** `if ( !pINVENITEM )`
- [L6291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6291) **unary_expression** `!pINVENITEM`
- [L6293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6293) **assignment_expression** `NetMsgFB.emFB = EMREQ_NPC_RECALL_FB_NOITEM`
- [L6294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6294) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L6295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6295) **return_statement** `return FALSE;`
- [L6298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6298) **call_expression** `pChar->CheckCoolTime( pINVENITEM->sItemCustom.sNativeID )`
- [L6298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6298) **if_statement** `if ( pChar->CheckCoolTime( pINVENITEM->sItemCustom.sNativeID ) )`
- [L6298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6298) **return_statement** `return FALSE;`
- [L6302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6302) **call_expression** `GLItemMan::GetInstance()`
- [L6302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6302) **call_expression** `GLItemMan::GetInstance().GetItem ( pINVENITEM->sItemCustom.sNativeID )`
- [L6302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6302) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pINVENITEM->sItemCustom.sNativeID )`
- [L6303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6303) **binary_expression** `!pItem \|\| pItem->sBasicOp.emItemType!=ITEM_NPC_RECALL`
- [L6303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6303) **binary_expression** `pItem->sBasicOp.emItemType!=ITEM_NPC_RECALL`
- [L6303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6303) **if_statement** `if ( !pItem \|\| pItem->sBasicOp.emItemType!=ITEM_NPC_RECALL )`
- [L6303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6303) **unary_expression** `!pItem`
- [L6305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6305) **assignment_expression** `NetMsgFB.emFB = EMREQ_NPC_RECALL_FB_NOITEM`
- [L6306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6306) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L6307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6307) **return_statement** `return FALSE;`
- [L6310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6310) **init_declarator** `sID(pItem->sBasicOp.sSubID )`
- [L6311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6311) **call_expression** `GLCrowDataMan::GetInstance()`
- [L6311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6311) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( sID )`
- [L6311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6311) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( sID )`
- [L6312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6312) **if_statement** `if ( !pCrowData )`
- [L6312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6312) **unary_expression** `!pCrowData`
- [L6314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6314) **assignment_expression** `NetMsgFB.emFB = EMREQ_NPC_RECALL_FB_NPC`
- [L6315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6315) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L6316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6316) **return_statement** `return FALSE;`
- [L6319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6319) **call_expression** `GetByMapID ( pChar->m_sMapID )`
- [L6319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6319) **init_declarator** `* pLandMan = GetByMapID ( pChar->m_sMapID )`
- [L6320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6320) **if_statement** `if( !pLandMan )`
- [L6320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6320) **unary_expression** `!pLandMan`
- [L6322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6322) **assignment_expression** `NetMsgFB.emFB = EMREQ_NPC_RECALL_FB_FAIL`
- [L6323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6323) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L6324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6324) **return_statement** `return FALSE;`
- [L6327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6327) **call_expression** `pLandMan->DropCrow ( sID, pChar->m_vPos.x, pChar->m_vPos.z )`
- [L6327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6327) **init_declarator** `dwMobID = pLandMan->DropCrow ( sID, pChar->m_vPos.x, pChar->m_vPos.z )`
- [L6329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6329) **binary_expression** `dwMobID == UINT_MAX`
- [L6329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6329) **if_statement** `if ( dwMobID == UINT_MAX )`
- [L6331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6331) **assignment_expression** `NetMsgFB.emFB = EMREQ_NPC_RECALL_FB_POS`
- [L6332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6332) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L6333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6333) **return_statement** `return FALSE;`
- [L6336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6336) **call_expression** `pLandMan->GetCrow( dwMobID )`
- [L6336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6336) **init_declarator** `pCrow = pLandMan->GetCrow( dwMobID )`
- [L6337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6337) **if_statement** `if ( !pCrow )`
- [L6337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6337) **unary_expression** `!pCrow`
- [L6339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6339) **assignment_expression** `NetMsgFB.emFB = EMREQ_NPC_RECALL_FB_POS`
- [L6340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6340) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L6341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6341) **return_statement** `return FALSE;`
- [L6344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6344) **assignment_expression** `pCrow->m_bNpcRecall = true`
- [L6345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6345) **assignment_expression** `pCrow->m_dwCallCharID = pChar->m_dwCharID`
- [L6346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6346) **assignment_expression** `pCrow->m_dwCallUserID = pChar->GetUserID()`
- [L6346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6346) **call_expression** `pChar->GetUserID()`
- [L6347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6347) **assignment_expression** `pCrow->m_tGenTime = CTime::GetCurrentTime().GetTime()`
- [L6347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6347) **call_expression** `CTime::GetCurrentTime()`
- [L6347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6347) **call_expression** `CTime::GetCurrentTime().GetTime()`
- [L6350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6350) **call_expression** `pChar->DoDrugInvenItem ( pNetMsg->wPosX, pNetMsg->wPosY, true )`
- [L6353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6353) **assignment_expression** `NetMsgFB.emFB = EMREQ_NPC_RECALL_FB_OK`
- [L6354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6354) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L6356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6356) **return_statement** `return TRUE;`


### GLGaeaServer::RequestNpcCommission — [L6359–6376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6359-L6376)

`BOOL GLGaeaServer::RequestNpcCommission( GLMSG::SNET_INVEN_NPC_COMMISSION_FB* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6361) **binary_expression** `pNetMsg->emFB == EMREQ_NPC_COMMISSION_CHAR`
- [L6361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6361) **if_statement** `if ( pNetMsg->emFB == EMREQ_NPC_COMMISSION_CHAR )`
- [L6363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6363) **call_expression** `GLGaeaServer::GetInstance()`
- [L6363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6363) **call_expression** `GLGaeaServer::GetInstance().GetCharID( pNetMsg->dwCharID )`
- [L6363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6363) **init_declarator** `* pChar = GLGaeaServer::GetInstance().GetCharID( pNetMsg->dwCharID )`
- [L6364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6364) **if_statement** `if ( !pChar )`
- [L6364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6364) **return_statement** `return FALSE;`
- [L6364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6364) **unary_expression** `!pChar`
- [L6366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6366) **call_expression** `pChar->UpdateNpcCommission( pNetMsg->lnCommission )`
- [L6369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6369) **binary_expression** `pNetMsg->emFB == EMREQ_NPC_COMMISSION_DB`
- [L6369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6369) **if_statement** `if ( pNetMsg->emFB == EMREQ_NPC_COMMISSION_DB )`
- [L6372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6372) **call_expression** `SaveNpcCommissionDB( pNetMsg->dwCharID, pNetMsg->dwUserID, pNetMsg->lnCommission )`
- [L6375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6375) **return_statement** `return TRUE;`


### GLGaeaServer::MsgProcess — [L6381–7534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6381-L7534)

`HRESULT GLGaeaServer::MsgProcess ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6385) **call_expression** `IsEmulatorMode()`
- [L6385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6385) **if_statement** `if (!IsEmulatorMode())`
- [L6385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6385) **unary_expression** `!IsEmulatorMode()`
- [L6387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6387) **call_expression** `GetChar(dwGaeaID)`
- [L6387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6387) **init_declarator** `pChar1 = GetChar(dwGaeaID)`
- [L6388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6388) **binary_expression** `pChar1 && pChar1->IsSpam()`
- [L6388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6388) **call_expression** `pChar1->IsSpam()`
- [L6388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6388) **if_statement** `if (pChar1 && pChar1->IsSpam())`
- [L6388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6388) **return_statement** `return E_FAIL;`
- [L6392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6392) **init_declarator** `wCounter(0)`
- [L6394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6394) **switch_statement** `switch ( nmg->nType )`
- [L6396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6396) **case_statement** `case NET_MSG_CHAT`
- [L6397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6397) **binary_expression** `dwGaeaID == GAEAID_NULL`
- [L6397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6397) **if_statement** `if ( dwGaeaID == GAEAID_NULL )`
- [L6397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6397) **return_statement** `return E_FAIL;`
- [L6398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6398) **call_expression** `ChatMsgProc ( nmg, dwClientID, dwGaeaID )`
- [L6399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6399) **break_statement** `break;`
- [L6401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6401) **case_statement** `case NET_MSG_CHAT_LOUDSPEAKER`
- [L6403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6403) **case_statement** `case NET_MSG_GCTRL_REQ_READY`
- [L6405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6405) **case_statement** `case NET_MSG_GCTRL_ACTSTATE`
- [L6406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6406) **case_statement** `case NET_MSG_GCTRL_MOVESTATE`
- [L6407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6407) **case_statement** `case NET_MSG_GCTRL_GOTO`
- [L6408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6408) **case_statement** `case NET_MSG_VIETNAM_TIME_REQ`
- [L6409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6409) **case_statement** `case NET_MSG_GCTRL_ATTACK`
- [L6410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6410) **case_statement** `case NET_MSG_GCTRL_ATTACK_CANCEL`
- [L6412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6412) **case_statement** `case NET_MSG_GCTRL_REQ_FIELD_TO_INVEN`
- [L6413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6413) **case_statement** `case NET_MSG_GCTRL_REQ_FIELD_TO_HOLD`
- [L6415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6415) **case_statement** `case NET_MSG_GCTRL_REQ_INVEN_TO_HOLD`
- [L6416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6416) **case_statement** `case NET_MSG_GCTRL_REQ_HOLD_ARRAY`
- [L6418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6418) **case_statement** `case NET_MSG_GCTRL_REQ_VNGAIN_TO_HOLD`
- [L6419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6419) **case_statement** `case NET_MSG_GCTRL_REQ_VNGAIN_EX_HOLD`
- [L6420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6420) **case_statement** `case NET_MSG_GCTRL_REQ_HOLD_TO_VNGAIN`
- [L6421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6421) **case_statement** `case NET_MSG_GCTRL_REQ_VNGAIN_INVEN_RESET`
- [L6422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6422) **case_statement** `case NET_MSG_GCTRL_REQ_VNINVEN_TO_INVEN`
- [L6424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6424) **case_statement** `case NET_MSG_GCTRL_REQ_INVEN_EX_HOLD`
- [L6425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6425) **case_statement** `case NET_MSG_GCTRL_REQ_INVEN_TO_SLOT`
- [L6427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6427) **case_statement** `case NET_MSG_GCTRL_REQ_INVEN_SPLIT`
- [L6429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6429) **case_statement** `case NET_MSG_GCTRL_REQ_SLOT_TO_HOLD`
- [L6430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6430) **case_statement** `case NET_MSG_GCTRL_REQ_SLOT_EX_HOLD`
- [L6432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6432) **case_statement** `case NET_MSG_GCTRL_REQ_HOLD_TO_FIELD`
- [L6433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6433) **case_statement** `case NET_MSG_GCTRL_REQ_HOLD_TO_INVEN`
- [L6434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6434) **case_statement** `case NET_MSG_GCTRL_REQ_HOLD_TO_SLOT`
- [L6435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6435) **case_statement** `case NET_MSG_GCTRL_REQ_SLOT_CHANGE`
- [L6437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6437) **case_statement** `case NET_MSG_GCTRL_REQ_BUY_FROM_NPC`
- [L6438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6438) **case_statement** `case NET_MSG_GCTRL_REQ_SALE_TO_NPC`
- [L6440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6440) **case_statement** `case NET_MSG_GCTRL_REQ_REBIRTH`
- [L6441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6441) **case_statement** `case NET_MSG_GCTRL_REQ_LEVELUP`
- [L6442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6442) **case_statement** `case NET_MSG_GCTRL_REQ_STATSUP`
- [L6444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6444) **case_statement** `case NET_MSG_GCTRL_FIRECRACKER`
- [L6445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6445) **case_statement** `case NET_MSG_GCTRL_REQ_INVENDRUG`
- [L6446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6446) **case_statement** `case NET_MSG_GCTRL_REQ_DAMAGE_OVERLAP`
- [L6447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6447) **case_statement** `case NET_MSG_GCTRL_REQ_SUICIDE_CMD`
- [L6448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6448) **case_statement** `case NET_MSG_GCTRL_INVEN_BOXOPEN`
- [L6449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6449) **case_statement** `case NET_MSG_GCTRL_INVEN_DISGUISE`
- [L6450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6450) **case_statement** `case NET_MSG_GCTRL_INVEN_CLEANSER`
- [L6451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6451) **case_statement** `case NET_MSG_GCTRL_INVEN_GMITEM`
- [L6453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6453) **case_statement** `case NET_MSG_GCTRL_CHARGED_ITEM_GET`
- [L6454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6454) **case_statement** `case NET_MSG_GCTRL_GET_CHARGEDITEM_FROMDB`
- [L6456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6456) **case_statement** `case NET_MSG_GCTRL_REQ_LEARNSKILL_NONINVEN`
- [L6458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6458) **case_statement** `case NET_MSG_GCTRL_REQ_LEARNSKILL`
- [L6459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6459) **case_statement** `case NET_MSG_GCTRL_REQ_SKILLUP`
- [L6461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6461) **case_statement** `case NET_MSG_GCTRL_REQ_SKILL`
- [L6462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6462) **case_statement** `case NET_MSG_GCTRL_SKILL_CANCEL`
- [L6464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6464) **case_statement** `case NET_MSG_GCTRL_REQ_SKILLQ_ACTIVE`
- [L6465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6465) **case_statement** `case NET_MSG_GCTRL_REQ_SKILLQ_SET`
- [L6466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6466) **case_statement** `case NET_MSG_GCTRL_REQ_SKILLQ_RESET`
- [L6468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6468) **case_statement** `case NET_MSG_GCTRL_REQ_ACTIONQ_SET`
- [L6469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6469) **case_statement** `case NET_MSG_GCTRL_REQ_ACTIONQ_RESET`
- [L6471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6471) **case_statement** `case NET_MSG_GCTRL_REQ_GETSTORAGE`
- [L6472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6472) **case_statement** `case NET_MSG_GCTRL_REQ_STORAGEDRUG`
- [L6473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6473) **case_statement** `case NET_MSG_GCTRL_REQ_STORAGESKILL`
- [L6475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6475) **case_statement** `case NET_MSG_GCTRL_REQ_STORAGE_TO_HOLD`
- [L6476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6476) **case_statement** `case NET_MSG_GCTRL_REQ_STORAGE_EX_HOLD`
- [L6477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6477) **case_statement** `case NET_MSG_GCTRL_REQ_HOLD_TO_STORAGE`
- [L6478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6478) **case_statement** `case NET_MSG_GCTRL_STORAGE_SAVE_MONEY`
- [L6479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6479) **case_statement** `case NET_MSG_GCTRL_STORAGE_DRAW_MONEY`
- [L6481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6481) **case_statement** `case NET_MSG_GCTRL_REQ_MONEY_TO_FIELD`
- [L6482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6482) **case_statement** `case NET_MSG_GCTRL_REQ_STORAGE_SPLIT`
- [L6483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6483) **case_statement** `case NET_MSG_GCTRL_INVEN_GRINDING`
- [L6484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6484) **case_statement** `case NET_MSG_GCTRL_INVEN_RESET_SKST`
- [L6486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6486) **case_statement** `case NET_MSG_GCTRL_REGEN_GATE`
- [L6487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6487) **case_statement** `case NET_MSG_GCTRL_CURE`
- [L6488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6488) **case_statement** `case NET_MSG_GCTRL_REVIVE`
- [L6489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6489) **case_statement** `case NET_MSG_GCTRL_2_FRIEND_FLD`
- [L6490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6490) **case_statement** `case NET_MSG_GM_MOVE2CHAR_FLD`
- [L6492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6492) **case_statement** `case NET_MSG_GCTRL_GETEXP_RECOVERY`
- [L6493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6493) **case_statement** `case NET_MSG_GCTRL_RECOVERY`
- [L6494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6494) **case_statement** `case NET_MSG_GCTRL_GETEXP_RECOVERY_NPC`
- [L6495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6495) **case_statement** `case NET_MSG_GCTRL_RECOVERY_NPC`
- [L6497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6497) **case_statement** `case NET_MSG_GCTRL_CHARRESET`
- [L6498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6498) **case_statement** `case NET_MSG_GCTRL_INVEN_CHARCARD`
- [L6499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6499) **case_statement** `case NET_MSG_GCTRL_INVEN_STORAGECARD`
- [L6500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6500) **case_statement** `case NET_MSG_GCTRL_INVEN_INVENLINE`
- [L6501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6501) **case_statement** `case NET_MSG_GCTRL_INVEN_STORAGEOPEN`
- [L6502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6502) **case_statement** `case NET_MSG_GCTRL_INVEN_REMODELOPEN`
- [L6503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6503) **case_statement** `case NET_MSG_GCTRL_INVEN_GARBAGEOPEN`
- [L6504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6504) **case_statement** `case NET_MSG_GCTRL_INVEN_STORAGECLOSE`
- [L6505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6505) **case_statement** `case NET_MSG_GCTRL_INVEN_PREMIUMSET`
- [L6506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6506) **case_statement** `case NET_MSG_GCTRL_INVEN_RANDOMBOXOPEN`
- [L6507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6507) **case_statement** `case NET_MSG_GCTRL_INVEN_DISJUNCTION`
- [L6509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6509) **case_statement** `case NET_MSG_GCTRL_INVEN_HAIR_CHANGE`
- [L6510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6510) **case_statement** `case NET_MSG_GCTRL_INVEN_FACE_CHANGE`
- [L6511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6511) **case_statement** `case NET_MSG_GCTRL_INVEN_HAIRSTYLE_CHANGE`
- [L6512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6512) **case_statement** `case NET_MSG_GCTRL_INVEN_HAIRCOLOR_CHANGE`
- [L6513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6513) **case_statement** `case NET_MSG_GCTRL_INVEN_FACESTYLE_CHANGE`
- [L6514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6514) **case_statement** `case NET_MSG_GCTRL_INVEN_GENDER_CHANGE`
- [L6515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6515) **case_statement** `case NET_MSG_GCTRL_INVEN_RENAME`
- [L6516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6516) **case_statement** `case NET_MSG_GCTRL_INVEN_RENAME_FROM_DB`
- [L6518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6518) **case_statement** `case NET_MSG_GCTRL_INVEN_VIETNAM_INVENGET`
- [L6520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6520) **case_statement** `case NET_MSG_GCTRL_CONFRONT_START2_FLD`
- [L6521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6521) **case_statement** `case NET_MSG_GCTRL_CONFRONT_END2_FLD`
- [L6523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6523) **case_statement** `case NET_MSG_GCTRL_NPC_ITEM_TRADE`
- [L6525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6525) **case_statement** `case NET_MSG_GCTRL_REQ_GESTURE`
- [L6527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6527) **case_statement** `case NET_MSG_GCTRL_REQ_QUEST_START`
- [L6528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6528) **case_statement** `case NET_MSG_GCTRL_QUEST_PROG_NPCTALK`
- [L6529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6529) **case_statement** `case NET_MSG_GCTRL_QUEST_PROG_GIVEUP`
- [L6530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6530) **case_statement** `case NET_MSG_GCTRL_QUEST_PROG_READ`
- [L6531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6531) **case_statement** `case NET_MSG_GCTRL_REQ_QUEST_COMPLETE`
- [L6533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6533) **case_statement** `case NET_MSG_GCTRL_PMARKET_TITLE`
- [L6534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6534) **case_statement** `case NET_MSG_GCTRL_PMARKET_REGITEM`
- [L6535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6535) **case_statement** `case NET_MSG_GCTRL_PMARKET_DISITEM`
- [L6536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6536) **case_statement** `case NET_MSG_GCTRL_PMARKET_OPEN`
- [L6537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6537) **case_statement** `case NET_MSG_GCTRL_PMARKET_CLOSE`
- [L6538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6538) **case_statement** `case NET_MSG_GCTRL_PMARKET_ITEM_INFO`
- [L6539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6539) **case_statement** `case NET_MSG_GCTRL_PMARKET_BUY`
- [L6541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6541) **case_statement** `case NET_MSG_GCTRL_CLUB_NEW`
- [L6542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6542) **case_statement** `case NET_MSG_GCTRL_CLUB_RANK`
- [L6543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6543) **case_statement** `case NET_MSG_GCTRL_CLUB_NEW_2FLD`
- [L6544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6544) **case_statement** `case NET_MSG_GCTRL_CLUB_MEMBER_REQ`
- [L6545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6545) **case_statement** `case NET_MSG_GCTRL_CLUB_MEMBER_REQ_ANS`
- [L6546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6546) **case_statement** `case NET_MSG_GCTRL_CLUB_MEMBER_NICK`
- [L6548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6548) **case_statement** `case NET_MSG_GCTRL_CLUB_CD_CERTIFY`
- [L6549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6549) **case_statement** `case NET_MSG_GCTRL_CLUB_GETSTORAGE`
- [L6550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6550) **case_statement** `case NET_MSG_GCTRL_CLUB_STORAGE_TO_HOLD`
- [L6551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6551) **case_statement** `case NET_MSG_GCTRL_CLUB_STORAGE_EX_HOLD`
- [L6552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6552) **case_statement** `case NET_MSG_GCTRL_CLUB_HOLD_TO_STORAGE`
- [L6553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6553) **case_statement** `case NET_MSG_GCTRL_CLUB_STORAGE_SPLIT`
- [L6554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6554) **case_statement** `case NET_MSG_GCTRL_CLUB_STORAGE_SAVE_MONEY`
- [L6555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6555) **case_statement** `case NET_MSG_GCTRL_CLUB_STORAGE_DRAW_MONEY`
- [L6557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6557) **case_statement** `case NET_MSG_GCTRL_CLUB_INCOME_RENEW`
- [L6559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6559) **case_statement** `case NET_MSG_REBUILD_RESULT`
- [L6560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6560) **case_statement** `case NET_MSG_GCTRL_GARBAGE_RESULT`
- [L6561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6561) **case_statement** `case NET_MSG_REBUILD_MOVE_ITEM`
- [L6562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6562) **case_statement** `case NET_MSG_REBUILD_MOVE_SEAL`
- [L6563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6563) **case_statement** `case NET_MSG_REBUILD_INPUT_MONEY`
- [L6565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6565) **case_statement** `case NET_MSG_SMS_PHONE_NUMBER`
- [L6566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6566) **case_statement** `case NET_MSG_SMS_PHONE_NUMBER_FROM_DB`
- [L6567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6567) **case_statement** `case NET_MSG_SMS_SEND`
- [L6568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6568) **case_statement** `case NET_MSG_SMS_SEND_FROM_DB`
- [L6570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6570) **case_statement** `case NET_MSG_MGAME_ODDEVEN`
- [L6574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6574) **case_statement** `case NET_MSG_PET_GETRIGHTOFITEM_A`
- [L6575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6575) **case_statement** `case NET_MSG_PET_GETRIGHTOFITEM_B`
- [L6577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6577) **case_statement** `case NET_MSG_PET_REQ_GIVEFOOD`
- [L6578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6578) **case_statement** `case NET_MSG_PET_REQ_GETFULL_FROMDB_FB`
- [L6579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6579) **case_statement** `case NET_MSG_PET_REQ_PETREVIVEINFO`
- [L6582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6582) **case_statement** `case NET_MSG_PET_REQ_ENABLE_DUAL_SKILL`
- [L6585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6585) **case_statement** `case NET_MSG_VEHICLE_REQ_SLOT_EX_HOLD`
- [L6586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6586) **case_statement** `case NET_MSG_VEHICLE_REQ_HOLD_TO_SLOT`
- [L6587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6587) **case_statement** `case NET_MSG_VEHICLE_REQ_SLOT_TO_HOLD`
- [L6588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6588) **case_statement** `case NET_MSG_VEHICLE_REMOVE_SLOTITEM`
- [L6589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6589) **case_statement** `case NET_MSG_VEHICLE_REQ_GIVE_BATTERY`
- [L6590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6590) **case_statement** `case NET_MSG_VEHICLE_REQ_GET_BATTERY_FROMDB_FB`
- [L6592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6592) **case_statement** `case NET_MSG_GCTRL_ITEMSHOPOPEN`
- [L6594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6594) **case_statement** `case NET_MSG_REQ_ATTEND_REWARD_FLD`
- [L6595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6595) **case_statement** `case NET_MSG_GCTRL_INVEN_ITEM_MIX`
- [L6596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6596) **case_statement** `case NET_MSG_REQ_GATHERING`
- [L6597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6597) **case_statement** `case NET_MSG_REQ_GATHERING_CANCEL`
- [L6600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6600) **case_statement** `case NET_MSG_GCTRL_INVEN_CONSUME_FOOD`
- [L6601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6601) **case_statement** `case NET_MSG_GCTRL_INVEN_UNLOCK_FOOD`
- [L6604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6604) **case_statement** `case NET_MSG_GCTRL_PING_PACKET`
- [L6607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6607) **case_statement** `case NET_MSG_GCTRL_REQ_INVEN_TO_WEAR`
- [L6608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6608) **case_statement** `case NET_MSG_GCTRL_REQ_WEAR_TO_INVEN`
- [L6611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6611) **case_statement** `case NET_MSG_GCTRL_NPCSHOP_PURCHASE_MONEY`
- [L6614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6614) **case_statement** `case NET_MSG_VEHICLE_REQ_ENABLE_BOOSTER`
- [L6615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6615) **case_statement** `case NET_MSG_GCTRL_REQ_VEHICLE_BOOSTER`
- [L6618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6618) **case_statement** `case NET_MSG_GCTRL_NPC_ITEM_EXCHANGE_TRADE`
- [L6621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6621) **case_statement** `case NET_MSG_GCTRL_ITEM_COMPOUND_START`
- [L6624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6624) **case_statement** `case NET_MSG_GCTRL_CHARACTER_BADGE_CHANGE`
- [L6627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6627) **case_statement** `case NET_MSG_GCTRL_REQ_CHARINFO`
- [L6630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6630) **case_statement** `case NET_MSG_VEHICLE_REQ_CHANGE_COLOR`
- [L6633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6633) **case_statement** `case NET_MSG_GCTRL_INVEN_RANDOM_OPTION_CHANGE`
- [L6636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6636) **case_statement** `case NET_MSG_GCTRL_INVEN_NONDROP_CARD`
- [L6639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6639) **case_statement** `case NET_MSG_GCTRL_REGIONAL_CHAT_PAY`
- [L6642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6642) **case_statement** `case NET_MSG_GCTRL_INVEN_SCALE_CHANGE`
- [L6645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6645) **case_statement** `case NET_MSG_GCTRL_INVEN_ITEMCOLOR_CHANGE`
- [L6648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6648) **case_statement** `case NET_MSG_GCTRL_INVEN_WRAP`
- [L6649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6649) **case_statement** `case NET_MSG_GCTRL_INVEN_UNWRAP`
- [L6652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6652) **case_statement** `case NET_MSG_GCTRL_INVEN_CHANGE_SCHOOL`
- [L6655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6655) **case_statement** `case NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_ENABLE`
- [L6656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6656) **case_statement** `case NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_ENABLE_FROM_DB`
- [L6657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6657) **case_statement** `case NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_INPUT`
- [L6658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6658) **case_statement** `case NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_INPUT_FROM_DB`
- [L6659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6659) **case_statement** `case NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER`
- [L6660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6660) **case_statement** `case NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER_FROM_DB`
- [L6661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6661) **case_statement** `case NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE`
- [L6662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6662) **case_statement** `case NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE_FROM_DB`
- [L6663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6663) **case_statement** `case NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE`
- [L6664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6664) **case_statement** `case NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE_FROM_DB`
- [L6667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6667) **case_statement** `case NET_MSG_GCTRL_INVEN_ITEM_TRANSFER`
- [L6670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6670) **case_statement** `case NET_MSG_VEHICLE_REQ_CHANGE_CAR_COLOR`
- [L6673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6673) **case_statement** `case NET_MSG_ALLVEHICLE_REQ_ENABLE_BOOSTER`
- [L6674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6674) **case_statement** `case NET_MSG_HP_CHECK`
- [L6676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6676) **case_statement** `case NET_MSG_GCTRL_HS_CALLBACK`
- [L6677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6677) **case_statement** `case NET_MSG_GCTRL_HS_HEARTBEAT`
- [L6679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6679) **binary_expression** `dwGaeaID == GAEAID_NULL`
- [L6679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6679) **if_statement** `if ( dwGaeaID == GAEAID_NULL )`
- [L6679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6679) **return_statement** `return E_FAIL;`
- [L6681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6681) **call_expression** `GetChar ( dwGaeaID )`
- [L6681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6681) **init_declarator** `pChar = GetChar ( dwGaeaID )`
- [L6682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6682) **if_statement** `if ( !pChar )`
- [L6682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6682) **return_statement** `return S_FALSE;`
- [L6682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6682) **unary_expression** `!pChar`
- [L6683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6683) **call_expression** `pChar->MsgProcess ( nmg )`
- [L6685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6685) **break_statement** `break;`
- [L6687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6687) **case_statement** `case NET_MSG_GCTRL_NPC_RECALL`
- [L6688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6688) **call_expression** `RequestNpcRecall( dwClientID, dwGaeaID, (GLMSG::SNET_INVEN_NPC_RECALL*) nmg )`
- [L6688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6688) **cast_expression** `(GLMSG::SNET_INVEN_NPC_RECALL*) nmg`
- [L6689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6689) **break_statement** `break;`
- [L6691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6691) **case_statement** `case NET_MSG_GCTRL_NPC_COMMISSION_FB`
- [L6692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6692) **call_expression** `RequestNpcCommission( (GLMSG::SNET_INVEN_NPC_COMMISSION_FB*) nmg )`
- [L6692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6692) **cast_expression** `(GLMSG::SNET_INVEN_NPC_COMMISSION_FB*) nmg`
- [L6693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6693) **break_statement** `break;`
- [L6695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6695) **case_statement** `case NET_MSG_MARKET_CHECKTIME`
- [L6696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6696) **call_expression** `CheckMarketState( dwClientID, dwGaeaID, (GLMSG::SNETPC_MARKETCHECK*) nmg )`
- [L6696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6696) **cast_expression** `(GLMSG::SNETPC_MARKETCHECK*) nmg`
- [L6697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6697) **break_statement** `break;`
- [L6699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6699) **case_statement** `case NET_MSG_GCTRL_CHARGED_ITEM2_INVEN`
- [L6700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6700) **call_expression** `RequestChargedItem2Inven ( dwClientID, dwGaeaID, (GLMSG::SNET_CHARGED_ITEM2_INVEN*) nmg )`
- [L6700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6700) **cast_expression** `(GLMSG::SNET_CHARGED_ITEM2_INVEN*) nmg`
- [L6701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6701) **break_statement** `break;`
- [L6703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6703) **case_statement** `case NET_MSG_GCTRL_CONFRONTSPTY_EXP_FLD`
- [L6704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6704) **call_expression** `RequestConftSPtyExp ( (GLMSG::SNET_CONFT_SPTY_EXP_FLD*) nmg )`
- [L6704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6704) **cast_expression** `(GLMSG::SNET_CONFT_SPTY_EXP_FLD*) nmg`
- [L6705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6705) **break_statement** `break;`
- [L6707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6707) **case_statement** `case NET_MSG_GCTRL_REQ_GATEOUT_REQ`
- [L6708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6708) **call_expression** `RequestGateOutReq ( dwClientID, dwGaeaID, (GLMSG::SNETREQ_GATEOUT_REQ *) nmg )`
- [L6708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6708) **cast_expression** `(GLMSG::SNETREQ_GATEOUT_REQ *) nmg`
- [L6709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6709) **break_statement** `break;`
- [L6711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6711) **case_statement** `case NET_MSG_GCTRL_CREATE_INSTANT_MAP_REQ`
- [L6712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6712) **call_expression** `RequestCreateInstantMapReq ( dwClientID, dwGaeaID, (GLMSG::SNETREQ_CREATE_INSTANT_MAP_REQ *) nmg )`
- [L6712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6712) **cast_expression** `(GLMSG::SNETREQ_CREATE_INSTANT_MAP_REQ *) nmg`
- [L6713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6713) **break_statement** `break;`
- [L6715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6715) **case_statement** `case NET_MSG_GCTRL_FIELDSVR_OUT`
- [L6716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6716) **binary_expression** `dwGaeaID == GAEAID_NULL`
- [L6716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6716) **if_statement** `if ( dwGaeaID == GAEAID_NULL )`
- [L6716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6716) **return_statement** `return E_FAIL;`
- [L6717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6717) **call_expression** `RequestFieldSvrOut ( dwClientID, dwGaeaID, (GLMSG::SNETPC_FIELDSVR_OUT *) nmg )`
- [L6717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6717) **cast_expression** `(GLMSG::SNETPC_FIELDSVR_OUT *) nmg`
- [L6718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6718) **break_statement** `break;`
- [L6720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6720) **case_statement** `case NET_MSG_GCTRL_REBIRTH_OUT`
- [L6721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6721) **binary_expression** `dwGaeaID == GAEAID_NULL`
- [L6721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6721) **if_statement** `if ( dwGaeaID == GAEAID_NULL )`
- [L6721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6721) **return_statement** `return E_FAIL;`
- [L6722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6722) **call_expression** `RequestReBirthOut ( dwClientID, dwGaeaID, (GLMSG::SNETPC_REBIRTH_OUT *) nmg )`
- [L6722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6722) **cast_expression** `(GLMSG::SNETPC_REBIRTH_OUT *) nmg`
- [L6723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6723) **break_statement** `break;`
- [L6725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6725) **case_statement** `case NET_MSG_GCTRL_REQ_GATEOUT`
- [L6726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6726) **call_expression** `RequestMoveMapPC ( dwClientID, dwGaeaID, (GLMSG::SNETREQ_GATEOUT *) nmg )`
- [L6726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6726) **cast_expression** `(GLMSG::SNETREQ_GATEOUT *) nmg`
- [L6727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6727) **break_statement** `break;`
- [L6729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6729) **case_statement** `case NET_MSG_GCTRL_CREATE_INSTANT_MAP_FLD`
- [L6730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6730) **call_expression** `RequestCreateInstantMap ( dwClientID, dwGaeaID, (GLMSG::SNETREQ_CREATE_INSTANT_MAP_FLD *) nmg )`
- [L6730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6730) **cast_expression** `(GLMSG::SNETREQ_CREATE_INSTANT_MAP_FLD *) nmg`
- [L6731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6731) **break_statement** `break;`
- [L6733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6733) **case_statement** `case NET_MSG_GCTRL_REQ_LANDIN`
- [L6734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6734) **binary_expression** `dwGaeaID == GAEAID_NULL`
- [L6734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6734) **if_statement** `if ( dwGaeaID == GAEAID_NULL )`
- [L6734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6734) **return_statement** `return E_FAIL;`
- [L6735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6735) **call_expression** `RequestLandIn ( dwClientID, dwGaeaID, (GLMSG::SNETREQ_LANDIN *) nmg )`
- [L6735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6735) **cast_expression** `(GLMSG::SNETREQ_LANDIN *) nmg`
- [L6736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6736) **break_statement** `break;`
- [L6738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6738) **case_statement** `case NET_MSG_GCTRL_PASSENGER`
- [L6739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6739) **binary_expression** `dwGaeaID == GAEAID_NULL`
- [L6739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6739) **if_statement** `if ( dwGaeaID == GAEAID_NULL )`
- [L6739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6739) **return_statement** `return E_FAIL;`
- [L6740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6740) **call_expression** `RequestPassenger ( dwClientID, dwGaeaID, (GLMSG::SNET_PASSENGER *) nmg )`
- [L6740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6740) **cast_expression** `(GLMSG::SNET_PASSENGER *) nmg`
- [L6741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6741) **break_statement** `break;`
- [L6742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6742) **case_statement** `case NET_MSG_GCTRL_PASSENGER_TAR_ANS`
- [L6743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6743) **binary_expression** `dwGaeaID == GAEAID_NULL`
- [L6743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6743) **if_statement** `if ( dwGaeaID == GAEAID_NULL )`
- [L6743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6743) **return_statement** `return E_FAIL;`
- [L6744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6744) **call_expression** `RequestPassengerTarAns ( dwClientID, dwGaeaID, (GLMSG::SNET_PASSENGER_TAR_ANS *) nmg )`
- [L6744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L6744) **cast_expression** `(GLMSG::SNET_PASSENGER_TAR_ANS *) nmg`
