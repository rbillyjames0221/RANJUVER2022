# RanSource/Lib_Client/G-Logic/GLLandManClient.cpp — part 2

[Back to file index](GLLandManClient.cpp.md)

- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L812) **call_expression** `pMoneyDrop->RenderItem ( m_pd3dDevice, pMoneyDrop->matWld, NULL )`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L816) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_LIGHTING, dwOldLighting )`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L817) **call_expression** `m_pd3dDevice->SetTextureStageState( 0, D3DTSS_COLOROP, dwOldColorOp )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L828) **return_statement** `return S_OK;`


### GLLandManClient::Render_EFF — [L831–838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L831-L838)

`HRESULT GLLandManClient::Render_EFF ( CLIPVOLUME &CV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L833) **call_expression** `m_LandMan.Render_EFF ( m_pd3dDevice, CV )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L835) **call_expression** `GLLevelFile::Render_EFF ( m_pd3dDevice, CV )`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L837) **return_statement** `return S_OK;`


### GLLandManClient::RenderPickAlpha — [L840–843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L840-L843)

`void GLLandManClient::RenderPickAlpha()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L842) **call_expression** `m_LandMan.RenderPickAlpha( m_pd3dDevice )`


### GLLandManClient::DropItem — [L846–1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L846-L1026)

`BOOL GLLandManClient::DropItem ( SDROP_CLIENT_ITEM *pItemDrop )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L850) **call_expression** `m_LandTree.FindNode ( (int)pItemDrop->vPos.x, (int)pItemDrop->vPos.z )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L850) **cast_expression** `(int)pItemDrop->vPos.x`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L850) **cast_expression** `(int)pItemDrop->vPos.z`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L850) **init_declarator** `* pLandNode = m_LandTree.FindNode ( (int)pItemDrop->vPos.x, (int)pItemDrop->vPos.z )`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L851) **if_statement** `if ( !pLandNode )`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L851) **return_statement** `return FALSE;`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L851) **unary_expression** `!pLandNode`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L853) **call_expression** `GLItemMan::GetInstance()`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L853) **call_expression** `GLItemMan::GetInstance().GetItem( pItemDrop->sItemClient.sNativeID )`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L853) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( pItemDrop->sItemClient.sNativeID )`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L854) **if_statement** `if ( !pITEM )`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L854) **return_statement** `return FALSE;`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L854) **unary_expression** `!pITEM`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L858) **init_declarator** `*pNewItem = new CItemClientDrop`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L858) **new_expression** `new CItemClientDrop`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L863) **binary_expression** `pItemDrop->vPos + D3DXVECTOR3(0,8,0)`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L863) **call_expression** `D3DXVECTOR3(0,8,0)`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L863) **init_declarator** `vPoint1 = pItemDrop->vPos + D3DXVECTOR3(0,8,0)`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L864) **binary_expression** `pItemDrop->vPos + D3DXVECTOR3(0,-5,0)`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L864) **call_expression** `D3DXVECTOR3(0,-5,0)`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L864) **init_declarator** `vPoint2 = pItemDrop->vPos + D3DXVECTOR3(0,-5,0)`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L867) **init_declarator** `bCollision = FALSE`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L868) **init_declarator** `pDxFrame = NULL`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L869) **call_expression** `m_LandMan.IsCollision ( vPoint1, vPoint2, vCollision, bCollision, pDxFrame, FALSE )`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L871) **init_declarator** `vDropPos = pItemDrop->vPos`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L872) **assignment_expression** `vDropPos = vCollision`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L872) **if_statement** `if ( bCollision )`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L873) **assignment_expression** `vDropPos.y += 1.0f`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L877) **assignment_expression** `pNewItem->sItemClient = pItemDrop->sItemClient`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L878) **assignment_expression** `pNewItem->vPos = vDropPos`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L879) **call_expression** `D3DXMatrixTranslation ( &pNewItem->matWld, pNewItem->vPos.x, pNewItem->vPos.y, pNewItem->vPos.z )`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L883) **assignment_expression** `pNewItem->sMapID = m_sMapID`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L884) **assignment_expression** `pNewItem->dwGlobID = pItemDrop->dwGlobID`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L885) **assignment_expression** `pNewItem->dwCeID = pLandNode->dwCID`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L889) **assignment_expression** `m_ItemArray[pNewItem->dwGlobID] = pNewItem`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L890) **assignment_expression** `pNewItem->pGlobList = m_GlobItemList.ADDHEAD ( pNewItem )`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L890) **call_expression** `m_GlobItemList.ADDHEAD ( pNewItem )`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L892) **assignment_expression** `pNewItem->pQuadNode = pLandNode`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L893) **assignment_expression** `pNewItem->pCellList = pLandNode->pData->m_ItemList.ADDHEAD ( pNewItem )`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L893) **call_expression** `pLandNode->pData->m_ItemList.ADDHEAD ( pNewItem )`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L895) **init_declarator** `strFieldFile = pITEM->sBasicOp.strFieldFile`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L896) **call_expression** `std::transform ( strFieldFile.begin(), strFieldFile.end(), strFieldFile.begin(), tolower )`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L896) **call_expression** `strFieldFile.begin()`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L896) **call_expression** `strFieldFile.end()`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L898) **init_declarator** `bSIMMESH = false`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L899) **init_declarator** `bEFFECT = false`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L901) **assignment_expression** `idx = strFieldFile.find ( "<string>" )`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L901) **call_expression** `strFieldFile.find ( "<string>" )`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L902) **assignment_expression** `bSIMMESH = true`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L902) **binary_expression** `idx!=string::npos`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L902) **if_statement** `if ( idx!=string::npos )`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L904) **assignment_expression** `idx = strFieldFile.find ( "<string>" )`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L904) **call_expression** `strFieldFile.find ( "<string>" )`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L905) **assignment_expression** `bSIMMESH = true`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L905) **binary_expression** `idx!=string::npos`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L905) **if_statement** `if ( idx!=string::npos )`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L907) **assignment_expression** `idx = strFieldFile.find ( "<string>" )`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L907) **call_expression** `strFieldFile.find ( "<string>" )`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L908) **assignment_expression** `bEFFECT = true`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L908) **binary_expression** `idx!=string::npos`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L908) **if_statement** `if ( idx!=string::npos )`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L910) **assignment_expression** `pNewItem->vMax = D3DXVECTOR3(10,10,10)`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L910) **call_expression** `D3DXVECTOR3(10,10,10)`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L911) **assignment_expression** `pNewItem->vMin = D3DXVECTOR3(-10,-10,-10)`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L911) **call_expression** `D3DXVECTOR3(-10,-10,-10)`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L913) **if_statement** `if ( bSIMMESH )`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L915) **call_expression** `GLItemMan::GetInstance()`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L915) **call_expression** `GLItemMan::GetInstance().GetFieldMesh ( pNewItem->sItemClient.sNativeID )`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L915) **init_declarator** `* pSimMesh = GLItemMan::GetInstance().GetFieldMesh ( pNewItem->sItemClient.sNativeID )`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L916) **if_statement** `if ( !pSimMesh )`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L916) **unary_expression** `!pSimMesh`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L918) **call_expression** `CDebugSet::ToLogFile ( "<string>", pITEM->GetName() )`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L918) **call_expression** `pITEM->GetName()`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L922) **call_expression** `pSimMesh->GetBoundBox ( pNewItem->vMax, pNewItem->vMin )`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L925) **assignment_expression** `pNewItem->pSimMesh = pSimMesh`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L927) **if_statement** `if ( bEFFECT )`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L929) **call_expression** `DxEffSinglePropGMan::GetInstance()`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L929) **call_expression** `DxEffSinglePropGMan::GetInstance().FindEffGProp ( strFieldFile.c_str() )`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L929) **call_expression** `strFieldFile.c_str()`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L929) **init_declarator** `* pPropGroup = DxEffSinglePropGMan::GetInstance().FindEffGProp ( strFieldFile.c_str() )`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L930) **if_statement** `if ( pPropGroup )`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L932) **assignment_expression** `pNewItem->vMax = pPropGroup->m_vMax`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L933) **assignment_expression** `pNewItem->vMin = pPropGroup->m_vMin`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L936) **init_declarator** `sTARID ( CROW_ITEM, pNewItem->dwGlobID, pNewItem->vPos )`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L937) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L937) **call_expression** `DxEffGroupPlayer::GetInstance().PassiveEffect ( strFieldFile.c_str(), pNewItem->matWld, sTARID )`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L937) **call_expression** `strFieldFile.c_str()`
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L940) **call_expression** `COLLISION::MINDETECTAABB ( pNewItem->vMax, pNewItem->vMin, 1.1f, 4.0f )`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L941) **call_expression** `COLLISION::TransformAABB ( pNewItem->vMax, pNewItem->vMin, pNewItem->matWld )`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L944) **binary_expression** `pItemDrop->fAge < 0.01f`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L944) **if_statement** `if ( pItemDrop->fAge < 0.01f )`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L946) **init_declarator** `strSOUND = "<string>"`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L947) **switch_statement** `switch ( pITEM->sBasicOp.emItemType )`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L949) **case_statement** `case ITEM_ANTI_DISAPPEAR`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L950) **case_statement** `case ITEM_REVIVE`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L951) **case_statement** `case ITEM_SUIT`
- [L952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L952) **case_statement** `case ITEM_VEHICLE`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L954) **switch_statement** `switch ( pITEM->sSuitOp.emSuit )`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L956) **case_statement** `case SUIT_HEADGEAR`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L957) **case_statement** `case SUIT_UPPER`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L958) **case_statement** `case SUIT_LOWER`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L959) **case_statement** `case SUIT_HAND`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L960) **case_statement** `case SUIT_VEHICLE`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L961) **assignment_expression** `strSOUND = "<string>"`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L962) **break_statement** `break;`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L964) **case_statement** `case SUIT_FOOT`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L965) **assignment_expression** `strSOUND = "<string>"`
- [L966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L966) **break_statement** `break;`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L968) **case_statement** `case SUIT_HANDHELD`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L969) **assignment_expression** `strSOUND = "<string>"`
- [L970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L970) **break_statement** `break;`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L972) **case_statement** `case SUIT_NECK`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L973) **case_statement** `case SUIT_WRIST`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L974) **case_statement** `case SUIT_FINGER`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L975) **assignment_expression** `strSOUND = "<string>"`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L976) **break_statement** `break;`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L979) **break_statement** `break;`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L981) **case_statement** `case ITEM_SKILL`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L982) **assignment_expression** `strSOUND = "<string>"`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L983) **break_statement** `break;`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L985) **case_statement** `case ITEM_CURE`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L986) **assignment_expression** `strSOUND = "<string>"`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L987) **break_statement** `break;`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L989) **case_statement** `case ITEM_ARROW`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L990) **case_statement** `case ITEM_RECALL`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L991) **case_statement** `case ITEM_KEY`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L992) **case_statement** `case ITEM_GRINDING`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L993) **case_statement** `case ITEM_CHARM`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L994) **case_statement** `case ITEM_TICKET`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L995) **case_statement** `case ITEM_SKP_RESET`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L996) **case_statement** `case ITEM_STAT_RESET`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L997) **case_statement** `case ITEM_SKP_STAT_RESET`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L998) **case_statement** `case ITEM_BOX`
- [L999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L999) **case_statement** `case ITEM_CLEANSER`
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1000) **case_statement** `case ITEM_LOUDSPEAKER`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1001) **case_statement** `case ITEM_FIRECRACKER`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1002) **case_statement** `case ITEM_CHARACTER_CARD`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1003) **case_statement** `case ITEM_INVEN_CARD`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1004) **case_statement** `case ITEM_STORAGE_CARD`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1005) **case_statement** `case ITEM_STORAGE_CONNECT`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1006) **case_statement** `case ITEM_PREMIUMSET`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1007) **case_statement** `case ITEM_PRIVATEMARKET`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1008) **case_statement** `case ITEM_RANDOMITEM`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1009) **case_statement** `case ITEM_DISJUNCTION`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1010) **case_statement** `case ITEM_REMODEL`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1011) **case_statement** `case ITEM_GARBAGE_CARD`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1012) **case_statement** `case ITEM_TELEPORT_CARD`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1013) **case_statement** `case ITEM_BULLET`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1014) **assignment_expression** `strSOUND = "<string>"`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1015) **break_statement** `break;`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1017) **case_statement** `case ITEM_QITEM`
- [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1018) **assignment_expression** `strSOUND = "<string>"`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1019) **break_statement** `break;`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1022) **call_expression** `DxSoundLib::GetInstance()`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1022) **call_expression** `DxSoundLib::GetInstance()->PlaySound ( strSOUND )`
- [L1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1025) **return_statement** `return TRUE;`


### GLLandManClient::DropMoney — [L1028–1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1028-L1093)

`BOOL GLLandManClient::DropMoney ( LONGLONG lnAmount, D3DXVECTOR3 vPos, DWORD dwGlobID, float fAge )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1032) **call_expression** `m_LandTree.FindNode ( (int)vPos.x, (int)vPos.z )`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1032) **cast_expression** `(int)vPos.x`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1032) **cast_expression** `(int)vPos.z`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1032) **init_declarator** `* pLandNode = m_LandTree.FindNode ( (int)vPos.x, (int)vPos.z )`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1033) **if_statement** `if ( !pLandNode )`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1033) **return_statement** `return FALSE;`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1033) **unary_expression** `!pLandNode`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1037) **init_declarator** `*pNewMoney = new CMoneyClientDrop`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1037) **new_expression** `new CMoneyClientDrop`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1041) **binary_expression** `vPos + D3DXVECTOR3(0,8,0)`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1041) **call_expression** `D3DXVECTOR3(0,8,0)`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1041) **init_declarator** `vPoint1 = vPos + D3DXVECTOR3(0,8,0)`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1042) **binary_expression** `vPos + D3DXVECTOR3(0,-5,0)`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1042) **call_expression** `D3DXVECTOR3(0,-5,0)`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1042) **init_declarator** `vPoint2 = vPos + D3DXVECTOR3(0,-5,0)`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1045) **init_declarator** `bCollision = FALSE`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1046) **init_declarator** `pDxFrame = NULL`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1047) **call_expression** `m_LandMan.IsCollision ( vPoint1, vPoint2, vCollision, bCollision, pDxFrame, FALSE )`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1049) **init_declarator** `vDropPos = vPos`
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1050) **assignment_expression** `vDropPos = vCollision`
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1050) **if_statement** `if ( bCollision )`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1051) **assignment_expression** `vDropPos.y += 1.0f`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1055) **assignment_expression** `pNewMoney->fAge = fAge`
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1056) **assignment_expression** `pNewMoney->lnAmount = lnAmount`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1057) **assignment_expression** `pNewMoney->vPos = vDropPos`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1058) **call_expression** `D3DXMatrixTranslation ( &pNewMoney->matWld, pNewMoney->vPos.x, pNewMoney->vPos.y, pNewMoney->vPos.z )`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1063) **assignment_expression** `pNewMoney->sMapID = m_sMapID`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1064) **assignment_expression** `pNewMoney->dwGlobID = dwGlobID`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1065) **assignment_expression** `pNewMoney->dwCeID = pLandNode->dwCID`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1069) **assignment_expression** `m_MoneyArray[dwGlobID] = pNewMoney`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1070) **assignment_expression** `pNewMoney->pGlobList = m_GlobMoneyList.ADDHEAD ( pNewMoney )`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1070) **call_expression** `m_GlobMoneyList.ADDHEAD ( pNewMoney )`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1072) **assignment_expression** `pNewMoney->pQuadNode = pLandNode`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1073) **assignment_expression** `pNewMoney->pCellList = pLandNode->pData->m_MoneyList.ADDHEAD ( pNewMoney )`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1073) **call_expression** `pLandNode->pData->m_MoneyList.ADDHEAD ( pNewMoney )`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1075) **init_declarator** `* pMoneyMesh = NULL`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1076) **assignment_expression** `pMoneyMesh = GLItemMan::GetInstance().GetMoneyMesh ( 2 )`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1076) **binary_expression** `lnAmount>200`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1076) **call_expression** `GLItemMan::GetInstance()`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1076) **call_expression** `GLItemMan::GetInstance().GetMoneyMesh ( 2 )`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1076) **if_statement** `if ( lnAmount>200 )`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1077) **assignment_expression** `pMoneyMesh = GLItemMan::GetInstance().GetMoneyMesh ( 1 )`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1077) **binary_expression** `lnAmount>60`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1077) **call_expression** `GLItemMan::GetInstance()`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1077) **call_expression** `GLItemMan::GetInstance().GetMoneyMesh ( 1 )`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1077) **if_statement** `if ( lnAmount>60 )`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1078) **assignment_expression** `pMoneyMesh = GLItemMan::GetInstance().GetMoneyMesh ( 0 )`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1078) **call_expression** `GLItemMan::GetInstance()`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1078) **call_expression** `GLItemMan::GetInstance().GetMoneyMesh ( 0 )`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1080) **if_statement** `if ( !pMoneyMesh )`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1080) **unary_expression** `!pMoneyMesh`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1082) **call_expression** `CDebugSet::ToLogFile ( "<string>", lnAmount )`
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1085) **assignment_expression** `pNewMoney->pMoneyMesh = pMoneyMesh`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1087) **binary_expression** `fAge < 0.01f`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1087) **if_statement** `if ( fAge < 0.01f )`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1089) **call_expression** `DxSoundLib::GetInstance()`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1089) **call_expression** `DxSoundLib::GetInstance()->PlaySound ( "<string>" )`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1092) **return_statement** `return TRUE;`


### GLLandManClient::CreateAnyPet — [L1095–1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1095-L1129)

`BOOL GLLandManClient::CreateAnyPet ( PSDROPPET pDropPet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1098) **call_expression** `DropOutPet ( pDropPet->m_dwGUID )`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1098) **call_expression** `GetPet ( pDropPet->m_dwGUID )`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1098) **if_statement** `if ( GetPet ( pDropPet->m_dwGUID ) )`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1100) **binary_expression** `pDropPet->m_sMapID != m_sMapID`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1100) **if_statement** `if ( pDropPet->m_sMapID != m_sMapID )`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1100) **return_statement** `return FALSE;`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1102) **call_expression** `m_LandTree.GetNode ( pDropPet->m_dwCellID )`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1102) **init_declarator** `* pLandNode = m_LandTree.GetNode ( pDropPet->m_dwCellID )`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1103) **if_statement** `if ( !pLandNode )`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1103) **return_statement** `return FALSE;`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1103) **unary_expression** `!pLandNode`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1105) **init_declarator** `pNewPet = new GLAnyPet`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1105) **new_expression** `new GLAnyPet`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1106) **call_expression** `m_LandMan.GetNaviMesh()`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1106) **call_expression** `pNewPet->Create ( pDropPet, m_LandMan.GetNaviMesh(), m_pd3dDevice )`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1106) **init_declarator** `hr = pNewPet->Create ( pDropPet, m_LandMan.GetNaviMesh(), m_pd3dDevice )`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1107) **call_expression** `FAILED ( hr )`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1107) **if_statement** `if ( FAILED ( hr ) )`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1107) **return_statement** `return FALSE;`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1109) **call_expression** `m_PETArray.insert ( std::make_pair(pDropPet->m_dwGUID,pNewPet) )`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1109) **call_expression** `std::make_pair(pDropPet->m_dwGUID,pNewPet)`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1110) **assignment_expression** `pNewPet->m_pGlobNode = m_GlobAnyPetList.ADDHEAD ( pNewPet )`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1110) **call_expression** `m_GlobAnyPetList.ADDHEAD ( pNewPet )`
- [L1112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1112) **assignment_expression** `pNewPet->m_pQuadNode = pLandNode`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1113) **assignment_expression** `pNewPet->m_pCellNode = pLandNode->pData->m_PETList.ADDHEAD ( pNewPet )`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1113) **call_expression** `pLandNode->pData->m_PETList.ADDHEAD ( pNewPet )`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1117) **call_expression** `D3DXMatrixTranslation ( &matEffect, pDropPet->m_vPos.x, pDropPet->m_vPos.y, pDropPet->m_vPos.z )`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1119) **call_expression** `GLCONST_CHAR::strPET_GEN_EFFECT.c_str()`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1119) **init_declarator** `strGEN_EFFECT = GLCONST_CHAR::strPET_GEN_EFFECT.c_str()`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1120) **call_expression** `pNewPet->GetPosition()`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1120) **init_declarator** `sTargetID(CROW_PET,pNewPet->m_dwGUID,pNewPet->GetPosition())`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1121) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L1121–1126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1121-L1126) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( strGEN_EFFECT.c_str(), matEffect, &sTargetID )`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1123) **call_expression** `strGEN_EFFECT.c_str()`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1128) **return_statement** `return TRUE;`


### GLLandManClient::DropPet — [L1131–1152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1131-L1152)

`BOOL GLLandManClient::DropPet ( PSDROPPET pDropPet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1134) **call_expression** `DropOutPet ( pDropPet->m_dwGUID )`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1134) **call_expression** `GetPet ( pDropPet->m_dwGUID )`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1134) **if_statement** `if ( GetPet ( pDropPet->m_dwGUID ) )`
- [L1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1136) **binary_expression** `pDropPet->m_sMapID != m_sMapID`
- [L1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1136) **if_statement** `if ( pDropPet->m_sMapID != m_sMapID )`
- [L1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1136) **return_statement** `return FALSE;`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1138) **call_expression** `m_LandTree.GetNode ( pDropPet->m_dwCellID )`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1138) **init_declarator** `* pLandNode = m_LandTree.GetNode ( pDropPet->m_dwCellID )`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1139) **if_statement** `if ( !pLandNode )`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1139) **return_statement** `return FALSE;`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1139) **unary_expression** `!pLandNode`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1141) **init_declarator** `pNewPet = new GLAnyPet`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1141) **new_expression** `new GLAnyPet`
- [L1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1142) **call_expression** `m_LandMan.GetNaviMesh()`
- [L1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1142) **call_expression** `pNewPet->Create ( pDropPet, m_LandMan.GetNaviMesh(), m_pd3dDevice )`
- [L1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1142) **init_declarator** `hr = pNewPet->Create ( pDropPet, m_LandMan.GetNaviMesh(), m_pd3dDevice )`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1143) **call_expression** `FAILED ( hr )`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1143) **if_statement** `if ( FAILED ( hr ) )`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1143) **return_statement** `return FALSE;`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1145) **call_expression** `m_PETArray.insert ( std::make_pair(pDropPet->m_dwGUID,pNewPet) )`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1145) **call_expression** `std::make_pair(pDropPet->m_dwGUID,pNewPet)`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1146) **assignment_expression** `pNewPet->m_pGlobNode = m_GlobAnyPetList.ADDHEAD ( pNewPet )`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1146) **call_expression** `m_GlobAnyPetList.ADDHEAD ( pNewPet )`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1148) **assignment_expression** `pNewPet->m_pQuadNode = pLandNode`
- [L1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1149) **assignment_expression** `pNewPet->m_pCellNode = pLandNode->pData->m_PETList.ADDHEAD ( pNewPet )`
- [L1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1149) **call_expression** `pLandNode->pData->m_PETList.ADDHEAD ( pNewPet )`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1151) **return_statement** `return TRUE;`


### GLLandManClient::DropOutPet — [L1154–1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1154-L1180)

`BOOL GLLandManClient::DropOutPet ( DWORD dwGUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1156) **call_expression** `GetPet ( dwGUID )`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1156) **if_statement** `if ( !GetPet ( dwGUID ) )`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1156) **return_statement** `return FALSE;`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1156) **unary_expression** `!GetPet ( dwGUID )`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1158) **call_expression** `GetPet ( dwGUID )`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1158) **init_declarator** `pPet = GetPet ( dwGUID )`
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1160) **call_expression** `m_PETArray.find(dwGUID)`
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1160) **init_declarator** `iter = m_PETArray.find(dwGUID)`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1161) **binary_expression** `m_PETArray.end() != iter`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1161) **call_expression** `m_PETArray.end()`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1161) **call_expression** `m_PETArray.erase( iter )`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1161) **if_statement** `if ( m_PETArray.end() != iter )`
- [L1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1165) **if_statement** `if ( pPet->m_pGlobNode )`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1166) **call_expression** `m_GlobAnyPetList.DELNODE ( pPet->m_pGlobNode )`
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1170) **init_declarator** `* pLandNode = pPet->m_pQuadNode`
- [L1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1172) **if_statement** `if ( pPet->m_pCellNode )`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1173) **call_expression** `pLandNode->pData->m_PETList.DELNODE ( pPet->m_pCellNode )`
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1177) **call_expression** `SAFE_DELETE(pPet)`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1179) **return_statement** `return TRUE;`


### GLLandManClient::CreateAnySummon — [L1182–1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1182-L1203)

`BOOL GLLandManClient::CreateAnySummon ( PSDROPSUMMON pDropSummon )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1185) **call_expression** `DropOutSummon ( pDropSummon->m_dwGUID )`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1185) **call_expression** `GetSummon ( pDropSummon->m_dwGUID )`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1185) **if_statement** `if ( GetSummon ( pDropSummon->m_dwGUID ) )`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1187) **binary_expression** `pDropSummon->m_sMapID != m_sMapID`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1187) **if_statement** `if ( pDropSummon->m_sMapID != m_sMapID )`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1187) **return_statement** `return FALSE;`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1189) **call_expression** `m_LandTree.GetNode ( pDropSummon->m_dwCellID )`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1189) **init_declarator** `* pLandNode = m_LandTree.GetNode ( pDropSummon->m_dwCellID )`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1190) **if_statement** `if ( !pLandNode )`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1190) **return_statement** `return FALSE;`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1190) **unary_expression** `!pLandNode`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1192) **init_declarator** `pNewSummon = new GLAnySummon`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1192) **new_expression** `new GLAnySummon`
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1193) **call_expression** `m_LandMan.GetNaviMesh()`
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1193) **call_expression** `pNewSummon->Create ( pDropSummon, m_LandMan.GetNaviMesh(), m_pd3dDevice )`
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1193) **init_declarator** `hr = pNewSummon->Create ( pDropSummon, m_LandMan.GetNaviMesh(), m_pd3dDevice )`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1194) **call_expression** `FAILED ( hr )`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1194) **if_statement** `if ( FAILED ( hr ) )`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1194) **return_statement** `return FALSE;`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1196) **call_expression** `m_SummonArray.insert ( std::make_pair(pDropSummon->m_dwGUID,pNewSummon) )`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1196) **call_expression** `std::make_pair(pDropSummon->m_dwGUID,pNewSummon)`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1197) **assignment_expression** `pNewSummon->m_pGlobNode = m_GlobAnySummonList.ADDHEAD ( pNewSummon )`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1197) **call_expression** `m_GlobAnySummonList.ADDHEAD ( pNewSummon )`
- [L1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1199) **assignment_expression** `pNewSummon->m_pQuadNode = pLandNode`
- [L1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1200) **assignment_expression** `pNewSummon->m_pCellNode = pLandNode->pData->m_SummonList.ADDHEAD ( pNewSummon )`
- [L1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1200) **call_expression** `pLandNode->pData->m_SummonList.ADDHEAD ( pNewSummon )`
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1202) **return_statement** `return TRUE;`


### GLLandManClient::DropSummon — [L1205–1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1205-L1226)

`BOOL GLLandManClient::DropSummon ( PSDROPSUMMON pDropSummon )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1208) **call_expression** `DropOutSummon ( pDropSummon->m_dwGUID )`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1208) **call_expression** `GetSummon ( pDropSummon->m_dwGUID )`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1208) **if_statement** `if ( GetSummon ( pDropSummon->m_dwGUID ) )`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1210) **binary_expression** `pDropSummon->m_sMapID != m_sMapID`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1210) **if_statement** `if ( pDropSummon->m_sMapID != m_sMapID )`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1210) **return_statement** `return FALSE;`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1212) **call_expression** `m_LandTree.GetNode ( pDropSummon->m_dwCellID )`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1212) **init_declarator** `* pLandNode = m_LandTree.GetNode ( pDropSummon->m_dwCellID )`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1213) **if_statement** `if ( !pLandNode )`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1213) **return_statement** `return FALSE;`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1213) **unary_expression** `!pLandNode`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1215) **init_declarator** `pNewSummon = new GLAnySummon`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1215) **new_expression** `new GLAnySummon`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1216) **call_expression** `m_LandMan.GetNaviMesh()`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1216) **call_expression** `pNewSummon->Create ( pDropSummon, m_LandMan.GetNaviMesh(), m_pd3dDevice )`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1216) **init_declarator** `hr = pNewSummon->Create ( pDropSummon, m_LandMan.GetNaviMesh(), m_pd3dDevice )`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1217) **call_expression** `FAILED ( hr )`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1217) **if_statement** `if ( FAILED ( hr ) )`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1217) **return_statement** `return FALSE;`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1219) **call_expression** `m_SummonArray.insert ( std::make_pair(pDropSummon->m_dwGUID,pNewSummon) )`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1219) **call_expression** `std::make_pair(pDropSummon->m_dwGUID,pNewSummon)`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1220) **assignment_expression** `pNewSummon->m_pGlobNode = m_GlobAnySummonList.ADDHEAD ( pNewSummon )`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1220) **call_expression** `m_GlobAnySummonList.ADDHEAD ( pNewSummon )`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1222) **assignment_expression** `pNewSummon->m_pQuadNode = pLandNode`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1223) **assignment_expression** `pNewSummon->m_pCellNode = pLandNode->pData->m_SummonList.ADDHEAD ( pNewSummon )`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1223) **call_expression** `pLandNode->pData->m_SummonList.ADDHEAD ( pNewSummon )`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1225) **return_statement** `return TRUE;`


### GLLandManClient::DropOutSummon — [L1228–1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1228-L1254)

`BOOL GLLandManClient::DropOutSummon ( DWORD dwGUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1230) **call_expression** `GetSummon ( dwGUID )`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1230) **if_statement** `if ( !GetSummon ( dwGUID ) )`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1230) **return_statement** `return FALSE;`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1230) **unary_expression** `!GetSummon ( dwGUID )`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1232) **call_expression** `GetSummon ( dwGUID )`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1232) **init_declarator** `pSummon = GetSummon ( dwGUID )`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1234) **call_expression** `m_SummonArray.find(dwGUID)`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1234) **init_declarator** `iter = m_SummonArray.find(dwGUID)`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1235) **binary_expression** `m_SummonArray.end() != iter`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1235) **call_expression** `m_SummonArray.end()`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1235) **call_expression** `m_SummonArray.erase( iter )`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1235) **if_statement** `if ( m_SummonArray.end() != iter )`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1239) **if_statement** `if ( pSummon->m_pGlobNode )`
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1240) **call_expression** `m_GlobAnySummonList.DELNODE ( pSummon->m_pGlobNode )`
- [L1244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1244) **init_declarator** `* pLandNode = pSummon->m_pQuadNode`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1246) **if_statement** `if ( pSummon->m_pCellNode )`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1247) **call_expression** `pLandNode->pData->m_SummonList.DELNODE ( pSummon->m_pCellNode )`
- [L1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1251) **call_expression** `SAFE_DELETE(pSummon)`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1253) **return_statement** `return TRUE;`


### GLLandManClient::DropCrow — [L1256–1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1256-L1307)

`BOOL GLLandManClient::DropCrow ( SDROP_CROW *pCrowDrop )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1258) **init_declarator** `hr=S_OK`
- [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1260) **if_statement** `if( !pCrowDrop )`
- [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1260) **return_statement** `return FALSE;`
- [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1260) **unary_expression** `!pCrowDrop`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1262) **binary_expression** `pCrowDrop->sMapID != m_sMapID`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1262) **if_statement** `if ( pCrowDrop->sMapID != m_sMapID )`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1262) **return_statement** `return E_FAIL;`
- [L1266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1266) **call_expression** `m_LandTree.GetNode ( pCrowDrop->dwCeID )`
- [L1266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1266) **init_declarator** `* pLandNode = m_LandTree.GetNode ( pCrowDrop->dwCeID )`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1267) **if_statement** `if ( !pLandNode )`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1267) **return_statement** `return FALSE;`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1267) **unary_expression** `!pLandNode`
- [L1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1271) **init_declarator** `*pNewCrow = new GLCrowClient`
- [L1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1271) **new_expression** `new GLCrowClient`
- [L1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1272) **assignment_expression** `hr = pNewCrow->CreateCrow ( this, pCrowDrop, m_pd3dDevice )`
- [L1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1272) **call_expression** `pNewCrow->CreateCrow ( this, pCrowDrop, m_pd3dDevice )`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1273) **call_expression** `FAILED(hr)`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1273) **if_statement** `if ( FAILED(hr) )`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1273) **return_statement** `return FALSE;`
- [L1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1277) **assignment_expression** `pNewCrow->m_dwGlobID = pCrowDrop->dwGlobID`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1278) **assignment_expression** `pNewCrow->m_dwCeID = pLandNode->dwCID`
- [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1282) **assignment_expression** `m_CROWArray[pCrowDrop->dwGlobID] = pNewCrow`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1283) **assignment_expression** `pNewCrow->m_pGlobNode = m_GlobCROWList.ADDHEAD ( pNewCrow )`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1283) **call_expression** `m_GlobCROWList.ADDHEAD ( pNewCrow )`
- [L1285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1285) **assignment_expression** `pNewCrow->m_pQuadNode = pLandNode`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1286) **assignment_expression** `pNewCrow->m_pCellNode = pLandNode->pData->m_CROWList.ADDHEAD ( pNewCrow )`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1286) **call_expression** `pLandNode->pData->m_CROWList.ADDHEAD ( pNewCrow )`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1289) **binary_expression** `pNewCrow->m_pCrowData->m_emCrow == CROW_NPC`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1289) **if_statement** `if ( pNewCrow->m_pCrowData->m_emCrow == CROW_NPC )`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1291) **call_expression** `GLGaeaClient::GetInstance()`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1291) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1291) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->IsNpcQuest( pNewCrow->m_dwGlobID )`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1291) **init_declarator** `bHaveQuest = GLGaeaClient::GetInstance().GetCharacter()->IsNpcQuest( pNewCrow->m_dwGlobID )`
- [L1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1292) **if_statement** `if ( bHaveQuest )`
- [L1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1294) **call_expression** `pNewCrow->GetPosition()`
- [L1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1294) **init_declarator** `sTARID ( CROW_NPC, pNewCrow->m_dwGlobID, pNewCrow->GetPosition() )`
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1295) **call_expression** `DxEffExtra::GetInstance()`
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1295) **call_expression** `DxEffExtra::GetInstance().FindPassiveEffect( GLCONST_CHAR::strCOMPLETE_NPC_EFFECT.c_str(), sTARID )`
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1295) **call_expression** `GLCONST_CHAR::strCOMPLETE_NPC_EFFECT.c_str()`
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1295) **init_declarator** `bExisting = DxEffExtra::GetInstance().FindPassiveEffect( GLCONST_CHAR::strCOMPLETE_NPC_EFFECT.c_str(), sTARID )`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1296) **if_statement** `if ( !bExisting )`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1296) **unary_expression** `!bExisting`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1299) **call_expression** `D3DXMatrixTranslation ( &matTrans, pNewCrow->GetPosition().x, pNewCrow->GetPosition().y, pNewCrow->GetPosition().z )`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1299) **call_expression** `pNewCrow->GetPosition()`
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1300) **assignment_expression** `matTrans._42 += pNewCrow->GetSkinHeight()`
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1300) **call_expression** `pNewCrow->GetSkinHeight()`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1301) **call_expression** `DxEffExtra::GetInstance()`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1301) **call_expression** `DxEffExtra::GetInstance().PassiveEffect ( GLCONST_CHAR::strCOMPLETE_NPC_EFFECT.c_str(), matTrans, sTARID )`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1301) **call_expression** `GLCONST_CHAR::strCOMPLETE_NPC_EFFECT.c_str()`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1306) **return_statement** `return TRUE;`


### GLLandManClient::DropMaterial — [L1309–1342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1309-L1342)

`BOOL GLLandManClient::DropMaterial ( SDROP_MATERIAL *pCrowDrop )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1311) **init_declarator** `hr=S_OK`
- [L1313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1313) **if_statement** `if( !pCrowDrop )`
- [L1313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1313) **return_statement** `return FALSE;`
- [L1313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1313) **unary_expression** `!pCrowDrop`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1315) **binary_expression** `pCrowDrop->sMapID != m_sMapID`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1315) **if_statement** `if ( pCrowDrop->sMapID != m_sMapID )`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1315) **return_statement** `return E_FAIL;`
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1319) **call_expression** `m_LandTree.GetNode ( pCrowDrop->dwCeID )`
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1319) **init_declarator** `* pLandNode = m_LandTree.GetNode ( pCrowDrop->dwCeID )`
- [L1320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1320) **if_statement** `if ( !pLandNode )`
- [L1320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1320) **return_statement** `return FALSE;`
- [L1320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1320) **unary_expression** `!pLandNode`
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1324) **init_declarator** `*pNewMaterial = new GLMaterialClient`
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1324) **new_expression** `new GLMaterialClient`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1325) **assignment_expression** `hr = pNewMaterial->CreateMaterial ( this, pCrowDrop, m_pd3dDevice )`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1325) **call_expression** `pNewMaterial->CreateMaterial ( this, pCrowDrop, m_pd3dDevice )`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1326) **call_expression** `FAILED(hr)`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1326) **if_statement** `if ( FAILED(hr) )`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1326) **return_statement** `return FALSE;`
- [L1330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1330) **assignment_expression** `pNewMaterial->m_dwGlobID = pCrowDrop->dwGlobID`
- [L1331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1331) **assignment_expression** `pNewMaterial->m_dwCeID = pLandNode->dwCID`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1335) **assignment_expression** `m_MaterialArray[pCrowDrop->dwGlobID] = pNewMaterial`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1336) **assignment_expression** `pNewMaterial->m_pGlobNode = m_GlobMaterialList.ADDHEAD ( pNewMaterial )`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1336) **call_expression** `m_GlobMaterialList.ADDHEAD ( pNewMaterial )`
- [L1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1338) **assignment_expression** `pNewMaterial->m_pQuadNode = pLandNode`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1339) **assignment_expression** `pNewMaterial->m_pCellNode = pLandNode->pData->m_MaterailList.ADDHEAD ( pNewMaterial )`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1339) **call_expression** `pLandNode->pData->m_MaterailList.ADDHEAD ( pNewMaterial )`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1341) **return_statement** `return TRUE;`


### GLLandManClient::DropChar — [L1344–1391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1344-L1391)

`BOOL GLLandManClient::DropChar ( SDROP_CHAR *pCharDrop )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1346) **init_declarator** `hr=S_OK`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1348) **if_statement** `if( !pCharDrop )`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1348) **return_statement** `return FALSE;`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1348) **unary_expression** `!pCharDrop`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1350) **binary_expression** `pCharDrop->sMapID != m_sMapID`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1350) **if_statement** `if ( pCharDrop->sMapID != m_sMapID )`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1350) **return_statement** `return E_FAIL;`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1354) **call_expression** `FindChar(pCharDrop->dwGaeaID)`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1354) **if_statement** `if ( FindChar(pCharDrop->dwGaeaID) )`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1358) **call_expression** `DropOutChar ( pCharDrop->dwGaeaID )`
- [L1363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1363) **call_expression** `m_LandTree.GetNode ( pCharDrop->dwCeID )`
- [L1363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1363) **init_declarator** `* pLandNode = m_LandTree.GetNode ( pCharDrop->dwCeID )`
- [L1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1364) **if_statement** `if ( !pLandNode )`
- [L1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1364) **return_statement** `return FALSE;`
- [L1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1364) **unary_expression** `!pLandNode`
- [L1368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1368) **init_declarator** `*pNewChar = new GLCharClient`
- [L1368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1368) **new_expression** `new GLCharClient`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1369) **assignment_expression** `hr = pNewChar->Create ( this, pCharDrop, m_pd3dDevice )`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1369) **call_expression** `pNewChar->Create ( this, pCharDrop, m_pd3dDevice )`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1370) **call_expression** `FAILED(hr)`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1370) **if_statement** `if ( FAILED(hr) )`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1370) **return_statement** `return FALSE;`
- [L1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1374) **assignment_expression** `pNewChar->m_dwGaeaID = pCharDrop->dwGaeaID`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1375) **assignment_expression** `pNewChar->m_dwCeID = pLandNode->dwCID`
- [L1379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1379) **call_expression** `m_PCArray.insert ( std::make_pair(pNewChar->m_dwGaeaID,pNewChar) )`
- [L1379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1379) **call_expression** `std::make_pair(pNewChar->m_dwGaeaID,pNewChar)`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1383) **call_expression** `m_mapPC.insert ( std::make_pair(pNewChar->GetCharData().szName,pNewChar) )`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1383) **call_expression** `pNewChar->GetCharData()`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1383) **call_expression** `std::make_pair(pNewChar->GetCharData().szName,pNewChar)`
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1385) **assignment_expression** `pNewChar->m_pGlobNode = m_GlobPCList.ADDHEAD ( pNewChar )`
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1385) **call_expression** `m_GlobPCList.ADDHEAD ( pNewChar )`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1387) **assignment_expression** `pNewChar->m_pQuadNode = pLandNode`
- [L1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1388) **assignment_expression** `pNewChar->m_pCellNode = pLandNode->pData->m_PCList.ADDHEAD ( pNewChar )`
- [L1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1388) **call_expression** `pLandNode->pData->m_PCList.ADDHEAD ( pNewChar )`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1390) **return_statement** `return TRUE;`


### GLLandManClient::DropOutItem — [L1393–1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1393-L1424)

`BOOL GLLandManClient::DropOutItem ( DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1395) **binary_expression** `dwGlobID<MAXITEM`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1395) **call_expression** `GASSERT ( dwGlobID<MAXITEM )`
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1396) **binary_expression** `m_ItemArray[dwGlobID] == NULL`
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1396) **if_statement** `if ( m_ItemArray[dwGlobID] == NULL )`
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1396) **return_statement** `return FALSE;`
- [L1398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1398) **init_declarator** `pItemDrop = m_ItemArray[dwGlobID]`
- [L1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1399) **assignment_expression** `m_ItemArray[dwGlobID] = NULL`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1403) **if_statement** `if ( pItemDrop->pGlobList )`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1404) **call_expression** `m_GlobItemList.DELNODE ( pItemDrop->pGlobList )`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1408) **init_declarator** `* pLandNode = pItemDrop->pQuadNode`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1409) **if_statement** `if ( pItemDrop->pCellList )`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1410) **call_expression** `pLandNode->pData->m_ItemList.DELNODE ( pItemDrop->pCellList )`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1413) **init_declarator** `sTARID ( CROW_ITEM, pItemDrop->dwGlobID, pItemDrop->vPos )`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1414) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1414) **call_expression** `DxEffGroupPlayer::GetInstance().DeletePassiveEffect ( sTARID )`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1416) **if_statement** `if ( RANPARAM::bMineEffect )`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1417) **call_expression** `DxEffExtra::GetInstance()`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1417) **call_expression** `DxEffExtra::GetInstance().DeletePassiveEffect ( sTARID )`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1421) **call_expression** `SAFE_DELETE(pItemDrop)`
- [L1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1423) **return_statement** `return TRUE;`


### GLLandManClient::DropOutMoney — [L1426–1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1426-L1461)

`BOOL GLLandManClient::DropOutMoney ( DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1429) **binary_expression** `dwGlobID >= MAXMONEY`
- [L1429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1429) **if_statement** `if ( dwGlobID >= MAXMONEY )`
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1431) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1432) **return_statement** `return FALSE;`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1434) **binary_expression** `m_MoneyArray[dwGlobID] == NULL`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1434) **if_statement** `if ( m_MoneyArray[dwGlobID] == NULL )`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1434) **return_statement** `return FALSE;`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1436) **init_declarator** `pMoneyDrop = m_MoneyArray[dwGlobID]`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1437) **assignment_expression** `m_MoneyArray[dwGlobID] = NULL`
- [L1441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1441) **if_statement** `if ( pMoneyDrop->pGlobList )`
- [L1442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1442) **call_expression** `m_GlobMoneyList.DELNODE ( pMoneyDrop->pGlobList )`
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1446) **init_declarator** `* pLandNode = pMoneyDrop->pQuadNode`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1447) **if_statement** `if ( pMoneyDrop->pCellList )`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1448) **call_expression** `pLandNode->pData->m_MoneyList.DELNODE ( pMoneyDrop->pCellList )`
- [L1450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1450) **if_statement** `if ( RANPARAM::bMineEffect )`
- [L1452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1452) **init_declarator** `sTARID ( CROW_MONEY, pMoneyDrop->dwGlobID, pMoneyDrop->vPos )`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1453) **call_expression** `DxEffExtra::GetInstance()`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1453) **call_expression** `DxEffExtra::GetInstance().DeletePassiveEffect ( sTARID )`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1458) **call_expression** `SAFE_DELETE(pMoneyDrop)`
- [L1460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1460) **return_statement** `return TRUE;`


### GLLandManClient::DropOutCrow — [L1463–1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1463-L1493)

`BOOL GLLandManClient::DropOutCrow ( DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1465) **binary_expression** `dwGlobID<MAXCROW`
- [L1465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1465) **call_expression** `GASSERT ( dwGlobID<MAXCROW )`
- [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1466) **binary_expression** `m_CROWArray[dwGlobID] == NULL`
- [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1466) **if_statement** `if ( m_CROWArray[dwGlobID] == NULL )`
- [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1466) **return_statement** `return FALSE;`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1468) **init_declarator** `pCrow = m_CROWArray[dwGlobID]`
- [L1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1469) **assignment_expression** `m_CROWArray[dwGlobID] = NULL`
- [L1473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1473) **if_statement** `if ( pCrow->m_pGlobNode )`
- [L1474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1474) **call_expression** `m_GlobCROWList.DELNODE ( pCrow->m_pGlobNode )`
- [L1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1478) **init_declarator** `* pLandNode = pCrow->m_pQuadNode`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1480) **if_statement** `if ( pCrow->m_pCellNode )`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1481) **call_expression** `pLandNode->pData->m_CROWList.DELNODE ( pCrow->m_pCellNode )`
- [L1483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1483) **binary_expression** `pCrow->m_pCrowData->m_emCrow == CROW_NPC`
- [L1483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1483) **if_statement** `if ( pCrow->m_pCrowData->m_emCrow == CROW_NPC )`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1485) **call_expression** `pCrow->GetPosition()`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1485) **init_declarator** `sTARID ( CROW_NPC, pCrow->m_dwGlobID, pCrow->GetPosition() )`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1486) **call_expression** `DxEffExtra::GetInstance()`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1486) **call_expression** `DxEffExtra::GetInstance().DeletePassiveEffect ( GLCONST_CHAR::strCOMPLETE_NPC_EFFECT.c_str(),sTARID )`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1486) **call_expression** `GLCONST_CHAR::strCOMPLETE_NPC_EFFECT.c_str()`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1490) **call_expression** `SAFE_DELETE(pCrow)`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1492) **return_statement** `return TRUE;`


### GLLandManClient::DropOutMaterial — [L1495–1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1495-L1520)

`BOOL GLLandManClient::DropOutMaterial ( DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1497) **binary_expression** `dwGlobID<MAXCROW`
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1497) **call_expression** `GASSERT ( dwGlobID<MAXCROW )`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1498) **binary_expression** `m_MaterialArray[dwGlobID] == NULL`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1498) **if_statement** `if ( m_MaterialArray[dwGlobID] == NULL )`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1498) **return_statement** `return FALSE;`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1500) **init_declarator** `pMaterial = m_MaterialArray[dwGlobID]`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1501) **assignment_expression** `m_MaterialArray[dwGlobID] = NULL`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1505) **if_statement** `if ( pMaterial->m_pGlobNode )`
- [L1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1506) **call_expression** `m_GlobMaterialList.DELNODE ( pMaterial->m_pGlobNode )`
- [L1510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1510) **init_declarator** `* pLandNode = pMaterial->m_pQuadNode`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1512) **if_statement** `if ( pMaterial->m_pCellNode )`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1513) **call_expression** `pLandNode->pData->m_MaterailList.DELNODE ( pMaterial->m_pCellNode )`
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1517) **call_expression** `SAFE_DELETE(pMaterial)`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1519) **return_statement** `return TRUE;`


### GLLandManClient::DropOutChar — [L1522–1579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1522-L1579)

`BOOL GLLandManClient::DropOutChar ( DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1524) **call_expression** `FindChar(dwGlobID)`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1524) **if_statement** `if ( !FindChar(dwGlobID) )`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1524) **return_statement** `return FALSE;`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1524) **unary_expression** `!FindChar(dwGlobID)`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1526) **call_expression** `FindChar(dwGlobID)`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1526) **init_declarator** `* pChar = FindChar(dwGlobID)`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1531) **call_expression** `m_PCArray.find(dwGlobID)`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1531) **init_declarator** `iter = m_PCArray.find(dwGlobID)`
- [L1532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1532) **binary_expression** `m_PCArray.end()!=iter`
- [L1532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1532) **call_expression** `m_PCArray.end()`
- [L1532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1532) **if_statement** `if ( m_PCArray.end()!=iter )`
- [L1534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1534) **call_expression** `m_PCArray.erase( iter )`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1541) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1549) **call_expression** `m_mapPC.find ( pChar->GetCharData().szName )`
- [L1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1549) **call_expression** `pChar->GetCharData()`
- [L1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1549) **init_declarator** `iter = m_mapPC.find ( pChar->GetCharData().szName )`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1550) **binary_expression** `m_mapPC.end()!=iter`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1550) **call_expression** `m_mapPC.end()`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1550) **if_statement** `if ( m_mapPC.end()!=iter )`
- [L1552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1552) **call_expression** `m_mapPC.erase( iter )`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1559) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L1566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1566) **if_statement** `if ( pChar->m_pGlobNode )`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1567) **call_expression** `m_GlobPCList.DELNODE ( pChar->m_pGlobNode )`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1571) **binary_expression** `pChar->m_pQuadNode && pChar->m_pCellNode`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1571) **if_statement** `if ( pChar->m_pQuadNode && pChar->m_pCellNode )`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1572) **call_expression** `pChar->m_pQuadNode->pData->m_PCList.DELNODE ( pChar->m_pCellNode )`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1576) **call_expression** `SAFE_DELETE(pChar)`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1578) **return_statement** `return TRUE;`


### GLLandManClient::FindChar — [L1581–1587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1581-L1587)

`PGLCHARCLIENT GLLandManClient::FindChar ( std::string strName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1583) **call_expression** `m_mapPC.find ( strName )`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1583) **init_declarator** `iter = m_mapPC.find ( strName )`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1584) **binary_expression** `m_mapPC.end()!=iter`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1584) **call_expression** `m_mapPC.end()`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1584) **if_statement** `if ( m_mapPC.end()!=iter )`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1584) **return_statement** `return (*iter).second;`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1586) **return_statement** `return NULL;`


### GLLandManClient::FindChar — [L1589–1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1589-L1595)

`PGLCHARCLIENT GLLandManClient::FindChar ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1591) **call_expression** `m_PCArray.find ( dwID )`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1591) **init_declarator** `iter = m_PCArray.find ( dwID )`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1592) **binary_expression** `m_PCArray.end()!=iter`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1592) **call_expression** `m_PCArray.end()`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1592) **if_statement** `if ( m_PCArray.end()!=iter )`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1592) **return_statement** `return (*iter).second;`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1594) **return_statement** `return NULL;`


### GLLandManClient::GetTargetBodyRadius — [L1597–1629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1597-L1629)

`WORD GLLandManClient::GetTargetBodyRadius ( const STARGETID &sTargetID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1600) **binary_expression** `sTargetID.emCrow == CROW_PC`
- [L1600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1600) **if_statement** `if ( sTargetID.emCrow == CROW_PC )`
- [L1602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1602) **call_expression** `GetChar ( sTargetID.dwID )`
- [L1602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1602) **init_declarator** `pChar = GetChar ( sTargetID.dwID )`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1603) **call_expression** `pChar->GETBODYRADIUS()`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1603) **if_statement** `if ( pChar )`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1603) **return_statement** `return pChar->GETBODYRADIUS();`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1605) **binary_expression** `sTargetID.emCrow == CROW_MOB`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1605) **binary_expression** `sTargetID.emCrow == CROW_NPC`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1605) **binary_expression** `sTargetID.emCrow == CROW_NPC \|\| sTargetID.emCrow == CROW_MOB`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1605) **if_statement** `if ( sTargetID.emCrow == CROW_NPC \|\| sTargetID.emCrow == CROW_MOB )`
- [L1607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1607) **call_expression** `GetCrow ( sTargetID.dwID )`
- [L1607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1607) **init_declarator** `pCrow = GetCrow ( sTargetID.dwID )`
- [L1608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1608) **call_expression** `pCrow->GETBODYRADIUS()`
- [L1608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1608) **if_statement** `if ( pCrow )`
- [L1608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1608) **return_statement** `return pCrow->GETBODYRADIUS();`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1610) **binary_expression** `sTargetID.emCrow == CROW_MATERIAL`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1610) **if_statement** `if ( sTargetID.emCrow == CROW_MATERIAL )`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1612) **call_expression** `GetMaterial ( sTargetID.dwID )`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1612) **init_declarator** `pMaterial = GetMaterial ( sTargetID.dwID )`
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1613) **call_expression** `pMaterial->GetBodyRadius()`
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1613) **if_statement** `if ( pMaterial )`
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1613) **return_statement** `return pMaterial->GetBodyRadius();`
- [L1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1615) **binary_expression** `sTargetID.emCrow == CROW_PET`
- [L1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1615) **if_statement** `if( sTargetID.emCrow == CROW_PET ) // PetData`
- [L1618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1618) **binary_expression** `sTargetID.emCrow == CROW_SUMMON`
- [L1618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1618) **if_statement** `if( sTargetID.emCrow == CROW_SUMMON ) // SummonData`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1620) **call_expression** `GetSummon ( sTargetID.dwID )`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1620) **init_declarator** `pSummon = GetSummon ( sTargetID.dwID )`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1621) **call_expression** `pSummon->GETBODYRADIUS()`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1621) **if_statement** `if ( pSummon )`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1621) **return_statement** `return pSummon->GETBODYRADIUS();`
- [L1625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1625) **binary_expression** `0&&"<string>"`
- [L1625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1625) **call_expression** `GASSERT(0&&"<string>" )`
- [L1628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1628) **call_expression** `WORD(0xFFFF)`
- [L1628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1628) **return_statement** `return WORD(0xFFFF);`


### GLLandManClient::ClearDropObj — [L1631–1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1631-L1667)

`HRESULT GLLandManClient::ClearDropObj ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1633) **init_declarator** `i=0`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1634) **assignment_expression** `i=0`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1634) **binary_expression** `i<MAXITEM`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1634) **call_expression** `DropOutItem(i)`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1634) **for_statement** `for ( i=0; i<MAXITEM; ++i )`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1634) **update_expression** `++i`
- [L1635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1635) **assignment_expression** `i=0`
- [L1635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1635) **binary_expression** `i<MAXMONEY`
- [L1635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1635) **call_expression** `DropOutMoney(i)`
- [L1635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1635) **for_statement** `for ( i=0; i<MAXMONEY; ++i )`
- [L1635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1635) **update_expression** `++i`
- [L1636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1636) **assignment_expression** `i=0`
- [L1636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1636) **binary_expression** `i<MAXCROW`
- [L1636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1636) **call_expression** `DropOutCrow(i)`
- [L1636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1636) **for_statement** `for ( i=0; i<MAXCROW; ++i )`
- [L1636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1636) **update_expression** `++i`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1637) **assignment_expression** `i=0`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1637) **binary_expression** `i<MAXCROW`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1637) **call_expression** `DropOutMaterial(i)`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1637) **for_statement** `for ( i=0; i<MAXCROW; ++i )`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1637) **update_expression** `++i`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1640) **call_expression** `m_PCArray.begin()`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1640) **init_declarator** `iter = m_PCArray.begin()`
- [L1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1641) **call_expression** `m_PCArray.end()`
- [L1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1641) **init_declarator** `iter_end = m_PCArray.end()`
- [L1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1642) **binary_expression** `iter!=iter_end`
- [L1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1642) **for_statement** `for ( ; iter!=iter_end; )`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1644) **assignment_expression** `iter_del = iter++`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1644) **update_expression** `iter++`
- [L1645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1645) **call_expression** `DropOutChar ( (*iter_del).first )`
- [L1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1649) **call_expression** `m_PETArray.begin()`
- [L1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1649) **init_declarator** `iterPet = m_PETArray.begin()`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1650) **call_expression** `m_PETArray.end()`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1650) **init_declarator** `iterPet_end = m_PETArray.end()`
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1651) **binary_expression** `iterPet!=iterPet_end`
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1651) **for_statement** `for ( ; iterPet!=iterPet_end; )`
- [L1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1653) **assignment_expression** `iterPet_del = iterPet++`
- [L1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1653) **update_expression** `iterPet++`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1654) **call_expression** `DropOutPet ( (*iterPet_del).first )`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1658) **call_expression** `m_SummonArray.begin()`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1658) **init_declarator** `iterSummon = m_SummonArray.begin()`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1659) **call_expression** `m_SummonArray.end()`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1659) **init_declarator** `iterSummon_end = m_SummonArray.end()`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1660) **binary_expression** `iterSummon!=iterSummon_end`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1660) **for_statement** `for ( ; iterSummon!=iterSummon_end; )`
- [L1662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1662) **assignment_expression** `iterSummon_del = iterSummon++`
- [L1662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1662) **update_expression** `iterSummon++`
- [L1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1663) **call_expression** `DropOutSummon ( (*iterSummon_del).first )`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1666) **return_statement** `return S_OK;`


### GLLandManClient::DisplayAllUser — [L1669–1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1669-L1681)

`void GLLandManClient::DisplayAllUser ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1671) **call_expression** `m_PCArray.begin()`
- [L1671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1671) **init_declarator** `iter = m_PCArray.begin()`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1672) **call_expression** `m_PCArray.end()`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1672) **init_declarator** `iter_end = m_PCArray.end()`
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1674) **binary_expression** `iter!=iter_end`
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1674) **for_statement** `for ( ; iter!=iter_end; )`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1676) **init_declarator** `pChar = iter->second`
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1677) **call_expression** `CInnerInterface::GetInstance()`
- [L1677–1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1677-L1678) **call_expression** `CInnerInterface::GetInstance().PrintConsoleText ( "<string>", pChar->m_strName.c_str(), pChar->GetCharData().dwCharID )`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1678) **call_expression** `pChar->GetCharData()`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1678) **call_expression** `pChar->m_strName.c_str()`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1679) **update_expression** `++iter`


### GLLandManClient::ChangeCharMap — [L1683–1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1683-L1696)

`BOOL GLLandManClient::ChangeCharMap ( char* szOldName, char* szNewName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1685) **call_expression** `m_mapPC.find ( szOldName )`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1685) **init_declarator** `iter = m_mapPC.find ( szOldName )`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1687) **binary_expression** `iter != m_mapPC.end()`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1687) **call_expression** `m_mapPC.end()`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1687) **if_statement** `if ( iter != m_mapPC.end() )`
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1689) **init_declarator** `pCHAR = (*iter).second`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1690) **call_expression** `m_mapPC.insert ( std::make_pair ( szNewName, pCHAR ) )`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1690) **call_expression** `std::make_pair ( szNewName, pCHAR )`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1691) **call_expression** `m_mapPC.erase ( iter )`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1692) **assignment_expression** `pCHAR->m_strName = szNewName`
- [L1695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1695) **return_statement** `return TRUE;`


### GLLandManClient::ResetClientObjects — [L1698–1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1698-L1713)

`BOOL GLLandManClient::ResetClientObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1700) **init_declarator** `i=0`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1701) **assignment_expression** `i=0`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1701) **binary_expression** `i<MAXITEM`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1701) **call_expression** `DropOutItem(i)`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1701) **for_statement** `for ( i=0; i<MAXITEM; ++i )`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1701) **update_expression** `++i`
- [L1702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1702) **assignment_expression** `i=0`
- [L1702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1702) **binary_expression** `i<MAXMONEY`
- [L1702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1702) **call_expression** `DropOutMoney(i)`
- [L1702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1702) **for_statement** `for ( i=0; i<MAXMONEY; ++i )`
- [L1702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1702) **update_expression** `++i`
- [L1703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1703) **assignment_expression** `i=0`
- [L1703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1703) **binary_expression** `i<MAXCROW`
- [L1703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1703) **call_expression** `DropOutCrow(i)`
- [L1703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1703) **for_statement** `for ( i=0; i<MAXCROW; ++i )`
- [L1703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1703) **update_expression** `++i`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1704) **assignment_expression** `i=0`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1704) **binary_expression** `i<MAXCROW`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1704) **call_expression** `DropOutMaterial(i)`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1704) **for_statement** `for ( i=0; i<MAXCROW; ++i )`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1704) **update_expression** `++i`
- [L1706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1706) **call_expression** `m_GlobItemList.DELALL ()`
- [L1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1707) **call_expression** `m_GlobMoneyList.DELALL ()`
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1708) **call_expression** `m_GlobCROWList.DELALL ()`
- [L1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1709) **call_expression** `m_GlobMaterialList.DELALL ()`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1710) **call_expression** `m_GlobAnyPetList.DELALL ()`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1711) **call_expression** `m_GlobAnySummonList.DELALL ()`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1712) **return_statement** `return TRUE;`


## Call-name cross-reference candidates
- [`ADDHEAD`](../../../symbols/ef.md#sym-ef891acc9c5ac43439719a79aad45fdc65e9d117): [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L890), [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L893), [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1070), [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1073), [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1110), [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1113), [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1146), [L1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1149), [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1197), [L1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1200), [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1220), [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1223), [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1283), [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1286), [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1336), [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1339), [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1385), [L1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1388)
- [`ADD_DISP_NAME`](../../../symbols/33.md#sym-33eaaad7010504f05a0f204a18d0c798b62970b8): [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L554), [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L577), [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L599), [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L625), [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L663), [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L699), [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L726), [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L750), [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L784), [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L809)
- [`ActiveMap`](../../../symbols/be.md#sym-be6ad9d5e6a431425413e716b6767d6645489c4a): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L214)
- [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L52), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L68), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L108), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L209)
- [`ClearDropObj`](../../../symbols/fa.md#sym-fa5601b6fff5b0032fa07624611fb2d98986fc1c): [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L362)
- [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1106), [L1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1142), [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1193), [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1216), [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1369)
- [`CreateCrow`](../../../symbols/db.md#sym-db61c710325501daf4e2b2b6a697aea989e822c3): [L1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1272)
- [`CreateMaterial`](../../../symbols/0c.md#sym-0c181c389ea4d0a6ee613fb31613847da9336289): [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1325)
- [`D3DXMatrixTranslation`](../../../symbols/0a.md#sym-0a102867bd768b96147070d652c9a8e22bb71b8f): [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L879), [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1058), [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1117), [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1299)
- [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L84), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L85), [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L863), [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L864), [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L910), [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L911), [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1041), [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1042)
- [`DELALL`](../../../symbols/e4.md#sym-e418998eafa942c489ca5bf700fcc8d0148a6cc5): [L1706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1706), [L1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1707), [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1708), [L1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1709), [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1710), [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1711)
