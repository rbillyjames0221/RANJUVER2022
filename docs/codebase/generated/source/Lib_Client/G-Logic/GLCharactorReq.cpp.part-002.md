# RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp — part 2

[Back to file index](GLCharactorReq.cpp.md)

- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L525) **call_expression** `m_cInventory.IsInsertable ( pItem->sBasicOp.wInvenSizeX, pItem->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L525) **init_declarator** `bOk = m_cInventory.IsInsertable ( pItem->sBasicOp.wInvenSizeX, pItem->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L526) **if_statement** `if ( !bOk )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L526) **unary_expression** `!bOk`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L529) **return_statement** `return E_FAIL;`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L533) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L534) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L536) **assignment_expression** `NetMsg.bUseVietnamInven = sCustom.bVietnamGainItem`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L538) **assignment_expression** `NetMsg.bUseVietnamInven = FALSE`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L540) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L546) **call_expression** `CInnerInterface::GetInstance()`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L546) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L546) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L547) **return_statement** `return E_FAIL;`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L552) **return_statement** `return S_OK;`


### GLCharacter::ReqVNInvenTo — [L556–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L556-L606)

`HRESULT GLCharacter::ReqVNInvenTo ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L558) **call_expression** `IsValidBody()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L558) **if_statement** `if ( !IsValidBody() )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L558) **return_statement** `return E_FAIL;`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L558) **unary_expression** `!IsValidBody()`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L559) **call_expression** `ValidWindowOpen()`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L559) **if_statement** `if ( ValidWindowOpen() )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L559) **return_statement** `return E_FAIL;`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L561) **call_expression** `m_cVietnamInventory.FindPosItem ( wPosX, wPosY )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L561) **init_declarator** `* pInvenItem = m_cVietnamInventory.FindPosItem ( wPosX, wPosY )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L562) **binary_expression** `!VALID_HOLD_ITEM () && !pInvenItem`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L562) **call_expression** `VALID_HOLD_ITEM ()`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L562) **if_statement** `if ( !VALID_HOLD_ITEM () && !pInvenItem )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L562) **return_statement** `return E_FAIL;`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L562) **unary_expression** `!VALID_HOLD_ITEM ()`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L562) **unary_expression** `!pInvenItem`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L565) **call_expression** `GET_HOLD_ITEM()`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L565) **init_declarator** `& sCustom = GET_HOLD_ITEM()`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L568) **binary_expression** `VALID_HOLD_ITEM () && pInvenItem`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L568) **call_expression** `VALID_HOLD_ITEM ()`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L568) **if_statement** `if ( VALID_HOLD_ITEM () && pInvenItem )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L570) **if_statement** `if ( sCustom.bVietnamGainItem )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L573) **assignment_expression** `NetMsg.wPosX = pInvenItem->wPosX`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L574) **assignment_expression** `NetMsg.wPosY = pInvenItem->wPosY`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L575) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L578) **if_statement** `if ( pInvenItem )`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L581) **assignment_expression** `NetMsg.wPosX = pInvenItem->wPosX`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L582) **assignment_expression** `NetMsg.wPosY = pInvenItem->wPosY`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L583) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L585) **binary_expression** `VALID_HOLD_ITEM () && sCustom.bVietnamGainItem`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L585) **call_expression** `VALID_HOLD_ITEM ()`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L585) **if_statement** `if ( VALID_HOLD_ITEM () && sCustom.bVietnamGainItem )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L589) **call_expression** `GET_HOLD_ITEM()`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L589) **call_expression** `GLItemMan::GetInstance()`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L589) **call_expression** `GLItemMan::GetInstance().GetItem ( GET_HOLD_ITEM().sNativeID )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L589) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( GET_HOLD_ITEM().sNativeID )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L590) **binary_expression** `pItem&&"<string>"`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L590) **call_expression** `GASSERT(pItem&&"<string>")`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L592) **call_expression** `m_cVietnamInventory.IsInsertable ( pItem->sBasicOp.wInvenSizeX, pItem->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L592) **init_declarator** `bOk = m_cVietnamInventory.IsInsertable ( pItem->sBasicOp.wInvenSizeX, pItem->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L593) **if_statement** `if ( !bOk )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L593) **unary_expression** `!bOk`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L596) **return_statement** `return E_FAIL;`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L600) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L601) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L603) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L605) **return_statement** `return S_OK;`


### GLCharacter::ReqVietemInvenTo — [L609–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L609-L665)

`HRESULT GLCharacter::ReqVietemInvenTo (WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L612) **binary_expression** `m_dwVietnamInvenCount <= 0`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L612) **if_statement** `if( m_dwVietnamInvenCount <= 0 )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L614) **call_expression** `CInnerInterface::GetInstance()`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L614) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L614) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L615) **return_statement** `return E_FAIL;`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L618) **call_expression** `m_cVietnamInventory.FindPosItem ( wPosX, wPosY )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L618) **init_declarator** `* pInvenItem = m_cVietnamInventory.FindPosItem ( wPosX, wPosY )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L620) **if_statement** `if ( !pInvenItem )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L620) **return_statement** `return E_FAIL;`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L620) **unary_expression** `!pInvenItem`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L622) **call_expression** `GLItemMan::GetInstance()`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L622) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L622) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L623) **if_statement** `if ( !pItem )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L623) **return_statement** `return E_FAIL;`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L623) **unary_expression** `!pItem`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L625) **init_declarator** `wINVENX = pItem->sBasicOp.wInvenSizeX`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L626) **init_declarator** `wINVENY = pItem->sBasicOp.wInvenSizeY`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L647) **init_declarator** `wInsertPosX(0)`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L647) **init_declarator** `wInsertPosY(0)`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L648) **init_declarator** `bITEM_SPACE(FALSE)`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L649) **assignment_expression** `bITEM_SPACE = m_cInventory.FindInsrtable ( wINVENX, wINVENY, wInsertPosX, wInsertPosY )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L649) **call_expression** `m_cInventory.FindInsrtable ( wINVENX, wINVENY, wInsertPosX, wInsertPosY )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L651) **if_statement** `if ( !bITEM_SPACE )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L651) **unary_expression** `!bITEM_SPACE`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L653) **call_expression** `CInnerInterface::GetInstance()`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L653) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L653) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L654) **return_statement** `return E_FAIL;`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L659) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L660) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L662) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L664) **return_statement** `return S_OK;`


### GLCharacter::ReqVNInveReset — [L668–677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L668-L677)

`HRESULT GLCharacter::ReqVNInveReset ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L670) **call_expression** `m_cVietnamInventory.DeleteItemAll()`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L674) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L676) **return_statement** `return S_OK;`


### GLCharacter::ReqGrinding — [L682–799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L682-L799)

`HRESULT GLCharacter::ReqGrinding ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L684) **call_expression** `IsValidBody()`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L684) **if_statement** `if ( !IsValidBody() )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L684) **return_statement** `return E_FAIL;`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L684) **unary_expression** `!IsValidBody()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L685) **call_expression** `GLTradeClient::GetInstance()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L685) **call_expression** `GLTradeClient::GetInstance().Valid()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L685) **if_statement** `if ( GLTradeClient::GetInstance().Valid() )`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L685) **return_statement** `return E_FAIL;`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L688) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L688) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L689) **if_statement** `if ( !pInvenItem )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L689) **return_statement** `return E_FAIL;`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L689) **unary_expression** `!pInvenItem`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L691) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L692) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L694) **call_expression** `GLItemMan::GetInstance()`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L694) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L694) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L695) **if_statement** `if ( !pItem )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L695) **return_statement** `return E_FAIL;`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L695) **unary_expression** `!pItem`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L697) **call_expression** `GET_SLOT_ITEMDATA ( SLOT_HOLD )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L697) **init_declarator** `* pHold = GET_SLOT_ITEMDATA ( SLOT_HOLD )`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L698) **if_statement** `if ( !pHold )`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L698) **return_statement** `return S_FALSE;`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L698) **unary_expression** `!pHold`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L700) **binary_expression** `pHold->sBasicOp.emItemType != ITEM_GRINDING`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L700) **if_statement** `if ( pHold->sBasicOp.emItemType != ITEM_GRINDING )`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L700) **return_statement** `return S_FALSE;`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L702) **binary_expression** `pItem->sBasicOp.emItemType==ITEM_SUIT`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L702) **binary_expression** `pItem->sBasicOp.emItemType==ITEM_SUIT && pItem->sSuitOp.wReModelNum>0`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L702) **binary_expression** `pItem->sSuitOp.wReModelNum>0`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L702) **init_declarator** `bGrinding = pItem->sBasicOp.emItemType==ITEM_SUIT && pItem->sSuitOp.wReModelNum>0`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L703) **if_statement** `if ( !bGrinding )`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L703) **unary_expression** `!bGrinding`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L705) **call_expression** `CInnerInterface::GetInstance()`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L705) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L705) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L706) **return_statement** `return S_FALSE;`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L709) **binary_expression** `pHold->sGrindingOp.emTYPE == EMGRINDING_DAMAGE`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L709) **binary_expression** `pHold->sGrindingOp.emTYPE == EMGRINDING_DAMAGE \|\| pHold->sGrindingOp.emTYPE == EMGRINDING_DEFENSE`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L709) **binary_expression** `pHold->sGrindingOp.emTYPE == EMGRINDING_DEFENSE`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L709) **if_statement** `if ( pHold->sGrindingOp.emTYPE == EMGRINDING_DAMAGE \|\| pHold->sGrindingOp.emTYPE == EMGRINDING_DEFENSE )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L711) **binary_expression** `pInvenItem->sItemCustom.GETGRADE(pHold->sGrindingOp.emTYPE)>=GLCONST_CHAR::wGRADE_MAX`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L711) **call_expression** `pInvenItem->sItemCustom.GETGRADE(pHold->sGrindingOp.emTYPE)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L711) **if_statement** `if ( pInvenItem->sItemCustom.GETGRADE(pHold->sGrindingOp.emTYPE)>=GLCONST_CHAR::wGRADE_MAX )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L713) **call_expression** `CInnerInterface::GetInstance()`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L713) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L713) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L714) **return_statement** `return S_FALSE;`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L719) **binary_expression** `pInvenItem->sItemCustom.GETGRADE(pHold->sGrindingOp.emTYPE)>=GLCONST_CHAR::wGRADE_MAX_REGI`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L719) **call_expression** `pInvenItem->sItemCustom.GETGRADE(pHold->sGrindingOp.emTYPE)`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L719) **if_statement** `if ( pInvenItem->sItemCustom.GETGRADE(pHold->sGrindingOp.emTYPE)>=GLCONST_CHAR::wGRADE_MAX_REGI )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L721) **call_expression** `CInnerInterface::GetInstance()`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L721) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L721) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L722) **return_statement** `return S_FALSE;`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L731) **init_declarator** `cGrade = 0`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L733) **assignment_expression** `cGrade = pInvenItem->sItemCustom.GETGRADE(pHold->sGrindingOp.emTYPE)`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L733) **call_expression** `pInvenItem->sItemCustom.GETGRADE(pHold->sGrindingOp.emTYPE)`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L735) **binary_expression** `cGrade >= GRADE_HIGH`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L735) **binary_expression** `cGrade >= GRADE_HIGH && pHold->sGrindingOp.emLEVEL != EMGRINDING_LEVEL_TOP`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L735) **binary_expression** `pHold->sGrindingOp.emLEVEL != EMGRINDING_LEVEL_TOP`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L735) **if_statement** `if ( cGrade >= GRADE_HIGH && pHold->sGrindingOp.emLEVEL != EMGRINDING_LEVEL_TOP )`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L737) **call_expression** `CInnerInterface::GetInstance()`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L737) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L737) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L738) **return_statement** `return S_FALSE;`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L740) **binary_expression** `cGrade >=GRADE_NORMAL`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L740) **binary_expression** `cGrade >=GRADE_NORMAL && pHold->sGrindingOp.emLEVEL < EMGRINDING_LEVEL_HIGH`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L740) **binary_expression** `pHold->sGrindingOp.emLEVEL < EMGRINDING_LEVEL_HIGH`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L740) **if_statement** `if ( cGrade >=GRADE_NORMAL && pHold->sGrindingOp.emLEVEL < EMGRINDING_LEVEL_HIGH )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L742) **call_expression** `CInnerInterface::GetInstance()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L742) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L742) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L743) **return_statement** `return S_FALSE;`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L748) **binary_expression** `cGrade >= GRADE_HIGH`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L748) **binary_expression** `cGrade >= GRADE_HIGH && pItem->sGrindingOp.emLEVEL != EMGRINDING_LEVEL_TOP`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L748) **binary_expression** `pItem->sGrindingOp.emLEVEL != EMGRINDING_LEVEL_TOP`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L748) **if_statement** `if ( cGrade >= GRADE_HIGH && pItem->sGrindingOp.emLEVEL != EMGRINDING_LEVEL_TOP )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L750) **call_expression** `CInnerInterface::GetInstance()`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L750) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L750) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L751) **return_statement** `return S_FALSE;`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L755) **binary_expression** `cGrade >= GRADE_HIGH`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L755) **if_statement** `if ( cGrade >= GRADE_HIGH )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L757) **binary_expression** `GLCONST_CHAR::wUSE_GRADE_NUM[cGrade-GRADE_HIGH] > GET_SLOT_ITEM(SLOT_HOLD).wTurnNum`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L757) **binary_expression** `cGrade-GRADE_HIGH`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L757) **call_expression** `GET_SLOT_ITEM(SLOT_HOLD)`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L757) **if_statement** `if ( GLCONST_CHAR::wUSE_GRADE_NUM[cGrade-GRADE_HIGH] > GET_SLOT_ITEM(SLOT_HOLD).wTurnNum )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L759) **binary_expression** `cGrade-GRADE_HIGH`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L759) **call_expression** `CInnerInterface::GetInstance()`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L759) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), GLCONST_CHAR::wUSE_GRADE_NUM[cGrade-GRADE_HIGH] )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L759) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L760) **return_statement** `return S_FALSE;`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L773) **binary_expression** `pItem->sSuitOp.gdDamage == GLPADATA(0,0)`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L773) **call_expression** `GLPADATA(0,0)`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L773) **if_statement** `if ( pItem->sSuitOp.gdDamage == GLPADATA(0,0) )`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L775) **binary_expression** `pHold->sGrindingOp.emCLASS != EMGRINDING_CLASS_CLOTH`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L775) **if_statement** `if ( pHold->sGrindingOp.emCLASS != EMGRINDING_CLASS_CLOTH )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L777) **call_expression** `CInnerInterface::GetInstance()`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L777) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L777) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L778) **return_statement** `return S_FALSE;`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L783) **binary_expression** `pHold->sGrindingOp.emCLASS != EMGRINDING_CLASS_ARM`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L783) **if_statement** `if ( pHold->sGrindingOp.emCLASS != EMGRINDING_CLASS_ARM )`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L785) **call_expression** `CInnerInterface::GetInstance()`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L785) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L785) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L786) **return_statement** `return S_FALSE;`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L793) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L794) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L796) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L798) **return_statement** `return S_OK;`


### GLCharacter::ReqDisguise — [L801–863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L801-L863)

`HRESULT GLCharacter::ReqDisguise ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L803) **call_expression** `IsValidBody()`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L803) **if_statement** `if ( !IsValidBody() )`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L803) **return_statement** `return E_FAIL;`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L803) **unary_expression** `!IsValidBody()`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L804) **call_expression** `GLTradeClient::GetInstance()`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L804) **call_expression** `GLTradeClient::GetInstance().Valid()`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L804) **if_statement** `if ( GLTradeClient::GetInstance().Valid() )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L804) **return_statement** `return E_FAIL;`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L807) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L807) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L808) **if_statement** `if ( !pInvenItem )`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L808) **return_statement** `return E_FAIL;`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L808) **unary_expression** `!pInvenItem`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L810) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L811) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L813) **call_expression** `GLItemMan::GetInstance()`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L813) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L813) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L814) **if_statement** `if ( !pItem )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L814) **return_statement** `return E_FAIL;`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L814) **unary_expression** `!pItem`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L816) **call_expression** `GET_SLOT_ITEMDATA ( SLOT_HOLD )`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L816) **init_declarator** `* pHold = GET_SLOT_ITEMDATA ( SLOT_HOLD )`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L817) **if_statement** `if ( !pHold )`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L817) **return_statement** `return S_FALSE;`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L817) **unary_expression** `!pHold`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L819) **call_expression** `pHold->sBasicOp.IsDISGUISE()`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L819) **if_statement** `if ( !pHold->sBasicOp.IsDISGUISE() )`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L819) **return_statement** `return S_FALSE;`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L819) **unary_expression** `!pHold->sBasicOp.IsDISGUISE()`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L821) **call_expression** `pItem->sBasicOp.IsDISGUISE()`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L821) **if_statement** `if ( pItem->sBasicOp.IsDISGUISE() )`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L823) **call_expression** `CInnerInterface::GetInstance()`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L823) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L823) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L824) **return_statement** `return S_FALSE;`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L827) **binary_expression** `( pHold->sBasicOp.dwReqCharClass & pItem->sBasicOp.dwReqCharClass ) == NULL`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L827) **binary_expression** `pHold->sBasicOp.dwReqCharClass & pItem->sBasicOp.dwReqCharClass`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L827) **if_statement** `if ( ( pHold->sBasicOp.dwReqCharClass & pItem->sBasicOp.dwReqCharClass ) == NULL )`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L829) **call_expression** `CInnerInterface::GetInstance()`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L829) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L829) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L830) **return_statement** `return S_FALSE;`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L833) **binary_expression** `pHold->sBasicOp.emItemType != ITEM_SUIT`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L833) **if_statement** `if ( pHold->sBasicOp.emItemType != ITEM_SUIT )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L835) **call_expression** `CInnerInterface::GetInstance()`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L835) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L835) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L836) **return_statement** `return S_FALSE;`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L839) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_SUIT`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L839) **if_statement** `if ( pItem->sBasicOp.emItemType != ITEM_SUIT )`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L841) **call_expression** `CInnerInterface::GetInstance()`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L841) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L841) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L842) **return_statement** `return S_FALSE;`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L845) **binary_expression** `pHold->sSuitOp.emSuit != pItem->sSuitOp.emSuit`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L845) **if_statement** `if ( pHold->sSuitOp.emSuit != pItem->sSuitOp.emSuit )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L847) **call_expression** `CInnerInterface::GetInstance()`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L847) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L847) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L848) **return_statement** `return S_FALSE;`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L851) **binary_expression** `pInvenItem->sItemCustom.nidDISGUISE!=SNATIVEID(false)`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L851) **call_expression** `SNATIVEID(false)`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L851) **if_statement** `if ( pInvenItem->sItemCustom.nidDISGUISE!=SNATIVEID(false) )`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L853) **call_expression** `CInnerInterface::GetInstance()`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L853) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L853) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L854) **return_statement** `return S_FALSE;`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L858) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L859) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L860) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L862) **return_statement** `return S_OK;`


### GLCharacter::ReqCleanser — [L865–901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L865-L901)

`HRESULT GLCharacter::ReqCleanser ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L867) **call_expression** `IsValidBody()`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L867) **if_statement** `if ( !IsValidBody() )`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L867) **return_statement** `return E_FAIL;`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L867) **unary_expression** `!IsValidBody()`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L868) **call_expression** `GLTradeClient::GetInstance()`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L868) **call_expression** `GLTradeClient::GetInstance().Valid()`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L868) **if_statement** `if ( GLTradeClient::GetInstance().Valid() )`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L868) **return_statement** `return E_FAIL;`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L871) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L871) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L872) **if_statement** `if ( !pInvenItem )`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L872) **return_statement** `return E_FAIL;`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L872) **unary_expression** `!pInvenItem`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L874) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L875) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L877) **call_expression** `GLItemMan::GetInstance()`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L877) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L877) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L878) **if_statement** `if ( !pItem )`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L878) **return_statement** `return E_FAIL;`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L878) **unary_expression** `!pItem`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L880) **call_expression** `GET_SLOT_ITEMDATA ( SLOT_HOLD )`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L880) **init_declarator** `* pHold = GET_SLOT_ITEMDATA ( SLOT_HOLD )`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L881) **if_statement** `if ( !pHold )`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L881) **return_statement** `return S_FALSE;`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L881) **unary_expression** `!pHold`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L889) **binary_expression** `pInvenItem->sItemCustom.nidDISGUISE==SNATIVEID(false)`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L889) **call_expression** `SNATIVEID(false)`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L889) **if_statement** `if ( pInvenItem->sItemCustom.nidDISGUISE==SNATIVEID(false) )`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L891) **call_expression** `CInnerInterface::GetInstance()`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L891) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L891) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L892) **return_statement** `return S_FALSE;`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L896) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L897) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L898) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L900) **return_statement** `return S_OK;`


### GLCharacter::ReqCharCard — [L903–926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L903-L926)

`HRESULT GLCharacter::ReqCharCard ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L909) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L909) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L910) **if_statement** `if ( !pInvenItem )`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L910) **return_statement** `return E_FAIL;`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L910) **unary_expression** `!pInvenItem`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L912) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L913) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L915) **call_expression** `GLItemMan::GetInstance()`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L915) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L915) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L916) **if_statement** `if ( !pItem )`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L916) **return_statement** `return E_FAIL;`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L916) **unary_expression** `!pItem`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L921) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L922) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L923) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L925) **return_statement** `return S_OK;`


### GLCharacter::ReqStorageCard — [L929–967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L929-L967)

`HRESULT GLCharacter::ReqStorageCard ( WORD wPosX, WORD wPosY, WORD wSTORAGE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L935) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L935) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L936) **if_statement** `if ( !pInvenItem )`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L936) **return_statement** `return E_FAIL;`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L936) **unary_expression** `!pInvenItem`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L938) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L939) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L941) **call_expression** `GLItemMan::GetInstance()`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L941) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L941) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L942) **if_statement** `if ( !pItem )`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L942) **unary_expression** `!pItem`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L944) **call_expression** `CInnerInterface::GetInstance()`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L944) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L944) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L945) **return_statement** `return E_FAIL;`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L954) **binary_expression** `EMSTORAGE_CHANNEL-1`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L954) **binary_expression** `wSTORAGE < 1`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L954) **binary_expression** `wSTORAGE < 1 \|\| wSTORAGE>=(EMSTORAGE_CHANNEL-1)`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L954) **binary_expression** `wSTORAGE>=(EMSTORAGE_CHANNEL-1)`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L954) **if_statement** `if ( wSTORAGE < 1 \|\| wSTORAGE>=(EMSTORAGE_CHANNEL-1) )`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L956) **call_expression** `CInnerInterface::GetInstance()`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L956) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L956) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L957) **return_statement** `return E_FAIL;`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L961) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L962) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L963) **assignment_expression** `NetMsg.wSTORAGE = wSTORAGE`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L964) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L966) **return_statement** `return S_OK;`


### GLCharacter::ReqInvenLineCard — [L969–1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L969-L1006)

`HRESULT GLCharacter::ReqInvenLineCard ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L975) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L975) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L976) **if_statement** `if ( !pInvenItem )`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L976) **return_statement** `return E_FAIL;`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L976) **unary_expression** `!pInvenItem`
- [L978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L978) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L979) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L981) **call_expression** `GLItemMan::GetInstance()`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L981) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L981) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L982) **if_statement** `if ( !pItem )`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L982) **unary_expression** `!pItem`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L984) **call_expression** `CInnerInterface::GetInstance()`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L984) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L984) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L985) **return_statement** `return E_FAIL;`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L994) **binary_expression** `EM_INVENSIZE_Y-EM_INVEN_DEF_SIZE_Y`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L994) **binary_expression** `EM_INVENSIZE_Y-EM_INVEN_DEF_SIZE_Y-1`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L994) **binary_expression** `m_wINVENLINE >= (EM_INVENSIZE_Y-EM_INVEN_DEF_SIZE_Y-1)`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L994) **if_statement** `if ( m_wINVENLINE >= (EM_INVENSIZE_Y-EM_INVEN_DEF_SIZE_Y-1) )`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L996) **call_expression** `CInnerInterface::GetInstance()`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L996) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L996) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L997) **return_statement** `return E_FAIL;`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1001) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1002) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1003) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1005) **return_statement** `return S_OK;`


### GLCharacter::ReqRemodelOpenCard — [L1008–1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1008-L1033)

`HRESULT GLCharacter::ReqRemodelOpenCard ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1014) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1014) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1015) **if_statement** `if ( !pInvenItem )`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1015) **return_statement** `return E_FAIL;`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1015) **unary_expression** `!pInvenItem`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1017) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1018) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1020) **call_expression** `GLItemMan::GetInstance()`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1020) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1020) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1021) **if_statement** `if ( !pItem )`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1021) **unary_expression** `!pItem`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1023) **call_expression** `CInnerInterface::GetInstance()`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1023) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1023) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1024) **return_statement** `return E_FAIL;`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1028) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1029) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1030) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1032) **return_statement** `return S_OK;`


### GLCharacter::ReqGabargeOpenCard — [L1035–1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1035-L1056)

`HRESULT GLCharacter::ReqGabargeOpenCard ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1037) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1037) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1038) **if_statement** `if ( !pInvenItem )`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1038) **return_statement** `return E_FAIL;`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1038) **unary_expression** `!pInvenItem`
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1040) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1041) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1043) **call_expression** `GLItemMan::GetInstance()`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1043) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1043) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1044) **if_statement** `if ( !pItem )`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1044) **unary_expression** `!pItem`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1046) **call_expression** `CInnerInterface::GetInstance()`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1046) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1046) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1047) **return_statement** `return E_FAIL;`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1051) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1052) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1053) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1055) **return_statement** `return S_OK;`


### GLCharacter::ReqStorageOpenCard — [L1059–1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1059-L1093)

`HRESULT GLCharacter::ReqStorageOpenCard ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1066) **call_expression** `CInnerInterface::GetInstance()`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1066) **call_expression** `CInnerInterface::GetInstance().IsStorageWindowOpen ()`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1066) **if_statement** `if ( CInnerInterface::GetInstance().IsStorageWindowOpen () )`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1066) **return_statement** `return E_FAIL;`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1068) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1068) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1069) **if_statement** `if ( !pInvenItem )`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1069) **return_statement** `return E_FAIL;`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1069) **unary_expression** `!pInvenItem`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1071) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1072) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1074) **call_expression** `GLItemMan::GetInstance()`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1074) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1074) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1075) **if_statement** `if ( !pItem )`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1075) **unary_expression** `!pItem`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1077) **call_expression** `CInnerInterface::GetInstance()`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1077) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1077) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1078) **return_statement** `return E_FAIL;`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1088) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1089) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1090) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1092) **return_statement** `return S_OK;`


### GLCharacter::ReqStorageCloseCard — [L1095–1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1095-L1104)

`HRESULT GLCharacter::ReqStorageCloseCard()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1101) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1103) **return_statement** `return S_OK;`


### GLCharacter::ReqPremiumSet — [L1106–1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1106-L1137)

`HRESULT GLCharacter::ReqPremiumSet ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1112) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1112) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1113) **if_statement** `if ( !pInvenItem )`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1113) **return_statement** `return E_FAIL;`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1113) **unary_expression** `!pInvenItem`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1115) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1116) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1118) **call_expression** `GLItemMan::GetInstance()`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1118) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1118) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1119) **if_statement** `if ( !pItem )`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1119) **unary_expression** `!pItem`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1121) **call_expression** `CInnerInterface::GetInstance()`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1121) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1121) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1122) **return_statement** `return E_FAIL;`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1132) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L1133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1133) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1134) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1136) **return_statement** `return S_OK;`


### GLCharacter::ReqInvenHairChange — [L1139–1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1139-L1170)

`HRESULT GLCharacter::ReqInvenHairChange ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1145) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1145) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1146) **if_statement** `if ( !pInvenItem )`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1146) **return_statement** `return E_FAIL;`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1146) **unary_expression** `!pInvenItem`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1148) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1149) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1151) **call_expression** `GLItemMan::GetInstance()`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1151) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1151) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1152) **if_statement** `if ( !pItem )`
- [L1152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1152) **unary_expression** `!pItem`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1154) **call_expression** `CInnerInterface::GetInstance()`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1154) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1154) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1155) **return_statement** `return E_FAIL;`
- [L1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1165) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1166) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1167) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1169) **return_statement** `return S_OK;`


### GLCharacter::ReqInvenHairStyleChange — [L1175–1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1175-L1187)

`HRESULT GLCharacter::ReqInvenHairStyleChange ( WORD wHairStyle )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1178) **assignment_expression** `NetMsg.wPosX = m_wInvenPosX1`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1179) **assignment_expression** `NetMsg.wPosY = m_wInvenPosY1`
- [L1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1180) **assignment_expression** `NetMsg.wHairStyle = wHairStyle`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1181) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1183) **assignment_expression** `m_wInvenPosX1 = 0`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1184) **assignment_expression** `m_wInvenPosY1 = 0`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1186) **return_statement** `return S_OK;`


### GLCharacter::InvenHairStyleChange — [L1192–1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1192-L1220)

`HRESULT GLCharacter::InvenHairStyleChange ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1198) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1198) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1199) **if_statement** `if ( !pInvenItem )`
- [L1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1199) **return_statement** `return E_FAIL;`
- [L1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1199) **unary_expression** `!pInvenItem`
- [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1201) **call_expression** `GLItemMan::GetInstance()`
- [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1201) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1201) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1202) **if_statement** `if ( !pItem )`
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1202) **unary_expression** `!pItem`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1204) **call_expression** `CInnerInterface::GetInstance()`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1204) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1204) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1205) **return_statement** `return E_FAIL;`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1214) **call_expression** `CInnerInterface::GetInstance()`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1214) **call_expression** `CInnerInterface::GetInstance().ShowGroupFocus( HAIRSTYLECARD_WINDOW )`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1216) **assignment_expression** `m_wInvenPosX1 = wPosX`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1217) **assignment_expression** `m_wInvenPosY1 = wPosY`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1219) **return_statement** `return S_OK;`


### GLCharacter::ReqInvenHairColorChange — [L1225–1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1225-L1237)

`HRESULT GLCharacter::ReqInvenHairColorChange ( WORD wHairColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1228) **assignment_expression** `NetMsg.wPosX = m_wInvenPosX2`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1229) **assignment_expression** `NetMsg.wPosY = m_wInvenPosY2`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1230) **assignment_expression** `NetMsg.wHairColor = wHairColor`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1231) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1233) **assignment_expression** `m_wInvenPosX2 = 0`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1234) **assignment_expression** `m_wInvenPosY2 = 0`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1236) **return_statement** `return S_OK;`


### GLCharacter::InvenHairColorChange — [L1242–1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1242-L1270)

`HRESULT GLCharacter::InvenHairColorChange ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1248) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1248) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1249) **if_statement** `if ( !pInvenItem )`
- [L1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1249) **return_statement** `return E_FAIL;`
- [L1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1249) **unary_expression** `!pInvenItem`
- [L1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1251) **call_expression** `GLItemMan::GetInstance()`
- [L1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1251) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1251) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1252) **if_statement** `if ( !pItem )`
- [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1252) **unary_expression** `!pItem`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1254) **call_expression** `CInnerInterface::GetInstance()`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1254) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1254) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1255) **return_statement** `return E_FAIL;`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1264) **call_expression** `DoModal( ID2GAMEINTEXT("<string>"), MODAL_INFOMATION, OK, MODAL_HAIRCOLOR_INFO )`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1264) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1266) **assignment_expression** `m_wInvenPosX2 = wPosX`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1267) **assignment_expression** `m_wInvenPosY2 = wPosY`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1269) **return_statement** `return S_OK;`


### GLCharacter::ReqInvenFaceChange — [L1273–1304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1273-L1304)

`HRESULT GLCharacter::ReqInvenFaceChange ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1279) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1279) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1280) **if_statement** `if ( !pInvenItem )`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1280) **return_statement** `return E_FAIL;`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1280) **unary_expression** `!pInvenItem`
- [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1282) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1283) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L1285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1285) **call_expression** `GLItemMan::GetInstance()`
- [L1285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1285) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1285) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1286) **if_statement** `if ( !pItem )`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1286) **unary_expression** `!pItem`
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1288) **call_expression** `CInnerInterface::GetInstance()`
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1288) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1288) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1289) **return_statement** `return E_FAIL;`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1299) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1300) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1301) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1303) **return_statement** `return S_OK;`


### GLCharacter::ReqInvenFaceStyleChange — [L1309–1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1309-L1321)

`HRESULT GLCharacter::ReqInvenFaceStyleChange ( WORD wFaceStyle )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1312) **assignment_expression** `NetMsg.wPosX = m_wInvenPosX1`
- [L1313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1313) **assignment_expression** `NetMsg.wPosY = m_wInvenPosY1`
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1314) **assignment_expression** `NetMsg.wFaceStyle = wFaceStyle`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1315) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1317) **assignment_expression** `m_wInvenPosX1 = 0`
- [L1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1318) **assignment_expression** `m_wInvenPosY1 = 0`
- [L1320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1320) **return_statement** `return S_OK;`


### GLCharacter::InvenFaceStyleChange — [L1326–1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1326-L1344)

`HRESULT GLCharacter::InvenFaceStyleChange ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1328) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1328) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1329) **if_statement** `if ( !pInvenItem )`
- [L1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1329) **return_statement** `return E_FAIL;`
- [L1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1329) **unary_expression** `!pInvenItem`
- [L1331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1331) **call_expression** `GLItemMan::GetInstance()`
- [L1331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1331) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1331) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1332) **if_statement** `if ( !pItem )`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1332) **unary_expression** `!pItem`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1334) **call_expression** `CInnerInterface::GetInstance()`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1334) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1334) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1335) **return_statement** `return E_FAIL;`
- [L1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1338) **call_expression** `CInnerInterface::GetInstance()`
- [L1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1338) **call_expression** `CInnerInterface::GetInstance().ShowGroupFocus( FACE_CHANGE_WINDOW )`
- [L1340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1340) **assignment_expression** `m_wInvenPosX1 = wPosX`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1341) **assignment_expression** `m_wInvenPosY1 = wPosY`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1343) **return_statement** `return S_OK;`


### GLCharacter::InvenGenderChange — [L1346–1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1346-L1376)

`HRESULT GLCharacter::InvenGenderChange ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1348) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1348) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1349) **if_statement** `if ( !pInvenItem )`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1349) **return_statement** `return E_FAIL;`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1349) **unary_expression** `!pInvenItem`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1351) **call_expression** `GLItemMan::GetInstance()`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1351) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1351) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1352) **if_statement** `if ( !pItem )`
- [L1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1352) **unary_expression** `!pItem`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1354) **call_expression** `CInnerInterface::GetInstance()`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1354) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1354) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1355) **return_statement** `return E_FAIL;`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1358) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_GENDER_CHANGE`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1358) **if_statement** `if ( pItem->sBasicOp.emItemType != ITEM_GENDER_CHANGE )`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1360) **call_expression** `CInnerInterface::GetInstance()`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1360) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1360) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1361) **return_statement** `return E_FAIL;`
- [L1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1364) **binary_expression** `m_emClass == GLCC_EXTREME_M`
- [L1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1364) **binary_expression** `m_emClass == GLCC_EXTREME_M \|\| m_emClass == GLCC_EXTREME_W`
- [L1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1364) **binary_expression** `m_emClass == GLCC_EXTREME_W`
- [L1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1364) **if_statement** `if ( m_emClass == GLCC_EXTREME_M \|\| m_emClass == GLCC_EXTREME_W )`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1366) **call_expression** `CInnerInterface::GetInstance()`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1366) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1366) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1367) **return_statement** `return E_FAIL;`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1370) **call_expression** `DoModal( ID2GAMEINTEXT("<string>"), MODAL_INFOMATION, YESNO, MODAL_GENDER_CHANGE )`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1370) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1372) **assignment_expression** `m_wInvenPosX1 = wPosX`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1373) **assignment_expression** `m_wInvenPosY1 = wPosY`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1375) **return_statement** `return S_OK;`


### GLCharacter::ReqInvenGenderChange — [L1378–1391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1378-L1391)

`HRESULT GLCharacter::ReqInvenGenderChange ( WORD wFace, WORD wHair )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1381) **assignment_expression** `NetMsg.wPosX = m_wInvenPosX1`
- [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1382) **assignment_expression** `NetMsg.wPosY = m_wInvenPosY1`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1383) **assignment_expression** `NetMsg.wFace = wFace`
- [L1384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1384) **assignment_expression** `NetMsg.wHair = wHair`
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1385) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1387) **assignment_expression** `m_wInvenPosX1 = 0`
- [L1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1388) **assignment_expression** `m_wInvenPosY1 = 0`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1390) **return_statement** `return S_OK;`


### GLCharacter::InvenRename — [L1394–1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1394-L1422)

`HRESULT GLCharacter::InvenRename ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1400) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1400) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1401) **if_statement** `if ( !pInvenItem )`
- [L1401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1401) **return_statement** `return E_FAIL;`
- [L1401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1401) **unary_expression** `!pInvenItem`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1403) **call_expression** `GLItemMan::GetInstance()`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1403) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1403) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1404) **if_statement** `if ( !pItem )`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1404) **unary_expression** `!pItem`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1406) **call_expression** `CInnerInterface::GetInstance()`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1406) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1406) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1407) **return_statement** `return E_FAIL;`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1416) **call_expression** `DoModal ( ID2GAMEINTEXT("<string>"), MODAL_INPUT, EDITBOX, MODAL_CHAR_RENAME)`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1416) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1418) **assignment_expression** `m_wInvenPosX1 = wPosX`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1419) **assignment_expression** `m_wInvenPosY1 = wPosY`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1421) **return_statement** `return S_OK;`


### GLCharacter::ReqInvenRename — [L1424–1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1424-L1471)

`HRESULT GLCharacter::ReqInvenRename ( const char* szCharName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1426) **if_statement** `if( !szCharName )`
- [L1426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1426) **unary_expression** `!szCharName`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1427) **return_statement** `return S_FALSE;`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1434) **if_statement** `if ( !m_pCheckString )`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1434) **return_statement** `return S_FALSE;`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1434) **unary_expression** `!m_pCheckString`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1436) **call_expression** `m_pCheckString(strTEMP)`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1436) **if_statement** `if ( !m_pCheckString(strTEMP) )`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1436) **unary_expression** `!m_pCheckString(strTEMP)`
- [L1438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1438) **call_expression** `CInnerInterface::GetInstance()`
- [L1438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1438) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>"))`
- [L1438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1438) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1439) **return_statement** `return S_FALSE;`
- [L1445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1445) **call_expression** `STRUTIL::CheckVietnamString( strTEMP )`
- [L1445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1445) **if_statement** `if( STRUTIL::CheckVietnamString( strTEMP ) )`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1447) **call_expression** `CInnerInterface::GetInstance()`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1447) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>"))`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1447) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1448) **return_statement** `return S_FALSE;`
- [L1454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1454) **call_expression** `STRUTIL::CheckString( strTEMP )`
- [L1454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1454) **init_declarator** `bFILTER0 = STRUTIL::CheckString( strTEMP )`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1455) **call_expression** `CRanFilter::GetInstance()`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1455) **call_expression** `CRanFilter::GetInstance().NameFilter( strTEMP )`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1455) **init_declarator** `bFILTER1 = CRanFilter::GetInstance().NameFilter( strTEMP )`
- [L1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1456) **binary_expression** `bFILTER0 \|\| bFILTER1`
- [L1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1456) **if_statement** `if ( bFILTER0 \|\| bFILTER1 )`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1458) **call_expression** `CInnerInterface::GetInstance()`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1458) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEEXTEXT("<string>") )`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1458) **call_expression** `ID2GAMEEXTEXT("<string>")`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1459) **return_statement** `return S_FALSE;`
- [L1463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1463) **assignment_expression** `NetMsg.wPosX = m_wInvenPosX1`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1464) **assignment_expression** `NetMsg.wPosY = m_wInvenPosY1`
- [L1465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1465) **call_expression** `StringCchCopy ( NetMsg.szName, CHAR_SZNAME, szCharName )`
- [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1466) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1468) **assignment_expression** `m_wInvenPosX1 = 0`
- [L1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1469) **assignment_expression** `m_wInvenPosY1 = 0`
- [L1470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1470) **return_statement** `return S_OK;`


### GLCharacter::ResetSkillStats — [L1474–1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1474-L1499)

`HRESULT GLCharacter::ResetSkillStats ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1480) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1480) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1481) **if_statement** `if ( !pInvenItem )`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1481) **return_statement** `return E_FAIL;`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1481) **unary_expression** `!pInvenItem`
- [L1483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1483) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1484) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1486) **call_expression** `GLItemMan::GetInstance()`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1486) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1486) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1487) **if_statement** `if ( !pItem )`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1487) **unary_expression** `!pItem`
- [L1489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1489) **call_expression** `CInnerInterface::GetInstance()`
- [L1489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1489) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1489) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1490) **return_statement** `return E_FAIL;`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1493) **call_expression** `DoModal( ID2GAMEINTEXT("<string>"), MODAL_INFOMATION, YESNO, MODAL_RESET_SKILLSTATS )`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1493) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1495) **assignment_expression** `m_wInvenPosX1 = wPosX`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1496) **assignment_expression** `m_wInvenPosY1 = wPosY`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1498) **return_statement** `return S_OK;`


### GLCharacter::ReqResetSkillStats — [L1501–1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1501-L1509)

`HRESULT GLCharacter::ReqResetSkillStats ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1504) **assignment_expression** `NetMsg.wPosX = m_wInvenPosX1`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1505) **assignment_expression** `NetMsg.wPosY = m_wInvenPosY1`
- [L1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1506) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1508) **return_statement** `return S_OK;`


### GLCharacter::ReqInvenVietnamGet — [L1512–1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1512-L1542)

`HRESULT GLCharacter::ReqInvenVietnamGet ( WORD wPosX, WORD wPosY, bool bGetExp )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1517) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1517) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1518) **if_statement** `if ( !pInvenItem )`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1518) **return_statement** `return E_FAIL;`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1518) **unary_expression** `!pInvenItem`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1520) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1521) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1523) **call_expression** `GLItemMan::GetInstance()`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1523) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1523) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1524) **if_statement** `if ( !pItem )`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1524) **unary_expression** `!pItem`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1526) **if_statement** `if( bGetExp )`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1528) **call_expression** `CInnerInterface::GetInstance()`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1528) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1528) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1530) **call_expression** `CInnerInterface::GetInstance()`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1530) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1530) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L1532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1532) **return_statement** `return E_FAIL;`
- [L1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1536) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1537) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1538) **assignment_expression** `NetMsg.bGetExp = bGetExp`
- [L1539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1539) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1541) **return_statement** `return S_OK;`


### GLCharacter::ReqInvenDrug — [L1545–2032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1545-L2032)

`HRESULT GLCharacter::ReqInvenDrug ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1547) **call_expression** `IsValidBody()`
- [L1547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1547) **if_statement** `if ( !IsValidBody() )`
- [L1547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1547) **return_statement** `return E_FAIL;`
- [L1547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1547) **unary_expression** `!IsValidBody()`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1548) **call_expression** `ValidWindowOpen()`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1548) **if_statement** `if ( ValidWindowOpen() )`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1548) **return_statement** `return E_FAIL;`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1550) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1550) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1551) **if_statement** `if ( !pInvenItem )`
- [L1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1551) **return_statement** `return E_FAIL;`
- [L1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1551) **unary_expression** `!pInvenItem`
- [L1553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1553) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1554) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1556) **call_expression** `GLItemMan::GetInstance()`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1556) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1556) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L1557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1557) **if_statement** `if ( !pItem )`
- [L1557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1557) **return_statement** `return E_FAIL;`
- [L1557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1557) **unary_expression** `!pItem`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1559) **call_expression** `GET_SLOT_ITEMDATA ( SLOT_HOLD )`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1559) **init_declarator** `* pHold = GET_SLOT_ITEMDATA ( SLOT_HOLD )`
- [L1561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1561) **binary_expression** `pItem->sBasicOp.emItemType == ITEM_CURE`
- [L1561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1561) **if_statement** `if ( pItem->sBasicOp.emItemType == ITEM_CURE )`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1567) **call_expression** `SIMPLE_CHECK_ITEM( pItem->sBasicOp.sNativeID )`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1567) **if_statement** `if ( !SIMPLE_CHECK_ITEM( pItem->sBasicOp.sNativeID ) )`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1567) **return_statement** `return S_FALSE;`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1567) **unary_expression** `!SIMPLE_CHECK_ITEM( pItem->sBasicOp.sNativeID )`
- [L1569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1569) **call_expression** `GET_PK_LEVEL()`
- [L1569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1569) **init_declarator** `dwPK_LEVEL = GET_PK_LEVEL()`
- [L1570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1570) **binary_expression** `dwPK_LEVEL != UINT_MAX`
- [L1570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1570) **binary_expression** `dwPK_LEVEL != UINT_MAX && dwPK_LEVEL>GLCONST_CHAR::dwPK_DRUG_ENABLE_LEVEL`
- [L1570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L1570) **binary_expression** `dwPK_LEVEL>GLCONST_CHAR::dwPK_DRUG_ENABLE_LEVEL`
