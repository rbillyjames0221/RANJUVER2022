# RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp — part 4

[Back to file index](GLCharactorReq.cpp.md)

- [L2452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2452) **call_expression** `GLGaeaClient::GetInstance()`
- [L2452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2452) **call_expression** `GLGaeaClient::GetInstance().GetPetClient ()`
- [L2452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2452) **init_declarator** `* pMyPet = GLGaeaClient::GetInstance().GetPetClient ()`
- [L2453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2453) **binary_expression** `pMyPet == NULL`
- [L2453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2453) **binary_expression** `pMyPet == NULL \|\| !pMyPet->IsVALID ()`
- [L2453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2453) **call_expression** `pMyPet->IsVALID ()`
- [L2453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2453) **if_statement** `if ( pMyPet == NULL \|\| !pMyPet->IsVALID () )`
- [L2453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2453) **unary_expression** `!pMyPet->IsVALID ()`
- [L2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2455) **call_expression** `CInnerInterface::GetInstance()`
- [L2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2455) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2455) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L2456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2456) **return_statement** `return E_FAIL;`
- [L2459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2459) **binary_expression** `pInvenItem->sItemCustom.dwPetID != pMyPet->m_dwPetID`
- [L2459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2459) **if_statement** `if( pInvenItem->sItemCustom.dwPetID != pMyPet->m_dwPetID )`
- [L2461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2461) **call_expression** `CInnerInterface::GetInstance()`
- [L2461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2461) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L2461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2461) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L2462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2462) **return_statement** `return E_FAIL;`
- [L2465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2465) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L2466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2466) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L2468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2468) **call_expression** `GLItemMan::GetInstance()`
- [L2468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2468) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L2468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2468) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2469) **binary_expression** `!pItem \|\| pItem->sBasicOp.emItemType!=ITEM_PET_CARD`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2469) **binary_expression** `pItem->sBasicOp.emItemType!=ITEM_PET_CARD`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2469) **if_statement** `if ( !pItem \|\| pItem->sBasicOp.emItemType!=ITEM_PET_CARD )`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2469) **unary_expression** `!pItem`
- [L2471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2471) **call_expression** `CInnerInterface::GetInstance()`
- [L2471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2471) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L2471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2471) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L2472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2472) **return_statement** `return E_FAIL;`
- [L2475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2475) **call_expression** `CInnerInterface::GetInstance()`
- [L2475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2475) **call_expression** `CInnerInterface::GetInstance().IsVisibleGroup( PETSKIN_MIX_IMAGE_WINDOW )`
- [L2475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2475) **if_statement** `if( !CInnerInterface::GetInstance().IsVisibleGroup( PETSKIN_MIX_IMAGE_WINDOW ) )`
- [L2475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2475) **unary_expression** `!CInnerInterface::GetInstance().IsVisibleGroup( PETSKIN_MIX_IMAGE_WINDOW )`
- [L2477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2477) **call_expression** `CInnerInterface::GetInstance()`
- [L2477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2477) **call_expression** `CInnerInterface::GetInstance().GetPetSkinMixImage()`
- [L2477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2477) **call_expression** `CInnerInterface::GetInstance().GetPetSkinMixImage()->SetItemData( wPosX, wPosY, pHold->sBasicOp.sNativeID )`
- [L2478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2478) **call_expression** `CInnerInterface::GetInstance()`
- [L2478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2478) **call_expression** `CInnerInterface::GetInstance().ShowGroupFocus( PETSKIN_MIX_IMAGE_WINDOW )`
- [L2488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2488) **return_statement** `return S_OK;`


### GLCharacter::ReqDisJunction — [L2491–2537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2491-L2537)

`HRESULT GLCharacter::ReqDisJunction ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2493) **call_expression** `IsValidBody()`
- [L2493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2493) **if_statement** `if ( !IsValidBody() )`
- [L2493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2493) **return_statement** `return E_FAIL;`
- [L2493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2493) **unary_expression** `!IsValidBody()`
- [L2495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2495) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L2495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2495) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L2496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2496) **if_statement** `if ( !pInvenItem )`
- [L2496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2496) **unary_expression** `!pInvenItem`
- [L2498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2498) **call_expression** `CInnerInterface::GetInstance()`
- [L2498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2498) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L2498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2498) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2499) **return_statement** `return E_FAIL;`
- [L2502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2502) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L2503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2503) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L2505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2505) **call_expression** `GET_SLOT_ITEMDATA ( SLOT_HOLD )`
- [L2505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2505) **init_declarator** `* pHold = GET_SLOT_ITEMDATA ( SLOT_HOLD )`
- [L2506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2506) **if_statement** `if ( !pHold )`
- [L2506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2506) **return_statement** `return S_FALSE;`
- [L2506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2506) **unary_expression** `!pHold`
- [L2508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2508) **binary_expression** `pHold->sBasicOp.emItemType!=ITEM_DISJUNCTION`
- [L2508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2508) **if_statement** `if ( pHold->sBasicOp.emItemType!=ITEM_DISJUNCTION )`
- [L2510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2510) **call_expression** `CInnerInterface::GetInstance()`
- [L2510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2510) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L2510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2510) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2511) **return_statement** `return S_FALSE;`
- [L2515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2515) **call_expression** `GLItemMan::GetInstance()`
- [L2515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2515) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L2515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2515) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L2517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2517) **binary_expression** `pItem && pItem->sBasicOp.emItemType == ITEM_WRAPPER_BOX`
- [L2517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2517) **binary_expression** `pItem->sBasicOp.emItemType == ITEM_WRAPPER_BOX`
- [L2517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2517) **if_statement** `if( pItem && pItem->sBasicOp.emItemType == ITEM_WRAPPER_BOX )`
- [L2518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2518) **call_expression** `CInnerInterface::GetInstance()`
- [L2518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2518) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L2518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2518) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L2519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2519) **return_statement** `return S_FALSE;`
- [L2523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2523) **binary_expression** `pInvenItem->sItemCustom.nidDISGUISE==SNATIVEID(false)`
- [L2523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2523) **call_expression** `SNATIVEID(false)`
- [L2523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2523) **if_statement** `if ( pInvenItem->sItemCustom.nidDISGUISE==SNATIVEID(false) )`
- [L2525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2525) **call_expression** `CInnerInterface::GetInstance()`
- [L2525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2525) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L2525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2525) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L2526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2526) **return_statement** `return S_FALSE;`
- [L2532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2532) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L2533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2533) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L2534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2534) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L2536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2536) **return_statement** `return S_OK;`


### GLCharacter::ReqSlotTo — [L2540–2640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2540-L2640)

`HRESULT GLCharacter::ReqSlotTo ( EMSLOT emSlot )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2542) **binary_expression** `!VALID_HOLD_ITEM() && !VALID_SLOT_ITEM(emSlot)`
- [L2542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2542) **call_expression** `VALID_HOLD_ITEM()`
- [L2542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2542) **call_expression** `VALID_SLOT_ITEM(emSlot)`
- [L2542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2542) **if_statement** `if ( !VALID_HOLD_ITEM() && !VALID_SLOT_ITEM(emSlot) )`
- [L2542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2542) **return_statement** `return E_FAIL;`
- [L2542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2542) **unary_expression** `!VALID_HOLD_ITEM()`
- [L2542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2542) **unary_expression** `!VALID_SLOT_ITEM(emSlot)`
- [L2543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2543) **call_expression** `ValidWindowOpen()`
- [L2543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2543) **if_statement** `if ( ValidWindowOpen() )`
- [L2543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2543) **return_statement** `return E_FAIL;`
- [L2545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2545) **binary_expression** `VALID_HOLD_ITEM() && GET_HOLD_ITEM().bVietnamGainItem`
- [L2545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2545) **call_expression** `GET_HOLD_ITEM()`
- [L2545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2545) **call_expression** `VALID_HOLD_ITEM()`
- [L2545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2545) **if_statement** `if ( VALID_HOLD_ITEM() && GET_HOLD_ITEM().bVietnamGainItem )`
- [L2545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2545) **return_statement** `return E_FAIL;`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2549) **binary_expression** `emSlot == SLOT_LHAND`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2549) **binary_expression** `emSlot == SLOT_LHAND \|\| emSlot == SLOT_LHAND_S`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2549) **binary_expression** `emSlot == SLOT_LHAND_S`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2549) **binary_expression** `m_bEnableEquipmentLock && m_bEquipmentLockStatus`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2549) **binary_expression** `m_bEnableEquipmentLock && m_bEquipmentLockStatus && !( emSlot == SLOT_LHAND \|\| emSlot == SLOT_LHAND_S )`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2549) **if_statement** `if ( m_bEnableEquipmentLock && m_bEquipmentLockStatus && !( emSlot == SLOT_LHAND \|\| emSlot == SLOT_LHAND_S ) )`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2549) **unary_expression** `!( emSlot == SLOT_LHAND \|\| emSlot == SLOT_LHAND_S )`
- [L2551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2551) **call_expression** `CInnerInterface::GetInstance()`
- [L2551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2551) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L2551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2551) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L2552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2552) **return_statement** `return E_FAIL;`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2557) **binary_expression** `IsACTION(GLAT_ATTACK) \|\| IsACTION(GLAT_SKILL)`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2557) **call_expression** `IsACTION(GLAT_ATTACK)`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2557) **call_expression** `IsACTION(GLAT_SKILL)`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2557) **if_statement** `if ( IsACTION(GLAT_ATTACK) \|\| IsACTION(GLAT_SKILL) )`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2559) **return_statement** `return E_FAIL;`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2563) **call_expression** `GET_HOLD_ITEM()`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2563) **call_expression** `ISEMPTY_SLOT(GET_HOLD_ITEM().sNativeID,emSlot)`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2563) **init_declarator** `bEMPTY_SLOT = !ISEMPTY_SLOT(GET_HOLD_ITEM().sNativeID,emSlot)`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2563) **unary_expression** `!ISEMPTY_SLOT(GET_HOLD_ITEM().sNativeID,emSlot)`
- [L2564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2564) **binary_expression** `VALID_HOLD_ITEM() && bEMPTY_SLOT`
- [L2564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2564) **call_expression** `VALID_HOLD_ITEM()`
- [L2564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2564) **if_statement** `if ( VALID_HOLD_ITEM() && bEMPTY_SLOT )`
- [L2567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2567) **assignment_expression** `bOk = ACCEPT_ITEM ( GET_HOLD_ITEM().sNativeID )`
- [L2567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2567) **call_expression** `ACCEPT_ITEM ( GET_HOLD_ITEM().sNativeID )`
- [L2567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2567) **call_expression** `GET_HOLD_ITEM()`
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2568) **if_statement** `if ( !bOk )`
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2568) **unary_expression** `!bOk`
- [L2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2571) **return_statement** `return E_FAIL;`
- [L2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2574) **assignment_expression** `bOk = CHECKSLOT_ITEM ( GET_HOLD_ITEM().sNativeID, emSlot )`
- [L2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2574) **call_expression** `CHECKSLOT_ITEM ( GET_HOLD_ITEM().sNativeID, emSlot )`
- [L2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2574) **call_expression** `GET_HOLD_ITEM()`
- [L2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2575) **if_statement** `if ( !bOk )`
- [L2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2575) **unary_expression** `!bOk`
- [L2578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2578) **return_statement** `return E_FAIL;`
- [L2581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2581) **call_expression** `GET_HOLD_ITEM()`
- [L2581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2581) **call_expression** `GLItemMan::GetInstance()`
- [L2581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2581) **call_expression** `GLItemMan::GetInstance().GetItem(GET_HOLD_ITEM().sNativeID)`
- [L2581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2581) **init_declarator** `*pItem = GLItemMan::GetInstance().GetItem(GET_HOLD_ITEM().sNativeID)`
- [L2583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2583) **binary_expression** `pItem && pItem->sSuitOp.emSuit==SUIT_HANDHELD`
- [L2583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2583) **binary_expression** `pItem && pItem->sSuitOp.emSuit==SUIT_HANDHELD && pItem->sSuitOp.IsBOTHHAND()`
- [L2583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2583) **binary_expression** `pItem->sSuitOp.emSuit==SUIT_HANDHELD`
- [L2583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2583) **call_expression** `pItem->sSuitOp.IsBOTHHAND()`
- [L2583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2583) **if_statement** `if ( pItem && pItem->sSuitOp.emSuit==SUIT_HANDHELD && pItem->sSuitOp.IsBOTHHAND() )`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2585) **call_expression** `GetCurRHand()`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2585) **init_declarator** `emRHand = GetCurRHand()`
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2586) **call_expression** `GetCurLHand()`
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2586) **init_declarator** `emLHand = GetCurLHand()`
- [L2588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2588) **init_declarator** `*pItem1=NULL`
- [L2588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2588) **init_declarator** `*pItem2=NULL`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2589) **binary_expression** `VALID_SLOT_ITEM(emLHand) && VALID_SLOT_ITEM(emRHand)`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2589) **call_expression** `VALID_SLOT_ITEM(emLHand)`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2589) **call_expression** `VALID_SLOT_ITEM(emRHand)`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2589) **if_statement** `if ( VALID_SLOT_ITEM(emLHand) && VALID_SLOT_ITEM(emRHand) )`
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2591) **assignment_expression** `pItem1 = GLItemMan::GetInstance().GetItem(GET_SLOT_ITEM(emLHand).sNativeID)`
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2591) **call_expression** `GET_SLOT_ITEM(emLHand)`
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2591) **call_expression** `GLItemMan::GetInstance()`
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2591) **call_expression** `GLItemMan::GetInstance().GetItem(GET_SLOT_ITEM(emLHand).sNativeID)`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2592) **assignment_expression** `pItem2 = GLItemMan::GetInstance().GetItem(GET_SLOT_ITEM(emRHand).sNativeID)`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2592) **call_expression** `GET_SLOT_ITEM(emRHand)`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2592) **call_expression** `GLItemMan::GetInstance()`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2592) **call_expression** `GLItemMan::GetInstance().GetItem(GET_SLOT_ITEM(emRHand).sNativeID)`
- [L2595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2595) **assignment_expression** `bOk = m_cInventory.FindInsrtable ( pItem1->sBasicOp.wInvenSizeX, pItem1->sBasicOp.wInvenSizeY, wInvenPosX, wInvenPosY )`
- [L2595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2595) **call_expression** `m_cInventory.FindInsrtable ( pItem1->sBasicOp.wInvenSizeX, pItem1->sBasicOp.wInvenSizeY, wInvenPosX, wInvenPosY )`
- [L2596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2596) **if_statement** `if ( !bOk )`
- [L2596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2596) **unary_expression** `!bOk`
- [L2599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2599) **return_statement** `return E_FAIL;`
- [L2605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2605) **assignment_expression** `NetMsg.emSlot = emSlot`
- [L2606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2606) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2609) **call_expression** `VALID_SLOT_ITEM(emSlot)`
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2609) **if_statement** `if ( VALID_SLOT_ITEM(emSlot) )`
- [L2612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2612) **assignment_expression** `NetMsg.emSlot = emSlot`
- [L2613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2613) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L2616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2616) **call_expression** `VALID_HOLD_ITEM()`
- [L2616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2616) **if_statement** `if ( VALID_HOLD_ITEM() )`
- [L2619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2619) **assignment_expression** `bOk = ACCEPT_ITEM ( GET_HOLD_ITEM().sNativeID )`
- [L2619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2619) **call_expression** `ACCEPT_ITEM ( GET_HOLD_ITEM().sNativeID )`
- [L2619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2619) **call_expression** `GET_HOLD_ITEM()`
- [L2620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2620) **if_statement** `if ( !bOk )`
- [L2620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2620) **unary_expression** `!bOk`
- [L2623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2623) **return_statement** `return E_FAIL;`
- [L2626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2626) **assignment_expression** `bOk = CHECKSLOT_ITEM ( GET_HOLD_ITEM().sNativeID, emSlot )`
- [L2626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2626) **call_expression** `CHECKSLOT_ITEM ( GET_HOLD_ITEM().sNativeID, emSlot )`
- [L2626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2626) **call_expression** `GET_HOLD_ITEM()`
- [L2627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2627) **if_statement** `if ( !bOk )`
- [L2627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2627) **unary_expression** `!bOk`
- [L2630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2630) **return_statement** `return E_FAIL;`
- [L2634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2634) **assignment_expression** `NetMsg.emSlot = emSlot`
- [L2635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2635) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L2639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2639) **return_statement** `return S_OK;`


### GLCharacter::ReqSlotChange — [L2642–2656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2642-L2656)

`HRESULT GLCharacter::ReqSlotChange()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2646) **call_expression** `IsACTION(GLAT_SKILL)`
- [L2646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2646) **if_statement** `if( IsACTION(GLAT_SKILL) )`
- [L2648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2648) **return_statement** `return E_FAIL;`
- [L2653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2653) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L2655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2655) **return_statement** `return S_OK;`


### GLCharacter::ReqHoldToField — [L2659–2707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2659-L2707)

`HRESULT GLCharacter::ReqHoldToField ( const D3DXVECTOR3 &vPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2661) **call_expression** `VALID_HOLD_ITEM ()`
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2661) **if_statement** `if ( !VALID_HOLD_ITEM () )`
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2661) **return_statement** `return E_FAIL;`
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2661) **unary_expression** `!VALID_HOLD_ITEM ()`
- [L2662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2662) **call_expression** `ValidWindowOpen()`
- [L2662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2662) **if_statement** `if ( ValidWindowOpen() )`
- [L2662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2662) **return_statement** `return E_FAIL;`
- [L2664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2664) **call_expression** `GET_HOLD_ITEM()`
- [L2664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2664) **init_declarator** `& sHoldItem = GET_HOLD_ITEM()`
- [L2665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2665) **call_expression** `GLItemMan::GetInstance()`
- [L2665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2665) **call_expression** `GLItemMan::GetInstance().GetItem ( sHoldItem.sNativeID )`
- [L2665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2665) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sHoldItem.sNativeID )`
- [L2666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2666) **if_statement** `if ( !pItem )`
- [L2666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2666) **return_statement** `return E_FAIL;`
- [L2666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2666) **unary_expression** `!pItem`
- [L2669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2669) **call_expression** `pItem->sBasicOp.IsTHROW()`
- [L2669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2669) **if_statement** `if ( !pItem->sBasicOp.IsTHROW() )`
- [L2669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2669) **return_statement** `return E_FAIL;`
- [L2669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2669) **unary_expression** `!pItem->sBasicOp.IsTHROW()`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2672) **binary_expression** `pItem->sBasicOp.emItemType == ITEM_PET_CARD`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2672) **if_statement** `if ( pItem->sBasicOp.emItemType == ITEM_PET_CARD )`
- [L2674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2674) **call_expression** `GLGaeaClient::GetInstance()`
- [L2674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2674) **call_expression** `GLGaeaClient::GetInstance().GetPetClient ()`
- [L2674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2674) **init_declarator** `* pMyPet = GLGaeaClient::GetInstance().GetPetClient ()`
- [L2675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2675) **binary_expression** `pMyPet->IsVALID () && sHoldItem.dwPetID == pMyPet->m_dwPetID`
- [L2675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2675) **binary_expression** `sHoldItem.dwPetID == pMyPet->m_dwPetID`
- [L2675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2675) **call_expression** `pMyPet->IsVALID ()`
- [L2675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2675) **if_statement** `if ( pMyPet->IsVALID () && sHoldItem.dwPetID == pMyPet->m_dwPetID )`
- [L2677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2677) **return_statement** `return E_FAIL;`
- [L2681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2681) **binary_expression** `pItem->sBasicOp.emItemType == ITEM_QITEM`
- [L2681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2681) **if_statement** `if ( pItem->sBasicOp.emItemType == ITEM_QITEM )`
- [L2683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2683) **call_expression** `GLGaeaClient::GetInstance()`
- [L2683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2683) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap ()`
- [L2683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2683) **init_declarator** `pLand = GLGaeaClient::GetInstance().GetActiveMap ()`
- [L2684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2684) **if_statement** `if ( !pLand )`
- [L2684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2684) **unary_expression** `!pLand`
- [L2685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2685) **return_statement** `return E_FAIL;`
- [L2687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2687) **call_expression** `GLGaeaClient::GetInstance()`
- [L2687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2687) **call_expression** `GLGaeaClient::GetInstance().FindMapNode ( pLand->GetMapID() )`
- [L2687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2687) **call_expression** `pLand->GetMapID()`
- [L2687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2687) **init_declarator** `*pMapNode = GLGaeaClient::GetInstance().FindMapNode ( pLand->GetMapID() )`
- [L2688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2688) **binary_expression** `pMapNode && !pMapNode->bQBoxEnable`
- [L2688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2688) **if_statement** `if ( pMapNode && !pMapNode->bQBoxEnable)`
- [L2688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2688) **unary_expression** `!pMapNode->bQBoxEnable`
- [L2690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2690) **call_expression** `CInnerInterface::GetInstance()`
- [L2690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2690) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L2690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2690) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2691) **return_statement** `return E_FAIL;`
- [L2696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2696) **assignment_expression** `NetMsg.vPos = vPos`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2698) **if_statement** `if ( sHoldItem.bVietnamGainItem )`
- [L2700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2700) **assignment_expression** `NetMsg.bVietnamItem = sHoldItem.bVietnamGainItem`
- [L2704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2704) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L2706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2706) **return_statement** `return S_OK;`


### GLCharacter::ReqHoldToFieldFireCracker — [L2709–2726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2709-L2726)

`HRESULT GLCharacter::ReqHoldToFieldFireCracker ( const D3DXVECTOR3 &vPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2711) **call_expression** `VALID_HOLD_ITEM ()`
- [L2711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2711) **if_statement** `if ( !VALID_HOLD_ITEM () )`
- [L2711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2711) **return_statement** `return E_FAIL;`
- [L2711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2711) **unary_expression** `!VALID_HOLD_ITEM ()`
- [L2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2712) **call_expression** `ValidWindowOpen()`
- [L2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2712) **if_statement** `if ( ValidWindowOpen() )`
- [L2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2712) **return_statement** `return E_FAIL;`
- [L2714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2714) **call_expression** `GET_SLOT_ITEMDATA ( SLOT_HOLD )`
- [L2714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2714) **init_declarator** `* pITEM = GET_SLOT_ITEMDATA ( SLOT_HOLD )`
- [L2715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2715) **if_statement** `if ( !pITEM )`
- [L2715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2715) **return_statement** `return E_FAIL;`
- [L2715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2715) **unary_expression** `!pITEM`
- [L2717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2717) **binary_expression** `pITEM->sBasicOp.emItemType!=ITEM_FIRECRACKER`
- [L2717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2717) **if_statement** `if ( pITEM->sBasicOp.emItemType!=ITEM_FIRECRACKER )`
- [L2717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2717) **return_statement** `return E_FAIL;`
- [L2718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2718) **call_expression** `pITEM->sBasicOp.strTargetEffect.empty()`
- [L2718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2718) **if_statement** `if ( pITEM->sBasicOp.strTargetEffect.empty() )`
- [L2718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2718) **return_statement** `return E_FAIL;`
- [L2721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2721) **assignment_expression** `NetMsg.vPOS = vPos`
- [L2723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2723) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2725) **return_statement** `return S_OK;`


### GLCharacter::IsNpcPileItem — [L2728–2750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2728-L2750)

`bool GLCharacter::IsNpcPileItem ( SNATIVEID sNID_NPC, DWORD dwChannel, WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2730) **call_expression** `ValidWindowOpen()`
- [L2730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2730) **if_statement** `if ( ValidWindowOpen() )`
- [L2730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2730) **return_statement** `return false;`
- [L2732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2732) **call_expression** `GLCrowDataMan::GetInstance()`
- [L2732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2732) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( sNID_NPC )`
- [L2732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2732) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( sNID_NPC )`
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2735) **if_statement** `if ( !pCrowData )`
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2735) **return_statement** `return false;`
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2735) **unary_expression** `!pCrowData`
- [L2737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2737) **binary_expression** `pCrowData->GetSaleNum() <= dwChannel`
- [L2737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2737) **call_expression** `pCrowData->GetSaleNum()`
- [L2737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2737) **if_statement** `if ( pCrowData->GetSaleNum() <= dwChannel )`
- [L2737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2737) **return_statement** `return false;`
- [L2739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2739) **call_expression** `pCrowData->GetSaleInven ( dwChannel )`
- [L2739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2739) **init_declarator** `*pInven = pCrowData->GetSaleInven ( dwChannel )`
- [L2740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2740) **if_statement** `if ( !pInven )`
- [L2740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2740) **return_statement** `return false;`
- [L2740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2740) **unary_expression** `!pInven`
- [L2742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2742) **call_expression** `pInven->FindPosItem ( wPosX, wPosY )`
- [L2742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2742) **init_declarator** `* pSaleItem = pInven->FindPosItem ( wPosX, wPosY )`
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2743) **if_statement** `if ( !pSaleItem )`
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2743) **return_statement** `return false;`
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2743) **unary_expression** `!pSaleItem`
- [L2745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2745) **init_declarator** `sBUYNID = pSaleItem->sItemCustom.sNativeID`
- [L2747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2747) **call_expression** `GLItemMan::GetInstance()`
- [L2747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2747) **call_expression** `GLItemMan::GetInstance().GetItem ( sBUYNID )`
- [L2747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2747) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sBUYNID )`
- [L2749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2749) **binary_expression** `pItem->ISPILE() != FALSE`
- [L2749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2749) **call_expression** `pItem->ISPILE()`
- [L2749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2749) **return_statement** `return ( pItem->ISPILE() != FALSE );`


### GLCharacter::IsRestartPossible — [L2752–2761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2752-L2761)

`bool GLCharacter::IsRestartPossible()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2754) **call_expression** `GLGaeaClient::GetInstance()`
- [L2754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2754) **call_expression** `GLGaeaClient::GetInstance().GetMapList ()`
- [L2754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2754) **init_declarator** `MapsList = GLGaeaClient::GetInstance().GetMapList ()`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2755) **call_expression** `GLGaeaClient::GetInstance()`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2755) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap ()`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2755) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap ()->GetMapID ()`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2755) **call_expression** `MapsList.find ( GLGaeaClient::GetInstance().GetActiveMap ()->GetMapID ().dwID )`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2755) **init_declarator** `iter = MapsList.find ( GLGaeaClient::GetInstance().GetActiveMap ()->GetMapID ().dwID )`
- [L2756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2756) **binary_expression** `iter==MapsList.end()`
- [L2756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2756) **call_expression** `MapsList.end()`
- [L2756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2756) **if_statement** `if ( iter==MapsList.end() )`
- [L2756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2756) **return_statement** `return FALSE;`
- [L2758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2758) **init_declarator** `*pMapNode = &(*iter).second`
- [L2760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2760) **return_statement** `return !pMapNode->bRestart;`
- [L2760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2760) **unary_expression** `!pMapNode->bRestart`


### GLCharacter::SendHackingMSG — [L2763–2767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2763-L2767)

`void GLCharacter::SendHackingMSG ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2766) **call_expression** `NETSENDTOFIELD ( &NetMsg )`


### GLCharacter::SendHackingMSG1 — [L2769–2771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2769-L2771)

`void GLCharacter::SendHackingMSG1 ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### GLCharacter::ReqNpcTo — [L2776–2915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2776-L2915)

`HRESULT GLCharacter::ReqNpcTo ( SNATIVEID sNID_NPC, DWORD dwChannel, WORD wPosX, WORD wPosY, WORD wBuyNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2778) **call_expression** `ValidWindowOpen()`
- [L2778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2778) **if_statement** `if ( ValidWindowOpen() )`
- [L2778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2778) **return_statement** `return E_FAIL;`
- [L2780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2780) **call_expression** `GLCrowDataMan::GetInstance()`
- [L2780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2780) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( sNID_NPC )`
- [L2780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2780) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( sNID_NPC )`
- [L2782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2782) **if_statement** `if ( !pCrowData )`
- [L2782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2782) **unary_expression** `!pCrowData`
- [L2785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2785) **return_statement** `return E_FAIL;`
- [L2789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2789) **call_expression** `VALID_HOLD_ITEM()`
- [L2789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2789) **if_statement** `if ( VALID_HOLD_ITEM() )`
- [L2791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2791) **call_expression** `GET_HOLD_ITEM()`
- [L2791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2791) **call_expression** `GLItemMan::GetInstance()`
- [L2791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2791) **call_expression** `GLItemMan::GetInstance().GetItem ( GET_HOLD_ITEM().sNativeID )`
- [L2791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2791) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( GET_HOLD_ITEM().sNativeID )`
- [L2794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2794) **call_expression** `pItem->sBasicOp.IsSALE()`
- [L2794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2794) **if_statement** `if ( !pItem->sBasicOp.IsSALE() )`
- [L2794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2794) **unary_expression** `!pItem->sBasicOp.IsSALE()`
- [L2797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2797) **return_statement** `return E_FAIL;`
- [L2800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2800) **call_expression** `GET_HOLD_ITEM()`
- [L2800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2800) **call_expression** `GET_HOLD_ITEM().IsGM_GENITEM()`
- [L2800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2800) **if_statement** `if ( GET_HOLD_ITEM().IsGM_GENITEM() )`
- [L2803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2803) **return_statement** `return E_FAIL;`
- [L2807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2807) **binary_expression** `pItem->sBasicOp.emItemType == ITEM_PET_CARD`
- [L2807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2807) **if_statement** `if ( pItem->sBasicOp.emItemType == ITEM_PET_CARD )`
- [L2809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2809) **call_expression** `GET_HOLD_ITEM()`
- [L2809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2809) **init_declarator** `& sHoldItem = GET_HOLD_ITEM()`
- [L2810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2810) **call_expression** `GLGaeaClient::GetInstance()`
- [L2810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2810) **call_expression** `GLGaeaClient::GetInstance().GetPetClient ()`
- [L2810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2810) **init_declarator** `* pMyPet = GLGaeaClient::GetInstance().GetPetClient ()`
- [L2811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2811) **binary_expression** `pMyPet->IsVALID () && sHoldItem.dwPetID == pMyPet->m_dwPetID`
- [L2811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2811) **binary_expression** `sHoldItem.dwPetID == pMyPet->m_dwPetID`
- [L2811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2811) **call_expression** `pMyPet->IsVALID ()`
- [L2811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2811) **if_statement** `if ( pMyPet->IsVALID () && sHoldItem.dwPetID == pMyPet->m_dwPetID )`
- [L2813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2813) **return_statement** `return E_FAIL;`
- [L2819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2819) **assignment_expression** `NetMsg.sNID = sNID_NPC`
- [L2820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2820) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L2821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2821) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L2826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2826) **binary_expression** `wBuyNum>0`
- [L2826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2826) **binary_expression** `wBuyNum>0&&"<string>"`
- [L2826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2826) **call_expression** `GASSERT(wBuyNum>0&&"<string>")`
- [L2828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2828) **binary_expression** `pCrowData->GetSaleNum() <= dwChannel`
- [L2828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2828) **call_expression** `pCrowData->GetSaleNum()`
- [L2828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2828) **if_statement** `if ( pCrowData->GetSaleNum() <= dwChannel )`
- [L2828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2828) **return_statement** `return E_FAIL;`
- [L2830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2830) **call_expression** `pCrowData->GetSaleInven ( dwChannel )`
- [L2830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2830) **init_declarator** `*pInven = pCrowData->GetSaleInven ( dwChannel )`
- [L2831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2831) **if_statement** `if ( !pInven )`
- [L2831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2831) **return_statement** `return E_FAIL;`
- [L2831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2831) **unary_expression** `!pInven`
- [L2833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2833) **call_expression** `pInven->FindPosItem ( wPosX, wPosY )`
- [L2833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2833) **init_declarator** `* pSaleItem = pInven->FindPosItem ( wPosX, wPosY )`
- [L2834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2834) **if_statement** `if ( !pSaleItem )`
- [L2834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2834) **unary_expression** `!pSaleItem`
- [L2837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2837) **return_statement** `return E_FAIL;`
- [L2840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2840) **init_declarator** `sBUYNID = pSaleItem->sItemCustom.sNativeID`
- [L2842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2842) **call_expression** `GLItemMan::GetInstance()`
- [L2842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2842) **call_expression** `GLItemMan::GetInstance().GetItem ( sBUYNID )`
- [L2842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2842) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sBUYNID )`
- [L2844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2844) **call_expression** `pCrowData->GetNpcSellPrice(pItem->sBasicOp.sNativeID.dwID)`
- [L2844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2844) **init_declarator** `dwPrice = pCrowData->GetNpcSellPrice(pItem->sBasicOp.sNativeID.dwID)`
- [L2845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2845) **binary_expression** `dwPrice == 0`
- [L2845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2845) **if_statement** `if( dwPrice == 0 )`
- [L2847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2847) **assignment_expression** `dwPrice = pItem->sBasicOp.dwBuyPrice`
- [L2851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2851) **binary_expression** `(LONGLONG)dwPrice*wBuyNum`
- [L2851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2851) **binary_expression** `m_lnMoney < (LONGLONG)dwPrice*wBuyNum`
- [L2851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2851) **cast_expression** `(LONGLONG)dwPrice`
- [L2851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2851) **if_statement** `if ( m_lnMoney < (LONGLONG)dwPrice*wBuyNum )`
- [L2854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2854) **call_expression** `CInnerInterface::GetInstance()`
- [L2854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2854) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L2854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2854) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L2855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2855) **return_statement** `return E_FAIL;`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2859) **binary_expression** `pItem->sBasicOp.dwReqContributionPoint != 0`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2859) **if_statement** `if ( pItem->sBasicOp.dwReqContributionPoint != 0 && m_llContributionPoint < (LONGLONG)pItem->sBasicOp.dwReqContributionPoint )`
- [L2859–2860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2859-L2860) **binary_expression** `pItem->sBasicOp.dwReqContributionPoint != 0 && m_llContributionPoint < (LONGLONG)pItem->sBasicOp.dwReqContributionPoint`
- [L2860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2860) **binary_expression** `m_llContributionPoint < (LONGLONG)pItem->sBasicOp.dwReqContributionPoint`
- [L2860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2860) **cast_expression** `(LONGLONG)pItem->sBasicOp.dwReqContributionPoint`
- [L2862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2862) **call_expression** `CInnerInterface::GetInstance()`
- [L2862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2862) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L2862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2862) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L2863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2863) **return_statement** `return E_FAIL;`
- [L2867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2867) **binary_expression** `pItem->sBasicOp.dwReqActivityPoint != 0`
- [L2867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2867) **if_statement** `if ( pItem->sBasicOp.dwReqActivityPoint != 0 && m_dwActivityPoint < pItem->sBasicOp.dwReqActivityPoint )`
- [L2867–2868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2867-L2868) **binary_expression** `pItem->sBasicOp.dwReqActivityPoint != 0 && m_dwActivityPoint < pItem->sBasicOp.dwReqActivityPoint`
- [L2868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2868) **binary_expression** `m_dwActivityPoint < pItem->sBasicOp.dwReqActivityPoint`
- [L2870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2870) **call_expression** `CInnerInterface::GetInstance()`
- [L2870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2870) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L2870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2870) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L2871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2871) **return_statement** `return E_FAIL;`
- [L2874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2874) **init_declarator** `wINVENX = pItem->sBasicOp.wInvenSizeX`
- [L2875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2875) **init_declarator** `wINVENY = pItem->sBasicOp.wInvenSizeY`
- [L2879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2879) **init_declarator** `bITEM_SPACE(FALSE)`
- [L2880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2880) **call_expression** `pItem->ISPILE()`
- [L2880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2880) **if_statement** `if ( pItem->ISPILE() )`
- [L2883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2883) **init_declarator** `wPILENUM = pItem->sDrugOp.wPileNum`
- [L2884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2884) **binary_expression** `wBuyNum * pItem->GETAPPLYNUM()`
- [L2884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2884) **call_expression** `pItem->GETAPPLYNUM()`
- [L2884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2884) **init_declarator** `wREQINSRTNUM = ( wBuyNum * pItem->GETAPPLYNUM() )`
- [L2885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2885) **assignment_expression** `bITEM_SPACE = m_cInventory.ValidPileInsrt ( wREQINSRTNUM, sBUYNID, wPILENUM, wINVENX, wINVENY )`
- [L2885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2885) **call_expression** `m_cInventory.ValidPileInsrt ( wREQINSRTNUM, sBUYNID, wPILENUM, wINVENX, wINVENY )`
- [L2889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2889) **binary_expression** `wBuyNum==1`
- [L2889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2889) **binary_expression** `wBuyNum==1&&"<string>"`
- [L2889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2889) **call_expression** `GASSERT(wBuyNum==1&&"<string>")`
- [L2892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2892) **init_declarator** `wInsertPosX(0)`
- [L2892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2892) **init_declarator** `wInsertPosY(0)`
- [L2893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2893) **assignment_expression** `bITEM_SPACE = m_cInventory.FindInsrtable ( wINVENX, wINVENY, wInsertPosX, wInsertPosY )`
- [L2893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2893) **call_expression** `m_cInventory.FindInsrtable ( wINVENX, wINVENY, wInsertPosX, wInsertPosY )`
- [L2896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2896) **if_statement** `if ( !bITEM_SPACE )`
- [L2896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2896) **unary_expression** `!bITEM_SPACE`
- [L2898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2898) **call_expression** `CInnerInterface::GetInstance()`
- [L2898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2898) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L2898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2898) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L2899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2899) **return_statement** `return E_FAIL;`
- [L2904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2904) **assignment_expression** `NetMsg.sNID = sNID_NPC`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2905) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L2906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2906) **assignment_expression** `NetMsg.dwChannel = dwChannel`
- [L2907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2907) **assignment_expression** `NetMsg.wPosX = pSaleItem->wPosX`
- [L2908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2908) **assignment_expression** `NetMsg.wPosY = pSaleItem->wPosY`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2909) **assignment_expression** `NetMsg.wBuyNum = wBuyNum`
- [L2911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2911) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2914) **return_statement** `return S_OK;`


### GLCharacter::ReqItemBankInfo — [L2920–2932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2920-L2932)

`HRESULT GLCharacter::ReqItemBankInfo ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2923) **assignment_expression** `NetMsg.dwCharID = m_dwCharID`
- [L2924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2924) **binary_expression** `USR_ID_LENGTH+1`
- [L2924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2924) **call_expression** `StringCchCopy ( NetMsg.szUID, USR_ID_LENGTH+1, m_szUID )`
- [L2926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2926) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2928) **call_expression** `m_cInvenCharged.DeleteItemAll ()`
- [L2929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2929) **call_expression** `m_mapChargedKey.clear()`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2931) **return_statement** `return S_OK;`


### GLCharacter::ReqNonInvenSkill — [L2935–2950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2935-L2950)

`HRESULT GLCharacter::ReqNonInvenSkill ( SNATIVEID sSKILLID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2937) **call_expression** `ISLEARNED_SKILL(sSKILLID)`
- [L2937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2937) **if_statement** `if ( ISLEARNED_SKILL(sSKILLID) )`
- [L2938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2938) **return_statement** `return E_FAIL;`
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2940) **call_expression** `CHECKLEARNABLE_SKILL(sSKILLID)`
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2940) **init_declarator** `emSKILL_LEARNCHECK = CHECKLEARNABLE_SKILL(sSKILLID)`
- [L2941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2941) **binary_expression** `emSKILL_LEARNCHECK!=EMSKILL_LEARN_OK`
- [L2941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2941) **if_statement** `if ( emSKILL_LEARNCHECK!=EMSKILL_LEARN_OK )`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2942) **return_statement** `return E_FAIL;`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2945) **assignment_expression** `NetMsg.sSKILLID = sSKILLID`
- [L2947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2947) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2949) **return_statement** `return S_OK;`


### GLCharacter::ReqChargedItemTo — [L2952–2971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2952-L2971)

`HRESULT GLCharacter::ReqChargedItemTo ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2954) **call_expression** `m_cInvenCharged.GetItem ( wPosX, wPosY )`
- [L2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2954) **init_declarator** `*pINVENITEM = m_cInvenCharged.GetItem ( wPosX, wPosY )`
- [L2955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2955) **if_statement** `if ( !pINVENITEM )`
- [L2955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2955) **return_statement** `return E_FAIL;`
- [L2955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2955) **unary_expression** `!pINVENITEM`
- [L2958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2958) **call_expression** `m_mapChargedKey.find ( nidPOS.dwID )`
- [L2958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2958) **init_declarator** `iter = m_mapChargedKey.find ( nidPOS.dwID )`
- [L2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2959) **binary_expression** `m_mapChargedKey.end()==iter`
- [L2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2959) **call_expression** `m_mapChargedKey.end()`
- [L2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2959) **if_statement** `if ( m_mapChargedKey.end()==iter )`
- [L2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2959) **return_statement** `return E_FAIL;`
- [L2961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2961) **init_declarator** `strPurKey = (*iter).second`
- [L2966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2966) **assignment_expression** `NetMsg.dwID = nidPOS.dwID`
- [L2967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2967) **binary_expression** `PURKEY_LENGTH+1`
- [L2967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2967) **call_expression** `StringCchCopy ( NetMsg.szPurKey, PURKEY_LENGTH+1, strPurKey.c_str() )`
- [L2967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2967) **call_expression** `strPurKey.c_str()`
- [L2968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2968) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L2970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2970) **return_statement** `return S_OK;`


### GLCharacter::ReqLevelUp — [L2973–2977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2973-L2977)

`void GLCharacter::ReqLevelUp ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2976) **call_expression** `NETSENDTOFIELD ( &NetMsg )`


### GLCharacter::ReqStatsUp — [L2979–2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2979-L2988)

`void GLCharacter::ReqStatsUp ( EMSTATS emStats )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2981) **binary_expression** `m_wStatsPoint==0`
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2981) **if_statement** `if ( m_wStatsPoint==0 )`
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2981) **return_statement** `return;`
- [L2985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2985) **assignment_expression** `NetMsg.emStats = emStats`
- [L2986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2986) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L2987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2987) **call_expression** `NETSENDTOFIELD ( &NetMsg )`


### GLCharacter::ReqSkillQuickSet — [L2991–3004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2991-L3004)

`HRESULT GLCharacter::ReqSkillQuickSet ( const SNATIVEID skill_id, const WORD wSLOT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2993) **binary_expression** `EMSKILLQUICK_SIZE <= wSLOT`
- [L2993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2993) **if_statement** `if ( EMSKILLQUICK_SIZE <= wSLOT )`
- [L2993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2993) **return_statement** `return E_FAIL;`
- [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2996) **call_expression** `ISLEARNED_SKILL(skill_id)`
- [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2996) **if_statement** `if ( !ISLEARNED_SKILL(skill_id) )`
- [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2996) **return_statement** `return E_FAIL;`
- [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2996) **unary_expression** `!ISLEARNED_SKILL(skill_id)`
- [L2999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L2999) **assignment_expression** `NetMsg.wSLOT = wSLOT`
- [L3000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3000) **assignment_expression** `NetMsg.skill_id = skill_id`
- [L3001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3001) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L3003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3003) **return_statement** `return S_OK;`


### GLCharacter::ReqSkillQuickReSet — [L3006–3018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3006-L3018)

`HRESULT GLCharacter::ReqSkillQuickReSet ( const WORD wSLOT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3008) **binary_expression** `EMSKILLQUICK_SIZE <= wSLOT`
- [L3008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3008) **if_statement** `if ( EMSKILLQUICK_SIZE <= wSLOT )`
- [L3008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3008) **return_statement** `return E_FAIL;`
- [L3014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3014) **assignment_expression** `NetMsg.wSLOT = wSLOT`
- [L3015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3015) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L3017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3017) **return_statement** `return S_OK;`


### GLCharacter::ReqItemQuickSet — [L3021–3053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3021-L3053)

`HRESULT GLCharacter::ReqItemQuickSet ( const WORD wSLOT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3023) **binary_expression** `EMACTIONQUICK_SIZE <= wSLOT`
- [L3023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3023) **if_statement** `if ( EMACTIONQUICK_SIZE <= wSLOT )`
- [L3023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3023) **return_statement** `return E_FAIL;`
- [L3024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3024) **call_expression** `VALID_HOLD_ITEM()`
- [L3024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3024) **if_statement** `if ( !VALID_HOLD_ITEM() )`
- [L3024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3024) **return_statement** `return S_FALSE;`
- [L3024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3024) **unary_expression** `!VALID_HOLD_ITEM()`
- [L3026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3026) **call_expression** `GET_HOLD_ITEM ()`
- [L3026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3026) **init_declarator** `& sITEM = GET_HOLD_ITEM ()`
- [L3029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3029) **if_statement** `if ( sITEM.bVietnamGainItem )`
- [L3029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3029) **return_statement** `return S_FALSE;`
- [L3032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3032) **call_expression** `GLItemMan::GetInstance()`
- [L3032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3032) **call_expression** `GLItemMan::GetInstance().GetItem ( sITEM.sNativeID )`
- [L3032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3032) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( sITEM.sNativeID )`
- [L3033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3033) **if_statement** `if ( !pITEM )`
- [L3033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3033) **return_statement** `return S_FALSE;`
- [L3033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3033) **unary_expression** `!pITEM`
- [L3035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3035) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_CURE`
- [L3035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3035) **if_statement** `if ( pITEM->sBasicOp.emItemType != ITEM_CURE && pITEM->sBasicOp.emItemType != ITEM_RECALL && pITEM->sBasicOp.emItemType != ITEM_TELEPORT_CARD && pITEM->sBasicOp.emItemType != ITEM_PET_CARD )`
- [L3035–3036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3035-L3036) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_CURE && pITEM->sBasicOp.emItemType != ITEM_RECALL`
- [L3035–3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3035-L3037) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_CURE && pITEM->sBasicOp.emItemType != ITEM_RECALL && pITEM->sBasicOp.emItemType != ITEM_TELEPORT_CARD`
- [L3035–3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3035-L3038) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_CURE && pITEM->sBasicOp.emItemType != ITEM_RECALL && pITEM->sBasicOp.emItemType != ITEM_TELEPORT_CARD && pITEM->sBasicOp.emItemType != ITEM_PET_CARD`
- [L3036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3036) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_RECALL`
- [L3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3037) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_TELEPORT_CARD`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3038) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_PET_CARD`
- [L3039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3039) **return_statement** `return S_FALSE;`
- [L3047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3047) **assignment_expression** `NetMsg.wSLOT = wSLOT`
- [L3048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3048) **assignment_expression** `NetMsg.wACT = EMACT_SLOT_DRUG`
- [L3050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3050) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L3052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3052) **return_statement** `return S_OK;`


### GLCharacter::ReqItemQuickReSet — [L3055–3067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3055-L3067)

`HRESULT GLCharacter::ReqItemQuickReSet ( const WORD wSLOT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3057) **binary_expression** `EMACTIONQUICK_SIZE <= wSLOT`
- [L3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3057) **if_statement** `if ( EMACTIONQUICK_SIZE <= wSLOT )`
- [L3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3057) **return_statement** `return E_FAIL;`
- [L3062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3062) **assignment_expression** `NetMsg.wSLOT = wSLOT`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3064) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L3066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3066) **return_statement** `return S_OK;`


### GLCharacter::ReqSkillRunSet — [L3070–3087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3070-L3087)

`HRESULT GLCharacter::ReqSkillRunSet ( const WORD wSLOT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3072) **binary_expression** `EMSKILLQUICK_SIZE <= wSLOT`
- [L3072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3072) **if_statement** `if ( EMSKILLQUICK_SIZE <= wSLOT )`
- [L3072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3072) **return_statement** `return E_FAIL;`
- [L3074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3074) **init_declarator** `&skill_id = m_sSKILLQUICK[wSLOT]`
- [L3075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3075) **binary_expression** `skill_id==NATIVEID_NULL()`
- [L3075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3075) **call_expression** `NATIVEID_NULL()`
- [L3075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3075) **if_statement** `if ( skill_id==NATIVEID_NULL() )`
- [L3075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3075) **return_statement** `return E_FAIL;`
- [L3078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3078) **call_expression** `ISLEARNED_SKILL(skill_id)`
- [L3078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3078) **if_statement** `if ( !ISLEARNED_SKILL(skill_id) )`
- [L3078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3078) **return_statement** `return E_FAIL;`
- [L3078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3078) **unary_expression** `!ISLEARNED_SKILL(skill_id)`
- [L3080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3080) **assignment_expression** `m_sRunSkill = skill_id`
- [L3083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3083) **assignment_expression** `NetMsg.wSLOT = wSLOT`
- [L3084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3084) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L3086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3086) **return_statement** `return S_OK;`


### GLCharacter::ReqSkillRunReSet — [L3089–3093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3089-L3093)

`HRESULT GLCharacter::ReqSkillRunReSet ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3091) **assignment_expression** `m_sRunSkill = NATIVEID_NULL()`
- [L3091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3091) **call_expression** `NATIVEID_NULL()`
- [L3092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3092) **return_statement** `return S_OK;`


### GLCharacter::ReqGetStorage — [L3098–3111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3098-L3111)

`HRESULT GLCharacter::ReqGetStorage ( DWORD dwChannel, DWORD dwNPCID = 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3100) **call_expression** `IsValidBody()`
- [L3100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3100) **if_statement** `if ( !IsValidBody() )`
- [L3100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3100) **return_statement** `return E_FAIL;`
- [L3100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3100) **unary_expression** `!IsValidBody()`
- [L3101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3101) **call_expression** `IsVALID_STORAGE(dwChannel)`
- [L3101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3101) **if_statement** `if ( IsVALID_STORAGE(dwChannel) )`
- [L3101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3101) **return_statement** `return S_OK;`
- [L3106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3106) **assignment_expression** `NetMsg.dwChannel = dwChannel`
- [L3107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3107) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L3108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3108) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L3110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3110) **return_statement** `return S_OK;`


### GLCharacter::ReqStorageTo — [L3117–3209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3117-L3209)

`HRESULT GLCharacter::ReqStorageTo ( DWORD dwChannel, WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3119) **call_expression** `IsValidBody()`
- [L3119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3119) **if_statement** `if ( !IsValidBody() )`
- [L3119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3119) **return_statement** `return E_FAIL;`
- [L3119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3119) **unary_expression** `!IsValidBody()`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3120) **call_expression** `IsVALID_STORAGE(dwChannel)`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3120) **if_statement** `if ( !IsVALID_STORAGE(dwChannel) )`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3120) **return_statement** `return S_OK;`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3120) **unary_expression** `!IsVALID_STORAGE(dwChannel)`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3121) **call_expression** `ValidWindowOpen()`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3121) **if_statement** `if ( ValidWindowOpen() )`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3121) **return_statement** `return E_FAIL;`
- [L3123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3123) **call_expression** `m_cStorage[dwChannel].FindPosItem ( wPosX, wPosY )`
- [L3123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3123) **init_declarator** `* pInvenItem = m_cStorage[dwChannel].FindPosItem ( wPosX, wPosY )`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3124) **binary_expression** `!VALID_HOLD_ITEM () && !pInvenItem`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3124) **call_expression** `VALID_HOLD_ITEM ()`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3124) **if_statement** `if ( !VALID_HOLD_ITEM () && !pInvenItem )`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3124) **return_statement** `return E_FAIL;`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3124) **unary_expression** `!VALID_HOLD_ITEM ()`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3124) **unary_expression** `!pInvenItem`
- [L3127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3127) **call_expression** `VALID_HOLD_ITEM()`
- [L3127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3127) **if_statement** `if ( VALID_HOLD_ITEM() )`
- [L3129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3129) **call_expression** `GET_HOLD_ITEM()`
- [L3129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3129) **call_expression** `GLItemMan::GetInstance()`
- [L3129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3129) **call_expression** `GLItemMan::GetInstance().GetItem ( GET_HOLD_ITEM().sNativeID )`
- [L3129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3129) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( GET_HOLD_ITEM().sNativeID )`
- [L3130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3130) **if_statement** `if ( !pITEM )`
- [L3130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3130) **return_statement** `return false;`
- [L3130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3130) **unary_expression** `!pITEM`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3134) **binary_expression** `!pITEM->sBasicOp.IsEXCHANGE() && pITEM->sBasicOp.emItemType != ITEM_WRAPPER_BOX`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3134) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_WRAPPER_BOX`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3134) **call_expression** `pITEM->sBasicOp.IsEXCHANGE()`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3134) **if_statement** `if ( !pITEM->sBasicOp.IsEXCHANGE() && pITEM->sBasicOp.emItemType != ITEM_WRAPPER_BOX )`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3134) **return_statement** `return FALSE;`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3134) **unary_expression** `!pITEM->sBasicOp.IsEXCHANGE()`
- [L3138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3138) **call_expression** `IsKEEP_STORAGE(dwChannel)`
- [L3138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3138) **init_declarator** `bKEEP = IsKEEP_STORAGE(dwChannel)`
- [L3140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3140) **binary_expression** `VALID_HOLD_ITEM () && pInvenItem`
- [L3140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3140) **call_expression** `VALID_HOLD_ITEM ()`
- [L3140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3140) **if_statement** `if ( VALID_HOLD_ITEM () && pInvenItem )`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3143) **call_expression** `GET_HOLD_ITEM()`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3143) **if_statement** `if ( !GET_HOLD_ITEM().bVietnamGainItem )`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3143) **unary_expression** `!GET_HOLD_ITEM().bVietnamGainItem`
- [L3147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3147) **if_statement** `if ( !bKEEP )`
- [L3147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3147) **unary_expression** `!bKEEP`
- [L3150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3150) **call_expression** `CInnerInterface::GetInstance()`
- [L3150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3150) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L3150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3150) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L3151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3151) **return_statement** `return E_FAIL;`
- [L3155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3155) **assignment_expression** `NetMsg.dwChannel = dwChannel`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3156) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L3157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3157) **assignment_expression** `NetMsg.wPosX = pInvenItem->wPosX`
- [L3158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3158) **assignment_expression** `NetMsg.wPosY = pInvenItem->wPosY`
- [L3159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3159) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L3162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3162) **if_statement** `if ( pInvenItem )`
- [L3165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3165) **assignment_expression** `NetMsg.dwChannel = dwChannel`
- [L3166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3166) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L3167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3167) **assignment_expression** `NetMsg.wPosX = pInvenItem->wPosX`
- [L3168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3168) **assignment_expression** `NetMsg.wPosY = pInvenItem->wPosY`
- [L3169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3169) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L3171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3171) **call_expression** `VALID_HOLD_ITEM ()`
- [L3171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3171) **if_statement** `if ( VALID_HOLD_ITEM () )`
- [L3174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3174) **call_expression** `GET_HOLD_ITEM()`
- [L3174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3174) **if_statement** `if ( !GET_HOLD_ITEM().bVietnamGainItem )`
- [L3174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3174) **unary_expression** `!GET_HOLD_ITEM().bVietnamGainItem`
- [L3179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3179) **if_statement** `if ( !bKEEP )`
- [L3179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3179) **unary_expression** `!bKEEP`
- [L3182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3182) **call_expression** `CInnerInterface::GetInstance()`
- [L3182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3182) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L3182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3182) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L3183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3183) **return_statement** `return E_FAIL;`
- [L3188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3188) **call_expression** `GET_HOLD_ITEM()`
- [L3188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3188) **call_expression** `GLItemMan::GetInstance()`
- [L3188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3188) **call_expression** `GLItemMan::GetInstance().GetItem ( GET_HOLD_ITEM().sNativeID )`
- [L3188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3188) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( GET_HOLD_ITEM().sNativeID )`
- [L3189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3189) **binary_expression** `pItem&&"<string>"`
- [L3189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3189) **call_expression** `GASSERT(pItem&&"<string>")`
- [L3191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3191) **call_expression** `m_cStorage[dwChannel].IsInsertable ( pItem->sBasicOp.wInvenSizeX, pItem->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L3191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3191) **init_declarator** `bOk = m_cStorage[dwChannel].IsInsertable ( pItem->sBasicOp.wInvenSizeX, pItem->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L3192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3192) **if_statement** `if ( !bOk )`
- [L3192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3192) **unary_expression** `!bOk`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3195) **return_statement** `return E_FAIL;`
- [L3199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3199) **assignment_expression** `NetMsg.dwChannel = dwChannel`
- [L3200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3200) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L3201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3201) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L3202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3202) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L3204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3204) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L3208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3208) **return_statement** `return S_OK;`


### GLCharacter::ReqStorageSkill — [L3215–3255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3215-L3255)

`HRESULT GLCharacter::ReqStorageSkill ( DWORD dwChannel, WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3217) **call_expression** `IsValidBody()`
- [L3217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3217) **if_statement** `if ( !IsValidBody() )`
- [L3217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3217) **return_statement** `return E_FAIL;`
- [L3217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3217) **unary_expression** `!IsValidBody()`
- [L3218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3218) **call_expression** `IsVALID_STORAGE(dwChannel)`
- [L3218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3218) **if_statement** `if ( !IsVALID_STORAGE(dwChannel) )`
- [L3218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3218) **return_statement** `return S_OK;`
- [L3218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3218) **unary_expression** `!IsVALID_STORAGE(dwChannel)`
- [L3219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3219) **call_expression** `ValidWindowOpen()`
- [L3219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3219) **if_statement** `if ( ValidWindowOpen() )`
- [L3219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3219) **return_statement** `return E_FAIL;`
- [L3221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3221) **call_expression** `m_cStorage[dwChannel].FindPosItem ( wPosX, wPosY )`
- [L3221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3221) **init_declarator** `* pInvenItem = m_cStorage[dwChannel].FindPosItem ( wPosX, wPosY )`
- [L3222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3222) **if_statement** `if ( !pInvenItem )`
- [L3222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3222) **return_statement** `return E_FAIL;`
- [L3222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3222) **unary_expression** `!pInvenItem`
- [L3224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3224) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L3225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3225) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L3227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3227) **call_expression** `GLItemMan::GetInstance()`
- [L3227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3227) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L3227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3227) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L3228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3228) **binary_expression** `!pItem \|\| pItem->sBasicOp.emItemType!=ITEM_SKILL`
- [L3228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3228) **binary_expression** `pItem->sBasicOp.emItemType!=ITEM_SKILL`
- [L3228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3228) **if_statement** `if ( !pItem \|\| pItem->sBasicOp.emItemType!=ITEM_SKILL )`
- [L3228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3228) **return_statement** `return E_FAIL;`
- [L3228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3228) **unary_expression** `!pItem`
- [L3230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3230) **init_declarator** `sSKILL_ID = pItem->sSkillBookOp.sSkill_ID`
- [L3232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3232) **call_expression** `ISLEARNED_SKILL(sSKILL_ID)`
- [L3232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3232) **if_statement** `if ( ISLEARNED_SKILL(sSKILL_ID) )`
- [L3235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3235) **return_statement** `return E_FAIL;`
- [L3238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3238) **call_expression** `CHECKLEARNABLE_SKILL(sSKILL_ID)`
- [L3238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3238) **init_declarator** `emSKILL_LEARNCHECK = CHECKLEARNABLE_SKILL(sSKILL_ID)`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3239) **binary_expression** `emSKILL_LEARNCHECK!=EMSKILL_LEARN_OK`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3239) **if_statement** `if ( emSKILL_LEARNCHECK!=EMSKILL_LEARN_OK )`
- [L3242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3242) **return_statement** `return E_FAIL;`
- [L3248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3248) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L3249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3249) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L3250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3250) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L3252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3252) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L3254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3254) **return_statement** `return S_OK;`


### GLCharacter::ReqStorageDrug — [L3260–3407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3260-L3407)

`HRESULT GLCharacter::ReqStorageDrug ( DWORD dwChannel, WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3262) **call_expression** `IsValidBody()`
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3262) **if_statement** `if ( !IsValidBody() )`
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3262) **return_statement** `return E_FAIL;`
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3262) **unary_expression** `!IsValidBody()`
- [L3263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3263) **call_expression** `IsVALID_STORAGE(dwChannel)`
- [L3263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3263) **if_statement** `if ( !IsVALID_STORAGE(dwChannel) )`
- [L3263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3263) **return_statement** `return S_OK;`
- [L3263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3263) **unary_expression** `!IsVALID_STORAGE(dwChannel)`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3264) **call_expression** `ValidWindowOpen()`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3264) **if_statement** `if ( ValidWindowOpen() )`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3264) **return_statement** `return E_FAIL;`
- [L3266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3266) **call_expression** `m_cStorage[dwChannel].FindPosItem ( wPosX, wPosY )`
- [L3266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3266) **init_declarator** `* pInvenItem = m_cStorage[dwChannel].FindPosItem ( wPosX, wPosY )`
- [L3267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3267) **if_statement** `if ( !pInvenItem )`
- [L3267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3267) **return_statement** `return E_FAIL;`
- [L3267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3267) **unary_expression** `!pInvenItem`
- [L3269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3269) **call_expression** `CheckCoolTime( pInvenItem->sItemCustom.sNativeID )`
- [L3269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3269) **if_statement** `if ( CheckCoolTime( pInvenItem->sItemCustom.sNativeID ) )`
- [L3269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3269) **return_statement** `return E_FAIL;`
- [L3272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3272) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L3273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3273) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L3275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3275) **call_expression** `GLItemMan::GetInstance()`
- [L3275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3275) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L3275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3275) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L3276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3276) **if_statement** `if ( !pItem )`
- [L3276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3276) **return_statement** `return E_FAIL;`
- [L3276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3276) **unary_expression** `!pItem`
- [L3279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3279) **call_expression** `SIMPLE_CHECK_ITEM( pItem->sBasicOp.sNativeID )`
- [L3279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3279) **if_statement** `if ( !SIMPLE_CHECK_ITEM( pItem->sBasicOp.sNativeID ) )`
- [L3279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3279) **return_statement** `return S_FALSE;`
- [L3279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3279) **unary_expression** `!SIMPLE_CHECK_ITEM( pItem->sBasicOp.sNativeID )`
- [L3281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3281) **binary_expression** `pItem->sBasicOp.emItemType == ITEM_CURE`
- [L3281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3281) **if_statement** `if ( pItem->sBasicOp.emItemType == ITEM_CURE )`
- [L3285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3285) **call_expression** `GET_PK_LEVEL()`
- [L3285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3285) **init_declarator** `dwPK_LEVEL = GET_PK_LEVEL()`
- [L3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3286) **binary_expression** `dwPK_LEVEL != UINT_MAX`
- [L3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3286) **binary_expression** `dwPK_LEVEL != UINT_MAX && dwPK_LEVEL>GLCONST_CHAR::dwPK_DRUG_ENABLE_LEVEL`
- [L3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3286) **binary_expression** `dwPK_LEVEL>GLCONST_CHAR::dwPK_DRUG_ENABLE_LEVEL`
- [L3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3286) **if_statement** `if ( dwPK_LEVEL != UINT_MAX && dwPK_LEVEL>GLCONST_CHAR::dwPK_DRUG_ENABLE_LEVEL )`
- [L3288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3288) **call_expression** `CInnerInterface::GetInstance()`
- [L3288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3288) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L3288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3288) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L3289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3289) **return_statement** `return E_FAIL;`
- [L3292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3292) **binary_expression** `m_sCONFTING.IsFIGHTING() && !m_sCONFTING.IsRECOVE()`
- [L3292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3292) **call_expression** `m_sCONFTING.IsFIGHTING()`
- [L3292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3292) **call_expression** `m_sCONFTING.IsRECOVE()`
- [L3292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3292) **if_statement** `if ( m_sCONFTING.IsFIGHTING() && !m_sCONFTING.IsRECOVE() )`
- [L3292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3292) **unary_expression** `!m_sCONFTING.IsRECOVE()`
- [L3294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3294) **call_expression** `CInnerInterface::GetInstance()`
- [L3294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3294) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), 0 )`
- [L3294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3294) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L3295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3295) **return_statement** `return E_FAIL;`
- [L3298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3298) **binary_expression** `pItem->sDrugOp.emDrug!=ITEM_DRUG_NONE`
- [L3298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3298) **if_statement** `if ( pItem->sDrugOp.emDrug!=ITEM_DRUG_NONE )`
- [L3301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3301) **switch_statement** `switch ( pItem->sDrugOp.emDrug )`
- [L3303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3303) **case_statement** `case ITEM_DRUG_HP`
- [L3304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3304) **case_statement** `case ITEM_DRUG_MP`
- [L3305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3305) **case_statement** `case ITEM_DRUG_SP`
- [L3306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3306) **case_statement** `case ITEM_DRUG_HP_MP`
- [L3307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3307) **case_statement** `case ITEM_DRUG_MP_SP`
- [L3308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3308) **case_statement** `case ITEM_DRUG_HP_MP_SP`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3309) **case_statement** `case ITEM_DRUG_CURE`
- [L3310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3310) **case_statement** `case ITEM_DRUG_HP_CURE`
- [L3311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3311) **case_statement** `case ITEM_DRUG_HP_MP_SP_CURE`
- [L3312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3312) **case_statement** `case ITEM_DRUG_CP`
- [L3314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3314) **if_statement** `if ( m_bProhibitPotion )`
- [L3316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3316) **call_expression** `CInnerInterface::GetInstance()`
- [L3316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3316) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L3316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3316) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L3317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3317) **return_statement** `return S_FALSE;`
- [L3319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3319) **break_statement** `break;`
- [L3323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3323) **switch_statement** `switch ( pItem->sDrugOp.emDrug )`
- [L3325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3325) **case_statement** `case ITEM_DRUG_HP`
- [L3326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3326) **case_statement** `case ITEM_DRUG_HP_MP`
- [L3327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3327) **case_statement** `case ITEM_DRUG_HP_MP_SP`
- [L3328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3328) **case_statement** `case ITEM_DRUG_HP_CURE`
- [L3329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3329) **case_statement** `case ITEM_DRUG_HP_MP_SP_CURE`
- [L3331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3331) **call_expression** `GLGaeaClient::GetInstance()`
- [L3331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3331) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap ()`
- [L3331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3331) **init_declarator** `pLand = GLGaeaClient::GetInstance().GetActiveMap ()`
- [L3332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3332) **if_statement** `if ( pLand )`
- [L3334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3334) **call_expression** `GLGaeaClient::GetInstance()`
- [L3334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3334) **call_expression** `GLGaeaClient::GetInstance().FindMapNode ( pLand->GetMapID() )`
- [L3334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3334) **call_expression** `pLand->GetMapID()`
- [L3334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3334) **init_declarator** `*pMapNode = GLGaeaClient::GetInstance().FindMapNode ( pLand->GetMapID() )`
- [L3335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3335) **binary_expression** `pMapNode && pMapNode->bBlockHPPotion`
- [L3335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3335) **if_statement** `if ( pMapNode && pMapNode->bBlockHPPotion )`
- [L3337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3337) **call_expression** `CInnerInterface::GetInstance()`
- [L3337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3337) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L3337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3337) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L3338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3338) **return_statement** `return S_FALSE;`
- [L3341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3341) **break_statement** `break;`
- [L3344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3344) **switch_statement** `switch ( pItem->sDrugOp.emDrug )`
- [L3346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3346) **case_statement** `case ITEM_DRUG_HP`
- [L3347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3347) **binary_expression** `m_sHP.wMax == m_sHP.wNow`
- [L3347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3347) **if_statement** `if ( m_sHP.wMax == m_sHP.wNow )`
- [L3347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3347) **return_statement** `return S_FALSE;`
- [L3348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3348) **break_statement** `break;`
- [L3350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3350) **case_statement** `case ITEM_DRUG_MP`
- [L3351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L3351) **binary_expression** `m_sMP.wMax == m_sMP.wNow`
