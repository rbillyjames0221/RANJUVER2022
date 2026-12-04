# RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp — part 2

[Back to file index](GLGaeaClient.cpp.md)

- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L898) **call_expression** `MapsList.end()`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L898) **if_statement** `if( iter == MapsList.end() )`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L898) **return_statement** `return E_FAIL;`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L900) **init_declarator** `*pMapNode = &(*iter).second`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L902) **call_expression** `NLOADINGTHREAD::StartThreadLOAD( &m_pd3dDevice, m_hWnd, m_szAppPath, pMapNode->strLoadingImageName.c_str(), pMapNode->strMapName.c_str(), TRUE )`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L902) **call_expression** `pMapNode->strLoadingImageName.c_str()`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L902) **call_expression** `pMapNode->strMapName.c_str()`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L903) **call_expression** `NLOADINGTHREAD::WaitThread()`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L905) **call_expression** `LOADINGSTEP::SETSTEP ( 1 )`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L907) **call_expression** `m_pLandMClient->ClearDropObj ()`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L909) **call_expression** `LOADINGSTEP::SETSTEP ( 4 )`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L912) **binary_expression** `pNetMsg->sMAPID != m_pLandMClient->GetMapID()`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L912) **call_expression** `m_pLandMClient->GetMapID()`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L912) **if_statement** `if ( pNetMsg->sMAPID != m_pLandMClient->GetMapID() )`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L915) **call_expression** `m_Character.InitAllSkillFact ()`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L916) **call_expression** `m_Character.DISABLEALLLANDEFF()`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L918) **assignment_expression** `hr = MoveActiveMap ( pNetMsg->sMAPID, pNetMsg->vPOS )`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L918) **call_expression** `MoveActiveMap ( pNetMsg->sMAPID, pNetMsg->vPOS )`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L919) **call_expression** `SUCCEEDED(hr)`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L919) **if_statement** `if ( SUCCEEDED(hr) )`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L921) **call_expression** `LOADINGSTEP::SETSTEP ( 7 )`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L922) **call_expression** `m_Character.MoveActiveMap ( m_pLandMClient->GetLandMan()->GetNaviMesh(), pNetMsg->vPOS )`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L922) **call_expression** `m_pLandMClient->GetLandMan()`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L922) **call_expression** `m_pLandMClient->GetLandMan()->GetNaviMesh()`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L927) **call_expression** `LOADINGSTEP::SETSTEP ( 7 )`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L928) **call_expression** `m_Character.SetPosition ( pNetMsg->vPOS )`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L929) **call_expression** `m_Character.DoActWait ()`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L932) **call_expression** `LOADINGSTEP::SETSTEP ( 9 )`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L935) **call_expression** `CInnerInterface::GetInstance()`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L935) **call_expression** `CInnerInterface::GetInstance().DisableMinimapTarget()`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L937) **call_expression** `LOADINGSTEP::SETSTEP ( 11 )`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L938) **call_expression** `NLOADINGTHREAD::EndThread()`
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L940) **call_expression** `m_pd3dDevice->SetTextureStageState( 0, D3DTSS_COLOROP, dwOldMod )`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L941) **call_expression** `m_pd3dDevice->SetTextureStageState( 0, D3DTSS_COLORARG1, dwColorArg1 )`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L943) **return_statement** `return S_OK;`


### GLGaeaClient::TeleportFB — [L946–1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L946-L1058)

`HRESULT GLGaeaClient::TeleportFB ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L948) **init_declarator** `hr=S_OK`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L950) **cast_expression** `(GLMSG::SNETPC_REQ_TELEPORT_FB *) nmg`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L950) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_TELEPORT_FB *) nmg`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L951) **binary_expression** `pNetMsg->emFB!=EMREQ_TELEPORT_FB_OK`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L951) **if_statement** `if ( pNetMsg->emFB!=EMREQ_TELEPORT_FB_OK )`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L953) **switch_statement** `switch ( pNetMsg->emFB )`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L955) **case_statement** `case EMREQ_TELEPORT_FB_FAIL`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L956) **call_expression** `CInnerInterface::GetInstance()`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L956) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L956) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L957) **return_statement** `return S_OK;`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L959) **case_statement** `case EMREQ_TELEPORT_FB_ITEM`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L960) **call_expression** `CInnerInterface::GetInstance()`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L960) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L960) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L961) **return_statement** `return S_OK;`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L963) **case_statement** `case EMREQ_TELEPORT_FB_CONDITION`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L964) **call_expression** `CInnerInterface::GetInstance()`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L964) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L964) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L965) **return_statement** `return S_OK;`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L967) **case_statement** `case EMREQ_TELEPORT_FB_JOINCON`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L968) **call_expression** `CInnerInterface::GetInstance()`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L968) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L968) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L969) **return_statement** `return S_OK;`
- [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L971) **case_statement** `case EMREQ_TELEPORT_FB_IMMOVABLE`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L972) **call_expression** `CInnerInterface::GetInstance()`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L972) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L972) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L973) **return_statement** `return S_OK;`
- [L978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L978) **call_expression** `m_Pet.IsVALID()`
- [L978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L978) **if_statement** `if ( m_Pet.IsVALID() )`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L980) **call_expression** `m_Pet.DeleteDeviceObjects ()`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L981) **assignment_expression** `m_Character.m_bIsPetActive = TRUE`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L990) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L990) **for_statement** `for( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L990) **init_declarator** `i=0`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L990) **update_expression** `++i`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L992) **call_expression** `m_Summon[i].IsVALID()`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L992) **if_statement** `if ( m_Summon[i].IsVALID() )`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L993) **call_expression** `m_Summon[i].DeleteDeviceObjects()`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L996) **if_statement** `if ( m_Character.m_bVehicle )`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L998) **call_expression** `m_Character.ReqSetVehicle( false )`
- [L999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L999) **call_expression** `m_Character.SetVehicle ( false )`
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1000) **assignment_expression** `m_Character.m_bIsVehicleActive = TRUE`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1003) **init_declarator** `dwColorArg1(NULL)`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1003) **init_declarator** `dwOldMod(NULL)`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1004) **call_expression** `m_pd3dDevice->GetTextureStageState( 0, D3DTSS_COLORARG1, &dwColorArg1 )`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1005) **call_expression** `m_pd3dDevice->SetTextureStageState( 0, D3DTSS_COLORARG1, D3DTA_TEXTURE )`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1007) **call_expression** `m_pd3dDevice->GetTextureStageState( 0, D3DTSS_COLOROP, &dwOldMod )`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1008) **call_expression** `m_pd3dDevice->SetTextureStageState( 0, D3DTSS_COLOROP, D3DTOP_SELECTARG1 )`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1010) **call_expression** `GetMapList()`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1010) **init_declarator** `MapsList = GetMapList()`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1011) **call_expression** `MapsList.find( pNetMsg->sMAPID.dwID )`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1011) **init_declarator** `iter = MapsList.find( pNetMsg->sMAPID.dwID )`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1012) **binary_expression** `iter == MapsList.end()`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1012) **call_expression** `MapsList.end()`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1012) **if_statement** `if( iter == MapsList.end() )`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1012) **return_statement** `return E_FAIL;`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1014) **init_declarator** `*pMapNode = &(*iter).second`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1016) **call_expression** `NLOADINGTHREAD::StartThreadLOAD( &m_pd3dDevice, m_hWnd, m_szAppPath, pMapNode->strLoadingImageName.c_str(), pMapNode->strMapName.c_str(), TRUE )`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1016) **call_expression** `pMapNode->strLoadingImageName.c_str()`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1016) **call_expression** `pMapNode->strMapName.c_str()`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1017) **call_expression** `NLOADINGTHREAD::WaitThread()`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1019) **call_expression** `LOADINGSTEP::SETSTEP ( 1 )`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1021) **call_expression** `m_pLandMClient->ClearDropObj ()`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1023) **call_expression** `LOADINGSTEP::SETSTEP ( 4 )`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1026) **binary_expression** `pNetMsg->sMAPID != m_pLandMClient->GetMapID()`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1026) **call_expression** `m_pLandMClient->GetMapID()`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1026) **if_statement** `if ( pNetMsg->sMAPID != m_pLandMClient->GetMapID() )`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1029) **call_expression** `m_Character.InitAllSkillFact ()`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1030) **call_expression** `m_Character.DISABLEALLLANDEFF()`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1032) **assignment_expression** `hr = MoveActiveMap ( pNetMsg->sMAPID, pNetMsg->vPOS )`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1032) **call_expression** `MoveActiveMap ( pNetMsg->sMAPID, pNetMsg->vPOS )`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1033) **call_expression** `SUCCEEDED(hr)`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1033) **if_statement** `if ( SUCCEEDED(hr) )`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1035) **call_expression** `LOADINGSTEP::SETSTEP ( 7 )`
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1036) **call_expression** `m_Character.MoveActiveMap ( m_pLandMClient->GetLandMan()->GetNaviMesh(), pNetMsg->vPOS )`
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1036) **call_expression** `m_pLandMClient->GetLandMan()`
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1036) **call_expression** `m_pLandMClient->GetLandMan()->GetNaviMesh()`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1041) **call_expression** `LOADINGSTEP::SETSTEP ( 7 )`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1042) **call_expression** `m_Character.SetPosition ( pNetMsg->vPOS )`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1043) **call_expression** `m_Character.DoActWait ()`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1046) **call_expression** `LOADINGSTEP::SETSTEP ( 9 )`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1049) **call_expression** `CInnerInterface::GetInstance()`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1049) **call_expression** `CInnerInterface::GetInstance().DisableMinimapTarget()`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1051) **call_expression** `LOADINGSTEP::SETSTEP ( 11 )`
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1052) **call_expression** `NLOADINGTHREAD::EndThread()`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1054) **call_expression** `m_pd3dDevice->SetTextureStageState( 0, D3DTSS_COLOROP, dwOldMod )`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1055) **call_expression** `m_pd3dDevice->SetTextureStageState( 0, D3DTSS_COLORARG1, dwColorArg1 )`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1057) **return_statement** `return S_OK;`


### GLGaeaClient::ReqBusFB — [L1060–1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1060-L1080)

`HRESULT GLGaeaClient::ReqBusFB ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1062) **cast_expression** `(GLMSG::SNETPC_REQ_BUS_FB *) nmg`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1062) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_BUS_FB *) nmg`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1063) **switch_statement** `switch ( pNetMsg->emFB )`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1065) **case_statement** `case EMBUS_TAKE_FAIL`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1066) **call_expression** `CInnerInterface::GetInstance()`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1066) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1066) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1067) **break_statement** `break;`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1068) **case_statement** `case EMBUS_TAKE_OK`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1069) **call_expression** `CInnerInterface::GetInstance()`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1069) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::PALEGREEN, ID2GAMEINTEXT("<string>") )`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1069) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1070) **break_statement** `break;`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1071) **case_statement** `case EMBUS_TAKE_TICKET`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1072) **call_expression** `CInnerInterface::GetInstance()`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1072) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1072) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1073) **break_statement** `break;`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1074) **case_statement** `case EMBUS_TAKE_CONDITION`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1075) **call_expression** `CInnerInterface::GetInstance()`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1075) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1075) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1076) **break_statement** `break;`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1079) **return_statement** `return S_OK;`


### GLGaeaClient::ReqTaxiFB — [L1082–1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1082-L1115)

`HRESULT GLGaeaClient::ReqTaxiFB ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1084) **cast_expression** `(GLMSG::SNETPC_REQ_TAXI_FB *) nmg`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1084) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_TAXI_FB *) nmg`
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1085) **switch_statement** `switch ( pNetMsg->emFB )`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1087) **case_statement** `case EMTAXI_TAKE_FAIL`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1088) **call_expression** `CInnerInterface::GetInstance()`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1088) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1088) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1089) **break_statement** `break;`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1090) **case_statement** `case EMTAXI_TAKE_OK`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1091) **call_expression** `CInnerInterface::GetInstance()`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1091) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::PALEGREEN, ID2GAMEINTEXT("<string>") )`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1091) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1092) **break_statement** `break;`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1093) **case_statement** `case EMTAXI_TAKE_TICKET`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1094) **call_expression** `CInnerInterface::GetInstance()`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1094) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1094) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1095) **break_statement** `break;`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1096) **case_statement** `case EMTAXI_TAKE_MONEY`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1097) **call_expression** `CInnerInterface::GetInstance()`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1097) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1097) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1098) **break_statement** `break;`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1099) **case_statement** `case EMTAXI_TAKE_CONDITION`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1100) **call_expression** `CInnerInterface::GetInstance()`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1100) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1100) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1101) **break_statement** `break;`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1102) **case_statement** `case EMTAXI_TAKE_MAPFAIL`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1103) **call_expression** `CInnerInterface::GetInstance()`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1103) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1103) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1104) **break_statement** `break;`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1105) **case_statement** `case EMTAXI_TAKE_STATIONFAIL`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1106) **call_expression** `CInnerInterface::GetInstance()`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1106) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1106) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1107) **break_statement** `break;`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1108) **case_statement** `case EMTAXI_TAKE_NPCFAIL`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1109) **call_expression** `CInnerInterface::GetInstance()`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1109) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1109) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1110) **break_statement** `break;`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1113) **return_statement** `return S_OK;`


### GLGaeaClient::DropOutCrow — [L1117–1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1117-L1163)

`HRESULT GLGaeaClient::DropOutCrow ( NET_MSG_GENERIC *nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1119) **if_statement** `if ( !m_pLandMClient )`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1119) **return_statement** `return E_FAIL;`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1119) **unary_expression** `!m_pLandMClient`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1120) **cast_expression** `(GLMSG::SNETDROP_OUT *) nmg`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1120) **init_declarator** `*pNetMsg = (GLMSG::SNETDROP_OUT *) nmg`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1124) **call_expression** `pNetMsg->GETAMOUNT()`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1124) **init_declarator** `cNUM = pNetMsg->GETAMOUNT()`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1125) **binary_expression** `i<cNUM`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1125) **for_statement** `for ( BYTE i=0; i<cNUM; ++i )`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1125) **init_declarator** `i=0`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1125) **update_expression** `++i`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1127) **call_expression** `pNetMsg->POP_CROW( sTARID )`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1127) **init_declarator** `bOK = pNetMsg->POP_CROW( sTARID )`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1128) **if_statement** `if ( !bOK )`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1128) **return_statement** `return E_FAIL;`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1128) **unary_expression** `!bOK`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1130) **switch_statement** `switch ( sTARID.wCrow )`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1132) **case_statement** `case CROW_PC`
- [L1133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1133) **call_expression** `m_pLandMClient->DropOutChar ( sTARID.wID )`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1134) **break_statement** `break;`
- [L1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1136) **case_statement** `case CROW_NPC`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1137) **case_statement** `case CROW_MOB`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1138) **call_expression** `m_pLandMClient->DropOutCrow ( sTARID.wID )`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1139) **break_statement** `break;`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1140) **case_statement** `case CROW_MATERIAL`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1141) **call_expression** `m_pLandMClient->DropOutMaterial ( sTARID.wID )`
- [L1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1142) **break_statement** `break;`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1144) **case_statement** `case CROW_ITEM`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1145) **call_expression** `m_pLandMClient->DropOutItem ( sTARID.wID )`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1146) **break_statement** `break;`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1148) **case_statement** `case CROW_MONEY`
- [L1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1149) **call_expression** `m_pLandMClient->DropOutMoney ( sTARID.wID )`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1150) **break_statement** `break;`
- [L1152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1152) **case_statement** `case CROW_PET`
- [L1153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1153) **call_expression** `m_pLandMClient->DropOutPet ( sTARID.wID )`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1154) **break_statement** `break;`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1156) **case_statement** `case CROW_SUMMON`
- [L1157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1157) **call_expression** `m_pLandMClient->DropOutSummon ( sTARID.wID )`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1158) **break_statement** `break;`
- [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1162) **return_statement** `return S_OK;`


### GLGaeaClient::IsVisibleCV — [L1165–1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1165-L1199)

`BOOL GLGaeaClient::IsVisibleCV ( const STARGETID & sTargetID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1167) **if_statement** `if ( !m_pLandMClient )`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1167) **return_statement** `return FALSE;`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1167) **unary_expression** `!m_pLandMClient`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1169) **binary_expression** `sTargetID.dwID == EMTARGET_NULL`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1169) **if_statement** `if ( sTargetID.dwID == EMTARGET_NULL )`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1169) **return_statement** `return FALSE;`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1171) **binary_expression** `sTargetID.emCrow == CROW_PC`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1171) **if_statement** `if ( sTargetID.emCrow == CROW_PC )`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1173) **call_expression** `m_pLandMClient->GetChar ( sTargetID.dwID )`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1173) **init_declarator** `pChar = m_pLandMClient->GetChar ( sTargetID.dwID )`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1174) **call_expression** `pChar->IsCollisionVolume()`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1174) **if_statement** `if ( pChar )`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1174) **return_statement** `return pChar->IsCollisionVolume();`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1176) **binary_expression** `GLGaeaClient::GetInstance().GetCharacter()->m_dwGaeaID == sTargetID.dwID`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1176) **call_expression** `GLGaeaClient::GetInstance()`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1176) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1176) **if_statement** `if ( GLGaeaClient::GetInstance().GetCharacter()->m_dwGaeaID == sTargetID.dwID )`
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1177) **return_statement** `return TRUE;`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1179) **binary_expression** `sTargetID.emCrow == CROW_MOB`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1179) **binary_expression** `sTargetID.emCrow == CROW_NPC`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1179) **binary_expression** `sTargetID.emCrow == CROW_NPC \|\| sTargetID.emCrow == CROW_MOB`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1179) **if_statement** `if ( sTargetID.emCrow == CROW_NPC \|\| sTargetID.emCrow == CROW_MOB )`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1181) **call_expression** `m_pLandMClient->GetCrow ( sTargetID.dwID )`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1181) **init_declarator** `pCrow = m_pLandMClient->GetCrow ( sTargetID.dwID )`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1182) **call_expression** `pCrow->IsCollisionVolume()`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1182) **if_statement** `if ( pCrow )`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1182) **return_statement** `return pCrow->IsCollisionVolume();`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1184) **binary_expression** `sTargetID.emCrow == CROW_MATERIAL`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1184) **if_statement** `if ( sTargetID.emCrow == CROW_MATERIAL )`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1186) **call_expression** `m_pLandMClient->GetMaterial ( sTargetID.dwID )`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1186) **init_declarator** `pMaterial = m_pLandMClient->GetMaterial ( sTargetID.dwID )`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1187) **call_expression** `pMaterial->IsCollisionVolume()`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1187) **if_statement** `if ( pMaterial )`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1187) **return_statement** `return pMaterial->IsCollisionVolume();`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1189) **binary_expression** `sTargetID.emCrow == CROW_SUMMON`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1189) **if_statement** `if ( sTargetID.emCrow == CROW_SUMMON )`
- [L1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1191) **call_expression** `m_pLandMClient->GetSummon ( sTargetID.dwID )`
- [L1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1191) **init_declarator** `pSummon = m_pLandMClient->GetSummon ( sTargetID.dwID )`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1192) **call_expression** `pSummon->IsCollisionVolume()`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1192) **if_statement** `if ( pSummon )`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1192) **return_statement** `return pSummon->IsCollisionVolume();`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1196) **binary_expression** `0&&"<string>"`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1196) **call_expression** `GASSERT(0&&"<string>" )`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1198) **return_statement** `return FALSE;`


### GLGaeaClient::GetChar — [L1201–1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1201-L1206)

`PGLCHARCLIENT GLGaeaClient::GetChar ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1203) **if_statement** `if ( !m_pLandMClient )`
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1203) **return_statement** `return NULL;`
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1203) **unary_expression** `!m_pLandMClient`
- [L1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1205) **call_expression** `m_pLandMClient->GetChar ( dwID )`
- [L1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1205) **return_statement** `return m_pLandMClient->GetChar ( dwID );`


### GLGaeaClient::GetSummon — [L1208–1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1208-L1213)

`PGLANYSUMMON GLGaeaClient::GetSummon ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1210) **if_statement** `if ( !m_pLandMClient )`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1210) **return_statement** `return NULL;`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1210) **unary_expression** `!m_pLandMClient`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1212) **call_expression** `m_pLandMClient->GetSummon ( dwID )`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1212) **return_statement** `return m_pLandMClient->GetSummon ( dwID );`


### GLGaeaClient::ValidCheckTarget — [L1215–1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1215-L1255)

`BOOL GLGaeaClient::ValidCheckTarget ( const STARGETID & sTargetID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1217) **if_statement** `if ( !m_pLandMClient )`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1217) **return_statement** `return FALSE;`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1217) **unary_expression** `!m_pLandMClient`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1219) **binary_expression** `sTargetID.dwID == EMTARGET_NULL`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1219) **if_statement** `if ( sTargetID.dwID == EMTARGET_NULL )`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1219) **return_statement** `return FALSE;`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1221) **binary_expression** `sTargetID.emCrow == CROW_PC`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1221) **if_statement** `if ( sTargetID.emCrow == CROW_PC )`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1223) **call_expression** `m_pLandMClient->GetChar ( sTargetID.dwID )`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1223) **init_declarator** `pChar = m_pLandMClient->GetChar ( sTargetID.dwID )`
- [L1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1224) **if_statement** `if ( pChar )`
- [L1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1224) **return_statement** `return TRUE;`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1226) **binary_expression** `GLGaeaClient::GetInstance().GetCharacter()->m_dwGaeaID == sTargetID.dwID`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1226) **call_expression** `GLGaeaClient::GetInstance()`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1226) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1226) **if_statement** `if ( GLGaeaClient::GetInstance().GetCharacter()->m_dwGaeaID == sTargetID.dwID )`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1227) **return_statement** `return TRUE;`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1229) **binary_expression** `sTargetID.emCrow == CROW_MOB`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1229) **binary_expression** `sTargetID.emCrow == CROW_NPC`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1229) **binary_expression** `sTargetID.emCrow == CROW_NPC \|\| sTargetID.emCrow == CROW_MOB`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1229) **if_statement** `if ( sTargetID.emCrow == CROW_NPC \|\| sTargetID.emCrow == CROW_MOB )`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1231) **call_expression** `m_pLandMClient->GetCrow ( sTargetID.dwID )`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1231) **init_declarator** `pCrow = m_pLandMClient->GetCrow ( sTargetID.dwID )`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1232) **if_statement** `if ( pCrow )`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1232) **return_statement** `return TRUE;`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1234) **binary_expression** `sTargetID.emCrow == CROW_MATERIAL`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1234) **if_statement** `if ( sTargetID.emCrow == CROW_MATERIAL )`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1236) **call_expression** `m_pLandMClient->GetMaterial ( sTargetID.dwID )`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1236) **init_declarator** `pMaterial = m_pLandMClient->GetMaterial ( sTargetID.dwID )`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1237) **if_statement** `if ( pMaterial )`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1237) **return_statement** `return TRUE;`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1239) **binary_expression** `sTargetID.emCrow == CROW_SUMMON`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1239) **if_statement** `if ( sTargetID.emCrow == CROW_SUMMON )`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1241) **call_expression** `m_pLandMClient->GetSummon ( sTargetID.dwID )`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1241) **init_declarator** `pSummon = m_pLandMClient->GetSummon ( sTargetID.dwID )`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1242) **if_statement** `if ( pSummon )`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1242) **return_statement** `return TRUE;`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1245) **call_expression** `GetSummonClient( sTargetID.dwID )`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1245) **init_declarator** `* psummon_client = GetSummonClient( sTargetID.dwID )`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1246) **if_statement** `if( psummon_client )`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1246) **return_statement** `return TRUE;`
- [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1252) **binary_expression** `0&&"<string>"`
- [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1252) **call_expression** `GASSERT(0&&"<string>" )`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1254) **return_statement** `return FALSE;`


### GLGaeaClient::GetTargetPos — [L1257–1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1257-L1316)

`D3DXVECTOR3 GLGaeaClient::GetTargetPos ( const STARGETID &sTargetID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1259) **call_expression** `VERROR()`
- [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1259) **if_statement** `if ( !m_pLandMClient )`
- [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1259) **return_statement** `return VERROR();`
- [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1259) **unary_expression** `!m_pLandMClient`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1262) **binary_expression** `sTargetID.emCrow == CROW_PC`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1262) **if_statement** `if ( sTargetID.emCrow == CROW_PC )`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1264) **call_expression** `m_pLandMClient->GetChar ( sTargetID.dwID )`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1264) **init_declarator** `pChar = m_pLandMClient->GetChar ( sTargetID.dwID )`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1265) **if_statement** `if ( pChar )`
- [L1266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1266) **call_expression** `pChar->GetPosition()`
- [L1266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1266) **return_statement** `return pChar->GetPosition();`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1268) **binary_expression** `GetCharacter()->m_dwGaeaID == sTargetID.dwID`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1268) **call_expression** `GetCharacter()`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1268) **if_statement** `if ( GetCharacter()->m_dwGaeaID == sTargetID.dwID )`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1269) **call_expression** `GetCharacterPos()`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1269) **return_statement** `return GetCharacterPos();`
- [L1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1271) **binary_expression** `sTargetID.emCrow == CROW_MOB`
- [L1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1271) **binary_expression** `sTargetID.emCrow == CROW_NPC`
- [L1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1271) **binary_expression** `sTargetID.emCrow == CROW_NPC \|\| sTargetID.emCrow == CROW_MOB`
- [L1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1271) **if_statement** `if ( sTargetID.emCrow == CROW_NPC \|\| sTargetID.emCrow == CROW_MOB )`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1273) **call_expression** `m_pLandMClient->GetCrow ( sTargetID.dwID )`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1273) **init_declarator** `pCrow = m_pLandMClient->GetCrow ( sTargetID.dwID )`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1274) **call_expression** `pCrow->GetPosition()`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1274) **if_statement** `if ( pCrow )`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1274) **return_statement** `return pCrow->GetPosition();`
- [L1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1276) **binary_expression** `sTargetID.emCrow == CROW_MATERIAL`
- [L1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1276) **if_statement** `if ( sTargetID.emCrow == CROW_MATERIAL )`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1278) **call_expression** `m_pLandMClient->GetMaterial ( sTargetID.dwID )`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1278) **init_declarator** `pMaterial = m_pLandMClient->GetMaterial ( sTargetID.dwID )`
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1279) **call_expression** `pMaterial->GetPosition()`
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1279) **if_statement** `if ( pMaterial )`
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1279) **return_statement** `return pMaterial->GetPosition();`
- [L1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1281) **binary_expression** `sTargetID.emCrow == CROW_ITEM`
- [L1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1281) **if_statement** `if ( sTargetID.emCrow == CROW_ITEM )`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1283) **call_expression** `m_pLandMClient->GetItem ( sTargetID.dwID )`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1283) **init_declarator** `pItem = m_pLandMClient->GetItem ( sTargetID.dwID )`
- [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1284) **if_statement** `if ( pItem )`
- [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1284) **return_statement** `return pItem->vPos;`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1286) **binary_expression** `sTargetID.emCrow == CROW_MONEY`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1286) **if_statement** `if ( sTargetID.emCrow == CROW_MONEY )`
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1288) **call_expression** `m_pLandMClient->GetMoney ( sTargetID.dwID )`
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1288) **init_declarator** `pMoney = m_pLandMClient->GetMoney ( sTargetID.dwID )`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1289) **if_statement** `if ( pMoney )`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1289) **return_statement** `return pMoney->vPos;`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1291) **binary_expression** `sTargetID.emCrow == CROW_PET`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1291) **if_statement** `if ( sTargetID.emCrow == CROW_PET )`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1293) **binary_expression** `GetPetClient()->m_dwGUID == sTargetID.dwID`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1293) **call_expression** `GetPetClient()`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1293) **call_expression** `GetPetClient()->GetPosition ()`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1293) **if_statement** `if ( GetPetClient()->m_dwGUID == sTargetID.dwID )`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1293) **return_statement** `return GetPetClient()->GetPosition ();`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1296) **call_expression** `m_pLandMClient->GetPet ( sTargetID.dwID )`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1296) **init_declarator** `pAnyPet = m_pLandMClient->GetPet ( sTargetID.dwID )`
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1297) **call_expression** `pAnyPet->GetPosition ()`
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1297) **if_statement** `if ( pAnyPet )`
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1297) **return_statement** `return pAnyPet->GetPosition ();`
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1300) **binary_expression** `sTargetID.emCrow == CROW_SUMMON`
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1300) **if_statement** `if ( sTargetID.emCrow == CROW_SUMMON )`
- [L1305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1305) **call_expression** `GetSummonClient( sTargetID.dwID )`
- [L1305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1305) **init_declarator** `* psummon_client = GetSummonClient( sTargetID.dwID )`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1306) **call_expression** `psummon_client->GetPosition ()`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1306) **if_statement** `if( psummon_client )`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1306) **return_statement** `return psummon_client->GetPosition ();`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1309) **call_expression** `m_pLandMClient->GetSummon ( sTargetID.dwID )`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1309) **init_declarator** `pAnySummon = m_pLandMClient->GetSummon ( sTargetID.dwID )`
- [L1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1310) **call_expression** `pAnySummon->GetPosition ()`
- [L1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1310) **if_statement** `if ( pAnySummon )`
- [L1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1310) **return_statement** `return pAnySummon->GetPosition ();`
- [L1313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1313) **binary_expression** `0&&"<string>"`
- [L1313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1313) **call_expression** `GASSERT(0&&"<string>" )`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1315) **call_expression** `VERROR()`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1315) **return_statement** `return VERROR();`


### MINDETECTAABB — [L1321–1356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1321-L1356)

`void MINDETECTAABB ( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin, const float fRate, const float fMinLeng )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1323) **init_declarator** `fLength(0)`
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1324) **assignment_expression** `fLength = vMax.x - vMin.x`
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1324) **binary_expression** `vMax.x - vMin.x`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1325) **assignment_expression** `vMax.x += ( fLength*fRate - fLength ) / 2.0f`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1325) **binary_expression** `( fLength*fRate - fLength ) / 2.0f`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1325) **binary_expression** `fLength*fRate`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1325) **binary_expression** `fLength*fRate - fLength`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1326) **assignment_expression** `vMin.x -= ( fLength*fRate - fLength ) / 2.0f`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1326) **binary_expression** `( fLength*fRate - fLength ) / 2.0f`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1326) **binary_expression** `fLength*fRate`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1326) **binary_expression** `fLength*fRate - fLength`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1328) **assignment_expression** `fLength = vMax.x - vMin.x`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1328) **binary_expression** `vMax.x - vMin.x`
- [L1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1329) **binary_expression** `fLength < fMinLeng`
- [L1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1329) **if_statement** `if ( fLength < fMinLeng )`
- [L1331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1331) **assignment_expression** `vMax.x += fMinLeng/2.0f`
- [L1331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1331) **binary_expression** `fMinLeng/2.0f`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1332) **assignment_expression** `vMin.x -= fMinLeng/2.0f`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1332) **binary_expression** `fMinLeng/2.0f`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1335) **assignment_expression** `fLength = vMax.y - vMin.y`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1335) **binary_expression** `vMax.y - vMin.y`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1336) **assignment_expression** `vMax.y += ( fLength*fRate - fLength ) / 2.0f`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1336) **binary_expression** `( fLength*fRate - fLength ) / 2.0f`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1336) **binary_expression** `fLength*fRate`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1336) **binary_expression** `fLength*fRate - fLength`
- [L1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1337) **assignment_expression** `vMin.y -= ( fLength*fRate - fLength ) / 2.0f`
- [L1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1337) **binary_expression** `( fLength*fRate - fLength ) / 2.0f`
- [L1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1337) **binary_expression** `fLength*fRate`
- [L1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1337) **binary_expression** `fLength*fRate - fLength`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1339) **assignment_expression** `fLength = vMax.y - vMin.y`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1339) **binary_expression** `vMax.y - vMin.y`
- [L1340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1340) **binary_expression** `fLength < fMinLeng`
- [L1340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1340) **if_statement** `if ( fLength < fMinLeng )`
- [L1342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1342) **assignment_expression** `vMax.y += fMinLeng/2.0f`
- [L1342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1342) **binary_expression** `fMinLeng/2.0f`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1343) **assignment_expression** `vMin.y -= fMinLeng/2.0f`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1343) **binary_expression** `fMinLeng/2.0f`
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1346) **assignment_expression** `fLength = vMax.z - vMin.z`
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1346) **binary_expression** `vMax.z - vMin.z`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1347) **assignment_expression** `vMax.z += ( fLength*fRate - fLength ) / 2.0f`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1347) **binary_expression** `( fLength*fRate - fLength ) / 2.0f`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1347) **binary_expression** `fLength*fRate`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1347) **binary_expression** `fLength*fRate - fLength`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1348) **assignment_expression** `vMin.z -= ( fLength*fRate - fLength ) / 2.0f`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1348) **binary_expression** `( fLength*fRate - fLength ) / 2.0f`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1348) **binary_expression** `fLength*fRate`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1348) **binary_expression** `fLength*fRate - fLength`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1350) **assignment_expression** `fLength = vMax.z - vMin.z`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1350) **binary_expression** `vMax.z - vMin.z`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1351) **binary_expression** `fLength < fMinLeng`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1351) **if_statement** `if ( fLength < fMinLeng )`
- [L1353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1353) **assignment_expression** `vMax.z += fMinLeng/2.0f`
- [L1353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1353) **binary_expression** `fMinLeng/2.0f`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1354) **assignment_expression** `vMin.z -= fMinLeng/2.0f`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1354) **binary_expression** `fMinLeng/2.0f`


### GLGaeaClient::DetectCrowDie — [L1359–1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1359-L1419)

`DETECTMAP* GLGaeaClient::DetectCrowDie ( const D3DXVECTOR3 &vFromPt, const D3DXVECTOR3 &vTargetPt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1362) **if_statement** `if ( !m_pLandMClient )`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1362) **return_statement** `return NULL;`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1362) **unary_expression** `!m_pLandMClient`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1365) **call_expression** `m_vecDetectID.begin()`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1365) **call_expression** `m_vecDetectID.empty()`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1365) **call_expression** `m_vecDetectID.end()`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1365) **call_expression** `m_vecDetectID.erase ( m_vecDetectID.begin(), m_vecDetectID.end() )`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1365) **if_statement** `if ( !m_vecDetectID.empty() )`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1365) **unary_expression** `!m_vecDetectID.empty()`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1371) **call_expression** `m_pLandMClient->GetCrowList ()`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1371) **init_declarator** `*pCrowList = m_pLandMClient->GetCrowList ()`
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1372) **init_declarator** `*pCrowCur = pCrowList->m_pHead`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1373) **assignment_expression** `pCrowCur = pCrowCur->pNext`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1373) **for_statement** `for ( ; pCrowCur; pCrowCur = pCrowCur->pNext )`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1375) **init_declarator** `pCrow= pCrowCur->Data`
- [L1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1377) **call_expression** `pCrow->IsDie()`
- [L1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1377) **continue_statement** `continue;`
- [L1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1377) **if_statement** `if ( !pCrow->IsDie() )`
- [L1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1377) **unary_expression** `!pCrow->IsDie()`
- [L1379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1379) **call_expression** `COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, pCrow->m_vMax, pCrow->m_vMin )`
- [L1379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1379) **init_declarator** `bCol = COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, pCrow->m_vMax, pCrow->m_vMin )`
- [L1380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1380) **if_statement** `if ( bCol )`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1383) **assignment_expression** `findTargetID.emCrow = pCrow->m_pCrowData->m_emCrow`
- [L1384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1384) **assignment_expression** `findTargetID.dwID = pCrow->m_dwGlobID`
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1385) **assignment_expression** `findTargetID.vPos = pCrow->GetPosition ()`
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1385) **call_expression** `pCrow->GetPosition ()`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1387) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1394) **call_expression** `m_pLandMClient->GetCharList ()`
- [L1394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1394) **init_declarator** `*pCharList = m_pLandMClient->GetCharList ()`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1395) **init_declarator** `*pCharCur = pCharList->m_pHead`
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1396) **assignment_expression** `pCharCur = pCharCur->pNext`
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1396) **for_statement** `for ( ; pCharCur; pCharCur = pCharCur->pNext )`
- [L1398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1398) **init_declarator** `pChar = pCharCur->Data`
- [L1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1399) **call_expression** `pChar->IsVisibleDetect()`
- [L1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1399) **continue_statement** `continue;`
- [L1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1399) **if_statement** `if ( !pChar->IsVisibleDetect() )`
- [L1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1399) **unary_expression** `!pChar->IsVisibleDetect()`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1400) **call_expression** `pChar->IsDie()`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1400) **continue_statement** `continue;`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1400) **if_statement** `if ( !pChar->IsDie() )`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1400) **unary_expression** `!pChar->IsDie()`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1402) **call_expression** `COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, pChar->m_vMax, pChar->m_vMin )`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1402) **init_declarator** `bCol = COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, pChar->m_vMax, pChar->m_vMin )`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1403) **if_statement** `if ( bCol )`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1406) **assignment_expression** `findTargetID.emCrow = CROW_PC`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1407) **assignment_expression** `findTargetID.dwID = pChar->m_dwGaeaID`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1408) **assignment_expression** `findTargetID.vPos = pChar->GetPosition ()`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1408) **call_expression** `pChar->GetPosition ()`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1410) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1415) **call_expression** `m_vecDetectID.empty()`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1415) **if_statement** `if ( m_vecDetectID.empty() )`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1415) **return_statement** `return NULL;`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1417) **call_expression** `STAR_ORDER()`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1417) **call_expression** `m_vecDetectID.begin()`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1417) **call_expression** `m_vecDetectID.end()`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1417) **call_expression** `std::sort ( m_vecDetectID.begin(), m_vecDetectID.end(), STAR_ORDER() )`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1418) **return_statement** `return &m_vecDetectID;`


### GLGaeaClient::DetectCrow — [L1421–1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1421-L1575)

`DETECTMAP* GLGaeaClient::DetectCrow ( DWORD emCrow, const D3DXVECTOR3 &vFromPt, const D3DXVECTOR3 &vTargetPt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1424) **if_statement** `if ( !m_pLandMClient )`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1424) **return_statement** `return NULL;`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1424) **unary_expression** `!m_pLandMClient`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1427) **call_expression** `m_vecDetectID.begin()`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1427) **call_expression** `m_vecDetectID.empty()`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1427) **call_expression** `m_vecDetectID.end()`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1427) **call_expression** `m_vecDetectID.erase ( m_vecDetectID.begin(), m_vecDetectID.end() )`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1427) **if_statement** `if ( !m_vecDetectID.empty() )`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1427) **unary_expression** `!m_vecDetectID.empty()`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1432) **binary_expression** `emCrow & CROW_EX_MOB`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1432) **if_statement** `if ( emCrow & CROW_EX_MOB )`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1434) **call_expression** `m_pLandMClient->GetCrowList ()`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1434) **init_declarator** `*pCrowList = m_pLandMClient->GetCrowList ()`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1435) **init_declarator** `*pCrowCur = pCrowList->m_pHead`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1436) **assignment_expression** `pCrowCur = pCrowCur->pNext`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1436) **for_statement** `for ( ; pCrowCur; pCrowCur = pCrowCur->pNext )`
- [L1438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1438) **init_declarator** `pCrow= pCrowCur->Data`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1440) **call_expression** `pCrow->IsValidBody()`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1440) **continue_statement** `continue;`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1440) **if_statement** `if ( !pCrow->IsValidBody() )`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1440) **unary_expression** `!pCrow->IsValidBody()`
- [L1442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1442) **call_expression** `COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, pCrow->m_vMax, pCrow->m_vMin )`
- [L1442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1442) **init_declarator** `bCol = COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, pCrow->m_vMax, pCrow->m_vMin )`
- [L1443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1443) **if_statement** `if ( bCol )`
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1446) **assignment_expression** `findTargetID.emCrow = pCrow->m_pCrowData->m_emCrow`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1447) **assignment_expression** `findTargetID.dwID = pCrow->m_dwGlobID`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1448) **assignment_expression** `findTargetID.vPos = pCrow->GetPosition ()`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1448) **call_expression** `pCrow->GetPosition ()`
- [L1450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1450) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1456) **binary_expression** `emCrow & CROW_EX_MATERIAL`
- [L1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1456) **if_statement** `if ( emCrow & CROW_EX_MATERIAL )`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1458) **call_expression** `m_pLandMClient->GetMaterialList ()`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1458) **init_declarator** `*pMaterialList = m_pLandMClient->GetMaterialList ()`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1459) **init_declarator** `*pMaterialCur = pMaterialList->m_pHead`
- [L1460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1460) **assignment_expression** `pMaterialCur = pMaterialCur->pNext`
- [L1460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1460) **for_statement** `for ( ; pMaterialCur; pMaterialCur = pMaterialCur->pNext )`
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1462) **init_declarator** `pMaterial= pMaterialCur->Data`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1464) **call_expression** `pMaterial->IsValidBody()`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1464) **continue_statement** `continue;`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1464) **if_statement** `if ( !pMaterial->IsValidBody() )`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1464) **unary_expression** `!pMaterial->IsValidBody()`
- [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1466) **call_expression** `COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, pMaterial->m_vMax, pMaterial->m_vMin )`
- [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1466) **init_declarator** `bCol = COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, pMaterial->m_vMax, pMaterial->m_vMin )`
- [L1467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1467) **if_statement** `if ( bCol )`
- [L1470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1470) **assignment_expression** `findTargetID.emCrow = pMaterial->m_pCrowData->m_emCrow`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1471) **assignment_expression** `findTargetID.dwID = pMaterial->m_dwGlobID`
- [L1472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1472) **assignment_expression** `findTargetID.vPos = pMaterial->GetPosition ()`
- [L1472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1472) **call_expression** `pMaterial->GetPosition ()`
- [L1474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1474) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1480) **binary_expression** `emCrow & CROW_EX_PC`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1480) **if_statement** `if ( emCrow & CROW_EX_PC )`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1482) **call_expression** `m_pLandMClient->GetCharList ()`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1482) **init_declarator** `*pCharList = m_pLandMClient->GetCharList ()`
- [L1483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1483) **init_declarator** `*pCharCur = pCharList->m_pHead`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1484) **assignment_expression** `pCharCur = pCharCur->pNext`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1484) **for_statement** `for ( ; pCharCur; pCharCur = pCharCur->pNext )`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1486) **init_declarator** `pChar = pCharCur->Data`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1487) **call_expression** `pChar->IsVisibleDetect()`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1487) **continue_statement** `continue;`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1487) **if_statement** `if ( !pChar->IsVisibleDetect() )`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1487) **unary_expression** `!pChar->IsVisibleDetect()`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1488) **call_expression** `pChar->IsValidBody()`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1488) **continue_statement** `continue;`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1488) **if_statement** `if ( !pChar->IsValidBody() )`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1488) **unary_expression** `!pChar->IsValidBody()`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1490) **call_expression** `COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, pChar->m_vMax, pChar->m_vMin )`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1490) **init_declarator** `bCol = COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, pChar->m_vMax, pChar->m_vMin )`
- [L1491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1491) **if_statement** `if ( bCol )`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1494) **assignment_expression** `findTargetID.emCrow = CROW_PC`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1495) **assignment_expression** `findTargetID.dwID = pChar->m_dwGaeaID`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1496) **assignment_expression** `findTargetID.vPos = pChar->GetPosition ()`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1496) **call_expression** `pChar->GetPosition ()`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1498) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1504) **binary_expression** `emCrow & CROW_EX_SUMMON`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1504) **if_statement** `if ( emCrow & CROW_EX_SUMMON )`
- [L1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1506) **call_expression** `m_pLandMClient->GetSummonList()`
- [L1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1506) **init_declarator** `*pSummonList = m_pLandMClient->GetSummonList()`
- [L1507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1507) **init_declarator** `*pSummonCur = pSummonList->m_pHead`
- [L1508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1508) **assignment_expression** `pSummonCur = pSummonCur->pNext`
- [L1508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1508) **for_statement** `for ( ; pSummonCur; pSummonCur = pSummonCur->pNext )`
- [L1510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1510) **init_declarator** `pSummon = pSummonCur->Data`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1511) **call_expression** `pSummon->IsValidBody()`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1511) **continue_statement** `continue;`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1511) **if_statement** `if ( !pSummon->IsValidBody() )`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1511) **unary_expression** `!pSummon->IsValidBody()`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1513) **call_expression** `COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, pSummon->m_vMax, pSummon->m_vMin )`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1513) **init_declarator** `bCol = COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, pSummon->m_vMax, pSummon->m_vMin )`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1514) **if_statement** `if ( bCol )`
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1517) **assignment_expression** `findTargetID.emCrow = CROW_SUMMON`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1518) **assignment_expression** `findTargetID.dwID = pSummon->m_dwGUID`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1519) **assignment_expression** `findTargetID.vPos = pSummon->GetPosition ()`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1519) **call_expression** `pSummon->GetPosition ()`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1521) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1527) **binary_expression** `emCrow & CROW_EX_ITEM`
- [L1527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1527) **if_statement** `if ( emCrow & CROW_EX_ITEM )`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1529) **call_expression** `m_pLandMClient->GetItemList()`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1529) **init_declarator** `*pItemList = m_pLandMClient->GetItemList()`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1530) **init_declarator** `*pItemCur = pItemList->m_pHead`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1531) **assignment_expression** `pItemCur = pItemCur->pNext`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1531) **for_statement** `for ( ; pItemCur; pItemCur = pItemCur->pNext )`
- [L1533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1533) **init_declarator** `&sItemDrop = *pItemCur->Data`
- [L1535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1535) **call_expression** `sItemDrop.IsCollision ( vFromPt, vTargetPt )`
- [L1535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1535) **init_declarator** `bCOLL = sItemDrop.IsCollision ( vFromPt, vTargetPt )`
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1537) **if_statement** `if ( bCOLL )`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1540) **assignment_expression** `findTargetID.emCrow = CROW_ITEM`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1541) **assignment_expression** `findTargetID.dwID = sItemDrop.dwGlobID`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1542) **assignment_expression** `findTargetID.vPos = sItemDrop.vPos`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1544) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1550) **binary_expression** `emCrow & CROW_EX_MONEY`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1550) **if_statement** `if ( emCrow & CROW_EX_MONEY )`
- [L1552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1552) **call_expression** `m_pLandMClient->GetMoneyList()`
- [L1552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1552) **init_declarator** `*pMoneyList = m_pLandMClient->GetMoneyList()`
- [L1553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1553) **init_declarator** `*pMoneyCur = pMoneyList->m_pHead`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1554) **assignment_expression** `pMoneyCur = pMoneyCur->pNext`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1554) **for_statement** `for ( ; pMoneyCur; pMoneyCur = pMoneyCur->pNext )`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1556) **init_declarator** `&sMoneyDrop = *pMoneyCur->Data`
- [L1558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1558) **call_expression** `sMoneyDrop.IsCollision ( vFromPt, vTargetPt )`
- [L1558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1558) **init_declarator** `bCOLL = sMoneyDrop.IsCollision ( vFromPt, vTargetPt )`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1559) **if_statement** `if ( bCOLL )`
- [L1562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1562) **assignment_expression** `findTargetID.emCrow = CROW_MONEY`
- [L1563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1563) **assignment_expression** `findTargetID.dwID = sMoneyDrop.dwGlobID`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1564) **assignment_expression** `findTargetID.vPos = sMoneyDrop.vPos`
- [L1566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1566) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1571) **call_expression** `m_vecDetectID.empty()`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1571) **if_statement** `if ( m_vecDetectID.empty() )`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1571) **return_statement** `return NULL;`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1573) **call_expression** `STAR_ORDER()`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1573) **call_expression** `m_vecDetectID.begin()`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1573) **call_expression** `m_vecDetectID.end()`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1573) **call_expression** `std::sort ( m_vecDetectID.begin(), m_vecDetectID.end(), STAR_ORDER() )`
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1574) **return_statement** `return &m_vecDetectID;`


### GLGaeaClient::DetectCrow — [L1577–1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1577-L1736)

`DETECTMAP* GLGaeaClient::DetectCrow ( DWORD emCrow, const D3DXVECTOR3 &vTarPos, const float fLength )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1580) **if_statement** `if ( !m_pLandMClient )`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1580) **return_statement** `return NULL;`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1580) **unary_expression** `!m_pLandMClient`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1583) **call_expression** `m_vecDetectID.begin()`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1583) **call_expression** `m_vecDetectID.empty()`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1583) **call_expression** `m_vecDetectID.end()`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1583) **call_expression** `m_vecDetectID.erase ( m_vecDetectID.begin(), m_vecDetectID.end() )`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1583) **if_statement** `if ( !m_vecDetectID.empty() )`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1583) **unary_expression** `!m_vecDetectID.empty()`
- [L1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1588) **binary_expression** `emCrow & CROW_EX_MOB`
- [L1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1588) **if_statement** `if ( emCrow & CROW_EX_MOB )`
- [L1590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1590) **call_expression** `m_pLandMClient->GetCrowList ()`
- [L1590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1590) **init_declarator** `*pCrowList = m_pLandMClient->GetCrowList ()`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1591) **init_declarator** `*pCrowCur = pCrowList->m_pHead`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1592) **assignment_expression** `pCrowCur = pCrowCur->pNext`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1592) **for_statement** `for ( ; pCrowCur; pCrowCur = pCrowCur->pNext )`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1594) **init_declarator** `pCrow= pCrowCur->Data`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1596) **call_expression** `pCrow->IsValidBody()`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1596) **continue_statement** `continue;`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1596) **if_statement** `if ( !pCrow->IsValidBody() )`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1596) **unary_expression** `!pCrow->IsValidBody()`
- [L1598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1598) **binary_expression** `pCrow->GETBODYRADIUS() + fLength`
- [L1598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1598) **call_expression** `pCrow->GETBODYRADIUS()`
- [L1598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1598) **init_declarator** `fTarRange = pCrow->GETBODYRADIUS() + fLength`
- [L1600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1600) **call_expression** `COLLISION::IsSpherePointCollision ( pCrow->GetPosition(), vTarPos, fTarRange )`
- [L1600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1600) **call_expression** `pCrow->GetPosition()`
- [L1600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1600) **init_declarator** `bCol = COLLISION::IsSpherePointCollision ( pCrow->GetPosition(), vTarPos, fTarRange )`
- [L1601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1601) **if_statement** `if ( bCol )`
- [L1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1604) **assignment_expression** `findTargetID.emCrow = pCrow->m_pCrowData->m_emCrow`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1605) **assignment_expression** `findTargetID.dwID = pCrow->m_dwGlobID`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1606) **assignment_expression** `findTargetID.vPos = pCrow->GetPosition ()`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1606) **call_expression** `pCrow->GetPosition ()`
- [L1608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1608) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1614) **binary_expression** `emCrow & CROW_EX_MATERIAL`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1614) **if_statement** `if ( emCrow & CROW_EX_MATERIAL )`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1616) **call_expression** `m_pLandMClient->GetMaterialList ()`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1616) **init_declarator** `*pMaterialList = m_pLandMClient->GetMaterialList ()`
- [L1617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1617) **init_declarator** `*pMaterialCur = pMaterialList->m_pHead`
- [L1618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1618) **assignment_expression** `pMaterialCur = pMaterialCur->pNext`
- [L1618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1618) **for_statement** `for ( ; pMaterialCur; pMaterialCur = pMaterialCur->pNext )`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1620) **init_declarator** `pMaterial= pMaterialCur->Data`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1622) **call_expression** `pMaterial->IsValidBody()`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1622) **continue_statement** `continue;`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1622) **if_statement** `if ( !pMaterial->IsValidBody() )`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1622) **unary_expression** `!pMaterial->IsValidBody()`
- [L1624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1624) **binary_expression** `pMaterial->GetBodyRadius() + fLength`
- [L1624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1624) **call_expression** `pMaterial->GetBodyRadius()`
- [L1624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1624) **init_declarator** `fTarRange = pMaterial->GetBodyRadius() + fLength`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1626) **call_expression** `COLLISION::IsSpherePointCollision ( pMaterial->GetPosition(), vTarPos, fTarRange )`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1626) **call_expression** `pMaterial->GetPosition()`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1626) **init_declarator** `bCol = COLLISION::IsSpherePointCollision ( pMaterial->GetPosition(), vTarPos, fTarRange )`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1627) **if_statement** `if ( bCol )`
- [L1630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1630) **assignment_expression** `findTargetID.emCrow = pMaterial->m_pCrowData->m_emCrow`
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1631) **assignment_expression** `findTargetID.dwID = pMaterial->m_dwGlobID`
- [L1632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1632) **assignment_expression** `findTargetID.vPos = pMaterial->GetPosition ()`
- [L1632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1632) **call_expression** `pMaterial->GetPosition ()`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1634) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1640) **binary_expression** `emCrow & CROW_EX_PC`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1640) **if_statement** `if ( emCrow & CROW_EX_PC )`
- [L1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1642) **call_expression** `m_pLandMClient->GetCharList ()`
- [L1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1642) **init_declarator** `*pCharList = m_pLandMClient->GetCharList ()`
- [L1643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1643) **init_declarator** `*pCharCur = pCharList->m_pHead`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1644) **assignment_expression** `pCharCur = pCharCur->pNext`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1644) **for_statement** `for ( ; pCharCur; pCharCur = pCharCur->pNext )`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1646) **init_declarator** `pChar = pCharCur->Data`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1647) **call_expression** `pChar->IsVisibleDetect()`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1647) **continue_statement** `continue;`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1647) **if_statement** `if ( !pChar->IsVisibleDetect() )`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1647) **unary_expression** `!pChar->IsVisibleDetect()`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1648) **call_expression** `pChar->IsValidBody()`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1648) **continue_statement** `continue;`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1648) **if_statement** `if ( !pChar->IsValidBody() )`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1648) **unary_expression** `!pChar->IsValidBody()`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1650) **call_expression** `COLLISION::IsSpherePointCollision ( pChar->GetPosition(), vTarPos, fLength )`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1650) **call_expression** `pChar->GetPosition()`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1650) **init_declarator** `bCol = COLLISION::IsSpherePointCollision ( pChar->GetPosition(), vTarPos, fLength )`
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1651) **if_statement** `if ( bCol )`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1654) **assignment_expression** `findTargetID.emCrow = CROW_PC`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1655) **assignment_expression** `findTargetID.dwID = pChar->m_dwGaeaID`
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1656) **assignment_expression** `findTargetID.vPos = pChar->GetPosition ()`
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1656) **call_expression** `pChar->GetPosition ()`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1658) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1664) **binary_expression** `emCrow & CROW_EX_ITEM`
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1664) **if_statement** `if ( emCrow & CROW_EX_ITEM )`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1666) **call_expression** `m_pLandMClient->GetItemList()`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1666) **init_declarator** `*pItemList = m_pLandMClient->GetItemList()`
- [L1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1667) **init_declarator** `*pItemCur = pItemList->m_pHead`
- [L1668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1668) **assignment_expression** `pItemCur = pItemCur->pNext`
- [L1668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1668) **for_statement** `for ( ; pItemCur; pItemCur = pItemCur->pNext )`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1670) **init_declarator** `&sItemDrop = *pItemCur->Data`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1672) **call_expression** `COLLISION::IsSpherePointCollision ( sItemDrop.vPos, vTarPos, fLength )`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1672) **init_declarator** `bCol = COLLISION::IsSpherePointCollision ( sItemDrop.vPos, vTarPos, fLength )`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1673) **if_statement** `if ( bCol )`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1676) **assignment_expression** `findTargetID.emCrow = CROW_ITEM`
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1677) **assignment_expression** `findTargetID.dwID = sItemDrop.dwGlobID`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1678) **assignment_expression** `findTargetID.vPos = sItemDrop.vPos`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1680) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1686) **binary_expression** `emCrow & CROW_EX_MONEY`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1686) **if_statement** `if ( emCrow & CROW_EX_MONEY )`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1688) **call_expression** `m_pLandMClient->GetMoneyList()`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1688) **init_declarator** `*pMoneyList = m_pLandMClient->GetMoneyList()`
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1689) **init_declarator** `*pMoneyCur = pMoneyList->m_pHead`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1690) **assignment_expression** `pMoneyCur = pMoneyCur->pNext`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1690) **for_statement** `for ( ; pMoneyCur; pMoneyCur = pMoneyCur->pNext )`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1692) **init_declarator** `&sMoneyDrop = *pMoneyCur->Data`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1694) **call_expression** `COLLISION::IsSpherePointCollision ( sMoneyDrop.vPos, vTarPos, fLength )`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1694) **init_declarator** `bCol = COLLISION::IsSpherePointCollision ( sMoneyDrop.vPos, vTarPos, fLength )`
- [L1695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1695) **if_statement** `if ( bCol )`
- [L1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1698) **assignment_expression** `findTargetID.emCrow = CROW_MONEY`
- [L1699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1699) **assignment_expression** `findTargetID.dwID = sMoneyDrop.dwGlobID`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1700) **assignment_expression** `findTargetID.vPos = sMoneyDrop.vPos`
- [L1702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1702) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1708) **binary_expression** `emCrow & CROW_EX_SUMMON`
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1708) **if_statement** `if ( emCrow & CROW_EX_SUMMON )`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1710) **call_expression** `m_pLandMClient->GetSummonList()`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1710) **init_declarator** `*pSummonList = m_pLandMClient->GetSummonList()`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1711) **init_declarator** `*pSummonCur = pSummonList->m_pHead`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1712) **assignment_expression** `pSummonCur = pSummonCur->pNext`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1712) **for_statement** `for ( ; pSummonCur; pSummonCur = pSummonCur->pNext )`
- [L1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1714) **init_declarator** `pSummon = pSummonCur->Data`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1715) **call_expression** `pSummon->IsValidBody()`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1715) **continue_statement** `continue;`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1715) **if_statement** `if ( !pSummon->IsValidBody() )`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1715) **unary_expression** `!pSummon->IsValidBody()`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1717) **binary_expression** `pSummon->GETBODYRADIUS() + fLength`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1717) **call_expression** `pSummon->GETBODYRADIUS()`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1717) **init_declarator** `fTarRange = pSummon->GETBODYRADIUS() + fLength`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1719) **call_expression** `COLLISION::IsSpherePointCollision ( pSummon->GetPosition(), vTarPos, fTarRange )`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1719) **call_expression** `pSummon->GetPosition()`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1719) **init_declarator** `bCol = COLLISION::IsSpherePointCollision ( pSummon->GetPosition(), vTarPos, fTarRange )`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1720) **if_statement** `if ( bCol )`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1723) **assignment_expression** `findTargetID.emCrow = CROW_SUMMON`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1724) **assignment_expression** `findTargetID.dwID = pSummon->m_dwGUID`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1725) **assignment_expression** `findTargetID.vPos = pSummon->GetPosition ()`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1725) **call_expression** `pSummon->GetPosition ()`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1727) **call_expression** `m_vecDetectID.push_back ( findTargetID )`
- [L1732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1732) **call_expression** `m_vecDetectID.empty()`
- [L1732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1732) **if_statement** `if ( m_vecDetectID.empty() )`
- [L1732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1732) **return_statement** `return NULL;`
- [L1734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1734) **call_expression** `STAR_ORDER()`
- [L1734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1734) **call_expression** `m_vecDetectID.begin()`
- [L1734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1734) **call_expression** `m_vecDetectID.end()`
- [L1734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1734) **call_expression** `std::sort ( m_vecDetectID.begin(), m_vecDetectID.end(), STAR_ORDER() )`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1735) **return_statement** `return &m_vecDetectID;`


### GLGaeaClient::IsCollisionMobToPoint — [L1738–1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1738-L1760)

`BOOL GLGaeaClient::IsCollisionMobToPoint ( const D3DXVECTOR3 &vPoint, const WORD wBodyRadius )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1740) **if_statement** `if ( !m_pLandMClient )`
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1740) **return_statement** `return FALSE;`
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1740) **unary_expression** `!m_pLandMClient`
- [L1742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1742) **call_expression** `m_pLandMClient->GetCrowList ()`
- [L1742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1742) **init_declarator** `*pCrowList = m_pLandMClient->GetCrowList ()`
- [L1743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1743) **init_declarator** `*pCrowCur = pCrowList->m_pHead`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1744) **assignment_expression** `pCrowCur = pCrowCur->pNext`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1744) **for_statement** `for ( ; pCrowCur; pCrowCur = pCrowCur->pNext )`
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1746) **init_declarator** `pCrow = pCrowCur->Data`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1747) **call_expression** `pCrow->IsValidBody()`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1747) **continue_statement** `continue;`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1747) **if_statement** `if ( !pCrow->IsValidBody() )`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1747) **unary_expression** `!pCrow->IsValidBody()`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1748) **call_expression** `pCrow->IsHaveVisibleBody()`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1748) **continue_statement** `continue;`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1748) **if_statement** `if ( !pCrow->IsHaveVisibleBody() )`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1748) **unary_expression** `!pCrow->IsHaveVisibleBody()`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1750) **binary_expression** `pCrow->GetPosition() - vPoint`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1750) **call_expression** `pCrow->GetPosition()`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1750) **init_declarator** `vDist = pCrow->GetPosition() - vPoint`
- [L1751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1751) **call_expression** `DxIsZeroVector(vDist)`
- [L1751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1751) **if_statement** `if ( DxIsZeroVector(vDist) )`
- [L1751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1751) **return_statement** `return TRUE;`
- [L1753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1753) **assignment_expression** `vDist.y = 0.0f`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1754) **call_expression** `D3DXVec3Length ( &vDist )`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1754) **init_declarator** `fDist = D3DXVec3Length ( &vDist )`
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1756) **binary_expression** `fDist < (wBodyRadius+pCrow->GETBODYRADIUS())`
