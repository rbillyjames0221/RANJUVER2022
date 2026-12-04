# RanSource/Lib_Client/G-Logic/GLLandMan.cpp — part 3

[Back to file index](GLLandMan.cpp.md)

- [L1889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1889) **binary_expression** `m_LandTree.GetCellNum()>pQuadNode->dwCID`
- [L1889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1889) **binary_expression** `m_LandTree.GetCellNum()>pQuadNode->dwCID&&"<string>"`
- [L1889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1889) **call_expression** `GASSERT(m_LandTree.GetCellNum()>pQuadNode->dwCID&&"<string>")`
- [L1889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1889) **call_expression** `m_LandTree.GetCellNum()`
- [L1891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1891) **assignment_expression** `pLandNode = pQuadNode->pData`
- [L1892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1892) **continue_statement** `continue;`
- [L1892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1892) **if_statement** `if( !pLandNode )`
- [L1892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1892) **unary_expression** `!pLandNode`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1894) **assignment_expression** `pCur = pLandNode->m_PCList.m_pHead`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1895) **assignment_expression** `pCur = pCur->pNext`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1895) **for_statement** `for ( ; pCur; pCur = pCur->pNext )`
- [L1897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1897) **assignment_expression** `dwClientID = pCur->Data->m_dwClientID`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1898) **binary_expression** `dwClientID != dwReqClientID`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1898) **if_statement** `if ( dwClientID != dwReqClientID )`
- [L1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1900) **call_expression** `GLGaeaServer::GetInstance()`
- [L1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1900) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( dwClientID, (LPVOID) nmg )`
- [L1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1900) **cast_expression** `(LPVOID) nmg`
- [L1905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1905) **return_statement** `return S_OK;`


### GLLandMan::SendMsgPC — [L1908–1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1908-L1922)

`HRESULT GLLandMan::SendMsgPC ( const LPNET_MSG_GENERIC &nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1910) **init_declarator** `* pCharNode = m_GlobPCList.m_pHead`
- [L1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1911) **init_declarator** `dwClientID = 0`
- [L1912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1912) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L1912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1912) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L1914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1914) **init_declarator** `pChar = pCharNode->Data`
- [L1915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1915) **continue_statement** `continue;`
- [L1915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1915) **if_statement** `if( !pChar )`
- [L1915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1915) **unary_expression** `!pChar`
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1917) **assignment_expression** `dwClientID = pChar->m_dwClientID`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1918) **call_expression** `GLGaeaServer::GetInstance()`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1918) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( dwClientID, (LPVOID) nmg )`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1918) **cast_expression** `(LPVOID) nmg`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1921) **return_statement** `return S_OK;`


### GLLandMan::UpdateItem — [L1924–1965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1924-L1965)

`HRESULT GLLandMan::UpdateItem ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1928) **init_declarator** `* pCurItem = m_GlobItemList.m_pHead`
- [L1929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1929) **while_statement** `while ( pCurItem )`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1932) **init_declarator** `pItem = pCurItem->Data`
- [L1933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1933) **continue_statement** `continue;`
- [L1933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1933) **if_statement** `if( !pItem )`
- [L1933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1933) **unary_expression** `!pItem`
- [L1935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1935) **call_expression** `pItem->Update(fElapsedTime)`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1938) **assignment_expression** `pCurItem = pCurItem->pNext`
- [L1942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1942) **call_expression** `DropOutItem ( pItem->dwGlobID )`
- [L1942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1942) **call_expression** `pItem->IsDropOut()`
- [L1942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1942) **if_statement** `if ( pItem->IsDropOut() )`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1947) **init_declarator** `* pCurMoney = m_GlobMoneyList.m_pHead`
- [L1948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1948) **while_statement** `while ( pCurMoney )`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1951) **init_declarator** `* pMoney= pCurMoney->Data`
- [L1952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1952) **continue_statement** `continue;`
- [L1952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1952) **if_statement** `if( !pMoney )`
- [L1952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1952) **unary_expression** `!pMoney`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1954) **call_expression** `pMoney->Update(fElapsedTime)`
- [L1957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1957) **assignment_expression** `pCurMoney = pCurMoney->pNext`
- [L1961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1961) **call_expression** `DropOutMoney ( pMoney->dwGlobID )`
- [L1961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1961) **call_expression** `pMoney->IsDropOut()`
- [L1961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1961) **if_statement** `if ( pMoney->IsDropOut() )`
- [L1964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1964) **return_statement** `return S_OK;`


### GLLandMan::DropSaveCommission — [L1967–1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1967-L1985)

`BOOL GLLandMan::DropSaveCommission()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1969) **init_declarator** `*pCurCrow = m_GlobCROWList.m_pHead`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1970) **while_statement** `while ( pCurCrow )`
- [L1972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1972) **init_declarator** `pCrow = pCurCrow->Data`
- [L1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1973) **continue_statement** `continue;`
- [L1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1973) **if_statement** `if( !pCrow )`
- [L1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1973) **unary_expression** `!pCrow`
- [L1976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1976) **if_statement** `if ( pCrow->m_bNpcRecall )`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1978) **call_expression** `GLGaeaServer::GetInstance()`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1978) **call_expression** `GLGaeaServer::GetInstance().SaveNpcCommissionDB( pCrow->m_dwCallCharID, pCrow->m_dwCallUserID, pCrow->m_lnCommission )`
- [L1981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1981) **assignment_expression** `pCurCrow = pCurCrow->pNext`
- [L1984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1984) **return_statement** `return TRUE;`


### GLLandMan::UpdateCrow — [L1987–2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1987-L2089)

`HRESULT GLLandMan::UpdateCrow ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1989) **binary_expression** `m_GlobPCList.m_dwAmount > 0`
- [L1989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1989) **binary_expression** `m_GlobPCList.m_dwAmount > 0 \|\| m_bEmulator`
- [L1989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1989) **if_statement** `if ( m_GlobPCList.m_dwAmount > 0 \|\| m_bEmulator )`
- [L1991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1991) **call_expression** `PROFILE_BEGIN("<string>")`
- [L1992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1992) **init_declarator** `*pCurCrow = m_GlobCROWList.m_pHead`
- [L1993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1993) **while_statement** `while ( pCurCrow )`
- [L1995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1995) **init_declarator** `pCrow = pCurCrow->Data`
- [L1996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1996) **continue_statement** `continue;`
- [L1996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1996) **if_statement** `if( !pCrow )`
- [L1996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1996) **unary_expression** `!pCrow`
- [L1998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1998) **call_expression** `pCrow->FrameMove ( fTime, fElapsedTime )`
- [L2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2001) **binary_expression** `pCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_AUTODROP`
- [L2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2001) **if_statement** `if ( pCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_AUTODROP )`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2003) **binary_expression** `pCrow->GetAge () > pCrow->m_pCrowData->m_sAction.m_fLiveTime`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2003) **call_expression** `pCrow->GetAge ()`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2003) **if_statement** `if ( pCrow->GetAge () > pCrow->m_pCrowData->m_sAction.m_fLiveTime )`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2005) **call_expression** `DropOutCrow ( pCrow->m_dwGlobID )`
- [L2010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2010) **if_statement** `if ( pCrow->m_bNpcRecall )`
- [L2012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2012) **call_expression** `CTime::GetCurrentTime()`
- [L2012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2012) **call_expression** `CTime::GetCurrentTime().GetTime()`
- [L2012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2012) **init_declarator** `tCurTime = CTime::GetCurrentTime().GetTime()`
- [L2013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2013) **binary_expression** `pCrow->m_tGenTime + pCrow->m_pCrowData->m_dwGenTime`
- [L2013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2013) **init_declarator** `tGenTime = pCrow->m_tGenTime + pCrow->m_pCrowData->m_dwGenTime`
- [L2015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2015) **binary_expression** `tCurTime > tGenTime`
- [L2015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2015) **if_statement** `if ( tCurTime > tGenTime )`
- [L2017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2017) **call_expression** `GLGaeaServer::GetInstance()`
- [L2017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2017) **call_expression** `GLGaeaServer::GetInstance().SaveNpcCommission( pCrow->m_dwCallCharID, pCrow->m_dwCallUserID, pCrow->m_lnCommission )`
- [L2018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2018) **call_expression** `DropOutCrow ( pCrow->m_dwGlobID )`
- [L2022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2022) **assignment_expression** `pCurCrow = pCurCrow->pNext`
- [L2024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2024) **call_expression** `pCrow->ISDIE()`
- [L2024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2024) **if_statement** `if ( pCrow->ISDIE() )`
- [L2026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2026) **call_expression** `m_listDelGlobIDEx.remove(pCrow->m_dwGlobID)`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2027) **call_expression** `DropOutCrow ( pCrow->m_dwGlobID )`
- [L2030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2030) **call_expression** `PROFILE_END("<string>")`
- [L2032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2032) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2033) **init_declarator** `*pCurMaterial = m_GlobMaterialList.m_pHead`
- [L2034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2034) **while_statement** `while ( pCurMaterial )`
- [L2036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2036) **init_declarator** `pMaterial = pCurMaterial->Data`
- [L2037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2037) **continue_statement** `continue;`
- [L2037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2037) **if_statement** `if( !pMaterial )`
- [L2037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2037) **unary_expression** `!pMaterial`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2039) **call_expression** `pMaterial->FrameMove ( fTime, fElapsedTime )`
- [L2042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2042) **binary_expression** `pMaterial->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_AUTODROP`
- [L2042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2042) **if_statement** `if ( pMaterial->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_AUTODROP )`
- [L2044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2044) **binary_expression** `pMaterial->GetAge () > pMaterial->m_pCrowData->m_sAction.m_fLiveTime`
- [L2044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2044) **call_expression** `pMaterial->GetAge ()`
- [L2044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2044) **if_statement** `if ( pMaterial->GetAge () > pMaterial->m_pCrowData->m_sAction.m_fLiveTime )`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2046) **call_expression** `DropOutMaterial ( pMaterial->m_dwGlobID )`
- [L2049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2049) **assignment_expression** `pCurMaterial = pCurMaterial->pNext`
- [L2051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2051) **call_expression** `pMaterial->ISDIE()`
- [L2051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2051) **if_statement** `if ( pMaterial->ISDIE() )`
- [L2053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2053) **call_expression** `m_listDelGlobIDExMat.remove(pMaterial->m_dwGlobID)`
- [L2054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2054) **call_expression** `DropOutMaterial ( pMaterial->m_dwGlobID )`
- [L2057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2057) **call_expression** `PROFILE_END("<string>")`
- [L2060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2060) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2061) **init_declarator** `*pCurCrow = m_GlobBOSSCROWList.m_pHead`
- [L2062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2062) **while_statement** `while ( pCurCrow )`
- [L2064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2064) **init_declarator** `pCrow = pCurCrow->Data`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2065) **continue_statement** `continue;`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2065) **if_statement** `if( !pCrow )`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2065) **unary_expression** `!pCrow`
- [L2067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2067) **call_expression** `pCrow->FrameMove ( fTime, fElapsedTime )`
- [L2070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2070) **binary_expression** `pCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_AUTODROP`
- [L2070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2070) **if_statement** `if ( pCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_AUTODROP )`
- [L2072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2072) **binary_expression** `pCrow->GetAge () > pCrow->m_pCrowData->m_sAction.m_fLiveTime`
- [L2072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2072) **call_expression** `pCrow->GetAge ()`
- [L2072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2072) **if_statement** `if ( pCrow->GetAge () > pCrow->m_pCrowData->m_sAction.m_fLiveTime )`
- [L2074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2074) **call_expression** `DropOutCrow ( pCrow->m_dwGlobID )`
- [L2078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2078) **assignment_expression** `pCurCrow = pCurCrow->pNext`
- [L2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2080) **call_expression** `pCrow->ISDIE()`
- [L2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2080) **if_statement** `if ( pCrow->ISDIE() )`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2082) **call_expression** `m_listDelGlobIDEx.remove(pCrow->m_dwGlobID)`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2083) **call_expression** `DropOutCrow ( pCrow->m_dwGlobID )`
- [L2086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2086) **call_expression** `PROFILE_END("<string>")`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2088) **return_statement** `return S_OK;`


### GLLandMan::IsDeleteInstantMap — [L2091–2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2091-L2103)

`BOOL GLLandMan::IsDeleteInstantMap ( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2093) **call_expression** `IsInstantMap()`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2093) **if_statement** `if( !IsInstantMap() )`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2093) **return_statement** `return FALSE;`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2093) **unary_expression** `!IsInstantMap()`
- [L2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2094) **binary_expression** `m_GlobPCList.m_dwAmount == 0`
- [L2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2094) **if_statement** `if( m_GlobPCList.m_dwAmount == 0 )`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2096) **assignment_expression** `m_fInstantMapDeleteTime += fElapsedTime`
- [L2097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2097) **call_expression** `IsExcessiveLimitTime()`
- [L2097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2097) **if_statement** `if( !IsExcessiveLimitTime() )`
- [L2097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2097) **return_statement** `return TRUE;`
- [L2097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2097) **unary_expression** `!IsExcessiveLimitTime()`
- [L2098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2098) **assignment_expression** `m_fInstantMapDeleteTime = 0.0f`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2100) **binary_expression** `m_fInstantMapDeleteTime >= INSTANTMAP_DELETE_TIME`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2100) **if_statement** `if( m_fInstantMapDeleteTime >= INSTANTMAP_DELETE_TIME )`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2100) **return_statement** `return TRUE;`
- [L2102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2102) **return_statement** `return FALSE;`


### GLLandMan::IsExcessiveLimitTime — [L2105–2120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2105-L2120)

`BOOL GLLandMan::IsExcessiveLimitTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2107) **call_expression** `GetLevelEtcFunc()`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2107) **init_declarator** `*pLevelEtcFunc = GetLevelEtcFunc()`
- [L2108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2108) **if_statement** `if( pLevelEtcFunc )`
- [L2110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2110) **if_statement** `if( pLevelEtcFunc->m_bUseFunction[EMETCFUNC_LIMITTIME] )`
- [L2112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2112) **binary_expression** `m_fElapsedLimitTime / 60.0f`
- [L2112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2112) **cast_expression** `(int)(m_fElapsedLimitTime / 60.0f)`
- [L2112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2112) **init_declarator** `nLimitMinute = (int)(m_fElapsedLimitTime / 60.0f)`
- [L2113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2113) **binary_expression** `nLimitMinute >= pLevelEtcFunc->m_sLimitTime.nLimitMinute`
- [L2113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2113) **if_statement** `if( nLimitMinute >= pLevelEtcFunc->m_sLimitTime.nLimitMinute )`
- [L2115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2115) **return_statement** `return FALSE;`
- [L2119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2119) **return_statement** `return TRUE;`


### GLLandMan::MoveOutInstantMap — [L2122–2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2122-L2257)

`BOOL GLLandMan::MoveOutInstantMap( PGLCHAR pChar )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2124) **if_statement** `if ( !pChar )`
- [L2124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2124) **unary_expression** `!pChar`
- [L2126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2126) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>" )`
- [L2127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2127) **return_statement** `return FALSE;`
- [L2130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2130) **call_expression** `GLGaeaServer::GetInstance()`
- [L2130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2130) **init_declarator** `& glGaeaServer = GLGaeaServer::GetInstance()`
- [L2132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2132) **init_declarator** `* pInLandMan = NULL`
- [L2133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2133) **init_declarator** `* pInGateMan = NULL`
- [L2134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2134) **init_declarator** `pInGate = NULL`
- [L2135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2135) **init_declarator** `vPos(0,0,0)`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2137) **init_declarator** `* pOutGateMan = NULL`
- [L2138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2138) **init_declarator** `pOutGate = NULL`
- [L2141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2141) **assignment_expression** `pOutGateMan = &GetLandGateMan()`
- [L2141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2141) **call_expression** `GetLandGateMan()`
- [L2142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2142) **if_statement** `if( !pOutGateMan )`
- [L2142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2142) **unary_expression** `!pOutGateMan`
- [L2144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2144) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", pChar->m_dwCharID, pChar->m_szName )`
- [L2145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2145) **return_statement** `return FALSE;`
- [L2148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2148) **init_declarator** `dwGateID = 0`
- [L2149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2149) **init_declarator** `dwOutGateID = 0`
- [L2151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2151) **init_declarator** `sCurMapID = m_sMapID`
- [L2152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2152) **init_declarator** `*pMapNode = NULL`
- [L2154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2154) **assignment_expression** `dwGateID = 0`
- [L2154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2154) **binary_expression** `dwGateID < pOutGateMan->GetNumLandGate()`
- [L2154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2154) **call_expression** `pOutGateMan->GetNumLandGate()`
- [L2154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2154) **for_statement** `for( dwGateID = 0; dwGateID < pOutGateMan->GetNumLandGate(); dwGateID++ )`
- [L2154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2154) **update_expression** `dwGateID++`
- [L2156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2156) **assignment_expression** `pOutGate = pOutGateMan->FindLandGate ( dwGateID )`
- [L2156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2156) **call_expression** `pOutGateMan->FindLandGate ( dwGateID )`
- [L2157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2157) **break_statement** `break;`
- [L2157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2157) **if_statement** `if( pOutGate )`
- [L2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2161) **if_statement** `if( !pOutGate )`
- [L2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2161) **unary_expression** `!pOutGate`
- [L2163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2163) **assignment_expression** `dwOutGateID = GLCONST_CHAR::dwSTARTGATE[pChar->m_wSchool]`
- [L2164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2164) **assignment_expression** `sMoveMapId = GLCONST_CHAR::nidSTARTMAP[pChar->m_wSchool]`
- [L2166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2166) **assignment_expression** `pMapNode = glGaeaServer.FindMapNode ( sMoveMapId )`
- [L2166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2166) **call_expression** `glGaeaServer.FindMapNode ( sMoveMapId )`
- [L2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2167) **if_statement** `if ( !pMapNode )`
- [L2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2167) **unary_expression** `!pMapNode`
- [L2169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2169) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", pChar->m_dwCharID, pChar->m_szName, sMoveMapId.wMainID, sMoveMapId.wSubID )`
- [L2170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2170) **return_statement** `return FALSE;`
- [L2173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2173) **init_declarator** `* pInLandMan = NULL`
- [L2174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2174) **init_declarator** `* pInGateMan = NULL`
- [L2175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2175) **assignment_expression** `pInLandMan = glGaeaServer.GetByMapID ( pOutGate->GetToMapID() )`
- [L2175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2175) **call_expression** `glGaeaServer.GetByMapID ( pOutGate->GetToMapID() )`
- [L2175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2175) **call_expression** `pOutGate->GetToMapID()`
- [L2176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2176) **if_statement** `if ( !pInLandMan )`
- [L2176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2176) **unary_expression** `!pInLandMan`
- [L2178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2178) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", pChar->m_dwCharID, pChar->m_szName, pOutGate->GetToMapID().wMainID, pOutGate->GetToMapID().wSubID )`
- [L2178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2178) **call_expression** `pOutGate->GetToMapID()`
- [L2179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2179) **return_statement** `return FALSE;`
- [L2182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2182) **assignment_expression** `dwOutGateID = pOutGate->GetToGateID()`
- [L2182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2182) **call_expression** `pOutGate->GetToGateID()`
- [L2186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2186) **assignment_expression** `pInGateMan = &pInLandMan->GetLandGateMan ()`
- [L2186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2186) **call_expression** `pInLandMan->GetLandGateMan ()`
- [L2187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2187) **if_statement** `if ( !pInGateMan )`
- [L2187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2187) **unary_expression** `!pInGateMan`
- [L2189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2189) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", pChar->m_dwCharID, pChar->m_szName )`
- [L2190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2190) **return_statement** `return FALSE;`
- [L2193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2193) **assignment_expression** `pInGate = pInGateMan->FindLandGate ( dwOutGateID )`
- [L2193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2193) **call_expression** `pInGateMan->FindLandGate ( dwOutGateID )`
- [L2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2194) **if_statement** `if ( !pInGate )`
- [L2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2194) **unary_expression** `!pInGate`
- [L2196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2196) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", pChar->m_dwCharID, pChar->m_szName, pOutGate->GetToMapID().wMainID, pOutGate->GetToMapID().wSubID, pOutGate->GetToGateID() )`
- [L2196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2196) **call_expression** `pOutGate->GetToGateID()`
- [L2196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2196) **call_expression** `pOutGate->GetToMapID()`
- [L2197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2197) **return_statement** `return FALSE;`
- [L2200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2200) **assignment_expression** `sMoveMapId = pInLandMan->GetMapID()`
- [L2200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2200) **call_expression** `pInLandMan->GetMapID()`
- [L2202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2202) **assignment_expression** `pMapNode = glGaeaServer.FindMapNode ( sMoveMapId )`
- [L2202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2202) **call_expression** `glGaeaServer.FindMapNode ( sMoveMapId )`
- [L2203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2203) **if_statement** `if ( !pMapNode )`
- [L2203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2203) **unary_expression** `!pMapNode`
- [L2205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2205) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", pChar->m_dwCharID, pChar->m_szName, sMoveMapId.wMainID, sMoveMapId.wSubID )`
- [L2206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2206) **return_statement** `return FALSE;`
- [L2209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2209) **assignment_expression** `vPos = pInGate->GetGenPos ( DxLandGate::GEN_RENDUM )`
- [L2209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2209) **call_expression** `pInGate->GetGenPos ( DxLandGate::GEN_RENDUM )`
- [L2214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2214) **call_expression** `glGaeaServer.DropOutPET ( pChar->m_dwPetGUID, true, true )`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2216) **call_expression** `glGaeaServer.SaveVehicle( pChar->m_dwClientID, pChar->m_dwGaeaID, true )`
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2219) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2219) **for_statement** `for ( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2219) **init_declarator** `i=0`
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2219) **update_expression** `++i`
- [L2220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2220) **call_expression** `glGaeaServer.DropOutSummon ( pChar->m_dwSummonGUID_FLD[i] )`
- [L2222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2222) **binary_expression** `pMapNode->dwFieldSID!=glGaeaServer.GetFieldSvrID()`
- [L2222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2222) **call_expression** `glGaeaServer.GetFieldSvrID()`
- [L2222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2222) **if_statement** `if ( pMapNode->dwFieldSID!=glGaeaServer.GetFieldSvrID() )`
- [L2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2225) **assignment_expression** `NetMsgAg.sMAPID = sMoveMapId`
- [L2226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2226) **assignment_expression** `NetMsgAg.dwGATEID = dwOutGateID`
- [L2227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2227) **assignment_expression** `NetMsgAg.vPOS = vPos`
- [L2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2228) **call_expression** `GLGaeaServer::GetInstance()`
- [L2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2228) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( pChar->m_dwClientID, &NetMsgAg )`
- [L2230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2230) **call_expression** `glGaeaServer.RequestInvenRecallThisSvr ( pChar, sMoveMapId, dwOutGateID, vPos )`
- [L2230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2230) **init_declarator** `bOK = glGaeaServer.RequestInvenRecallThisSvr ( pChar, sMoveMapId, dwOutGateID, vPos )`
- [L2231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2231) **if_statement** `if( !bOK )`
- [L2231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2231) **unary_expression** `!bOK`
- [L2233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2233) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", pChar->m_dwCharID, pChar->m_szName, m_sMapID.wMainID, m_sMapID.wSubID )`
- [L2234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2234) **return_statement** `return FALSE;`
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2238) **binary_expression** `sCurMapID != pChar->m_sMapID`
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2238) **if_statement** `if ( sCurMapID != pChar->m_sMapID )`
- [L2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2240) **binary_expression** `i<EMBLOW_MULTI`
- [L2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2240) **call_expression** `pChar->DISABLEBLOW ( i )`
- [L2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2240) **for_statement** `for ( int i=0; i<EMBLOW_MULTI; ++i )`
- [L2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2240) **init_declarator** `i=0`
- [L2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2240) **update_expression** `++i`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2241) **binary_expression** `i<SKILLFACT_SIZE`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2241) **call_expression** `pChar->DISABLESKEFF ( i )`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2241) **for_statement** `for ( int i=0; i<SKILLFACT_SIZE; ++i )`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2241) **init_declarator** `i=0`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2241) **update_expression** `++i`
- [L2242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2242) **call_expression** `pChar->DISABLEALLLANDEFF()`
- [L2245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2245) **call_expression** `pChar->ResetAction()`
- [L2250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2250) **assignment_expression** `NetRecallFB.emFB = EMREQ_RECALL_FB_OK`
- [L2251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2251) **assignment_expression** `NetRecallFB.sMAPID = sMoveMapId`
- [L2252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2252) **assignment_expression** `NetRecallFB.vPOS = vPos`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2253) **call_expression** `GLGaeaServer::GetInstance()`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2253) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( pChar->m_dwClientID, &NetRecallFB )`
- [L2256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2256) **return_statement** `return TRUE;`


### GLLandMan::FrameMoveInstantMap — [L2259–2384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2259-L2384)

`void GLLandMan::FrameMoveInstantMap( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2261) **call_expression** `IsInstantMap()`
- [L2261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2261) **if_statement** `if( !IsInstantMap() )`
- [L2261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2261) **return_statement** `return;`
- [L2261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2261) **unary_expression** `!IsInstantMap()`
- [L2262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2262) **binary_expression** `m_GlobPCList.m_dwAmount == 0`
- [L2262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2262) **if_statement** `if( m_GlobPCList.m_dwAmount == 0 )`
- [L2262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2262) **return_statement** `return;`
- [L2267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2267) **call_expression** `IsPartyInstantMap()`
- [L2267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2267) **if_statement** `if( IsPartyInstantMap() )`
- [L2269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2269) **init_declarator** `* pCharNode = m_GlobPCList.m_pHead`
- [L2270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2270) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L2270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2270) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L2272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2272) **init_declarator** `pChar = pCharNode->Data`
- [L2273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2273) **continue_statement** `continue;`
- [L2273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2273) **if_statement** `if( !pChar )`
- [L2273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2273) **unary_expression** `!pChar`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2275) **if_statement** `if( pChar->m_bInstanceDropOut )`
- [L2277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2277) **assignment_expression** `pChar->m_fInstanceDropTimer += fElapsedTime`
- [L2278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2278) **binary_expression** `pChar->m_fInstanceDropTimer >= (float) INSTANT_MAP_CHAR_DROP_TIME`
- [L2278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2278) **cast_expression** `(float) INSTANT_MAP_CHAR_DROP_TIME`
- [L2278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2278) **if_statement** `if ( pChar->m_fInstanceDropTimer >= (float) INSTANT_MAP_CHAR_DROP_TIME )`
- [L2280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2280) **assignment_expression** `pChar->m_bInstanceDropOut = FALSE`
- [L2281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2281) **assignment_expression** `pChar->m_fInstanceDropTimer = 0.0f`
- [L2286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2286) **binary_expression** `pChar->GetPartyID() != GetInstantMapHostID()`
- [L2286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2286) **call_expression** `GetInstantMapHostID()`
- [L2286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2286) **call_expression** `pChar->GetPartyID()`
- [L2286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2286) **if_statement** `if( pChar->GetPartyID() != GetInstantMapHostID() )`
- [L2288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2288) **call_expression** `MoveOutInstantMap( pChar )`
- [L2288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2288) **init_declarator** `bMove = MoveOutInstantMap( pChar )`
- [L2289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2289) **if_statement** `if ( !bMove )`
- [L2289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2289) **unary_expression** `!bMove`
- [L2291–2292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2291-L2292) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", pChar->m_dwCharID, pChar->m_szName, m_sMapID.wMainID, m_sMapID.wSubID )`
- [L2295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2295) **assignment_expression** `pChar->m_bInstanceDropOut = TRUE`
- [L2296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2296) **assignment_expression** `pChar->m_fInstanceDropTimer = 0.0f`
- [L2304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2304) **init_declarator** `* pCharNode = m_GlobPCList.m_pHead`
- [L2305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2305) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L2305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2305) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L2307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2307) **init_declarator** `pChar = pCharNode->Data`
- [L2308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2308) **continue_statement** `continue;`
- [L2308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2308) **if_statement** `if( !pChar )`
- [L2308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2308) **unary_expression** `!pChar`
- [L2309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2309) **if_statement** `if( pChar->m_bInstanceDropOut )`
- [L2311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2311) **assignment_expression** `pChar->m_fInstanceDropTimer += fElapsedTime`
- [L2312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2312) **binary_expression** `pChar->m_fInstanceDropTimer >= (float) INSTANT_MAP_CHAR_DROP_TIME`
- [L2312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2312) **cast_expression** `(float) INSTANT_MAP_CHAR_DROP_TIME`
- [L2312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2312) **if_statement** `if ( pChar->m_fInstanceDropTimer >= (float) INSTANT_MAP_CHAR_DROP_TIME )`
- [L2314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2314) **assignment_expression** `pChar->m_bInstanceDropOut = FALSE`
- [L2315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2315) **assignment_expression** `pChar->m_fInstanceDropTimer = 0.0f`
- [L2320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2320) **binary_expression** `pChar->m_dwGaeaID != GetInstantMapHostID()`
- [L2320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2320) **call_expression** `GetInstantMapHostID()`
- [L2320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2320) **if_statement** `if( pChar->m_dwGaeaID != GetInstantMapHostID() )`
- [L2322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2322) **call_expression** `MoveOutInstantMap( pChar )`
- [L2322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2322) **init_declarator** `bMove = MoveOutInstantMap( pChar )`
- [L2323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2323) **if_statement** `if ( !bMove )`
- [L2323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2323) **unary_expression** `!bMove`
- [L2325–2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2325-L2326) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", pChar->m_dwCharID, pChar->m_szName, m_sMapID.wMainID, m_sMapID.wSubID )`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2329) **assignment_expression** `pChar->m_bInstanceDropOut = TRUE`
- [L2330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2330) **assignment_expression** `pChar->m_fInstanceDropTimer = 0.0f`
- [L2336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2336) **call_expression** `GetLevelEtcFunc()`
- [L2336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2336) **init_declarator** `*pLevelEtcFunc = GetLevelEtcFunc()`
- [L2337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2337) **if_statement** `if( pLevelEtcFunc )`
- [L2339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2339) **binary_expression** `m_nLastSendRemainTime != -1.0f`
- [L2339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2339) **binary_expression** `pLevelEtcFunc->m_bUseFunction[EMETCFUNC_LIMITTIME] && m_nLastSendRemainTime != -1.0f`
- [L2339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2339) **if_statement** `if( pLevelEtcFunc->m_bUseFunction[EMETCFUNC_LIMITTIME] && m_nLastSendRemainTime != -1.0f )`
- [L2341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2341) **assignment_expression** `m_fElapsedLimitTime += fElapsedTime`
- [L2343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2343) **binary_expression** `m_fElapsedLimitTime / 60.0f`
- [L2343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2343) **cast_expression** `(int)(m_fElapsedLimitTime / 60.0f)`
- [L2343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2343) **init_declarator** `nLimitMinute = (int)(m_fElapsedLimitTime / 60.0f)`
- [L2344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2344) **binary_expression** `nLimitMinute >= pLevelEtcFunc->m_sLimitTime.nLimitMinute`
- [L2344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2344) **if_statement** `if( nLimitMinute >= pLevelEtcFunc->m_sLimitTime.nLimitMinute )`
- [L2347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2347) **assignment_expression** `NetMsg.nRemainTime = 0`
- [L2349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2349) **init_declarator** `* pCharNode = m_GlobPCList.m_pHead`
- [L2350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2350) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L2350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2350) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L2352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2352) **init_declarator** `pChar = pCharNode->Data`
- [L2353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2353) **continue_statement** `continue;`
- [L2353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2353) **if_statement** `if( !pChar )`
- [L2353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2353) **unary_expression** `!pChar`
- [L2355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2355) **call_expression** `GLGaeaServer::GetInstance()`
- [L2355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2355) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( pChar->m_dwClientID, &NetMsg )`
- [L2358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2358) **assignment_expression** `m_nLastSendRemainTime = -1.0f`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2360) **binary_expression** `m_nLastSendRemainTime != nLimitMinute`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2360) **binary_expression** `nLimitMinute % pLevelEtcFunc->m_sLimitTime.nTellTermMinute`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2360) **binary_expression** `nLimitMinute % pLevelEtcFunc->m_sLimitTime.nTellTermMinute == 0`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2360) **binary_expression** `nLimitMinute % pLevelEtcFunc->m_sLimitTime.nTellTermMinute == 0 && m_nLastSendRemainTime != nLimitMinute`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2360) **if_statement** `if( nLimitMinute % pLevelEtcFunc->m_sLimitTime.nTellTermMinute == 0 && m_nLastSendRemainTime != nLimitMinute )`
- [L2364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2364) **assignment_expression** `NetMsg.nRemainTime = pLevelEtcFunc->m_sLimitTime.nLimitMinute - nLimitMinute`
- [L2364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2364) **binary_expression** `pLevelEtcFunc->m_sLimitTime.nLimitMinute - nLimitMinute`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2366) **init_declarator** `* pCharNode = m_GlobPCList.m_pHead`
- [L2367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2367) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L2367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2367) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L2369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2369) **init_declarator** `pChar = pCharNode->Data`
- [L2370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2370) **continue_statement** `continue;`
- [L2370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2370) **if_statement** `if( !pChar )`
- [L2370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2370) **unary_expression** `!pChar`
- [L2372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2372) **call_expression** `GLGaeaServer::GetInstance()`
- [L2372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2372) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( pChar->m_dwClientID, &NetMsg )`
- [L2375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2375) **assignment_expression** `m_nLastSendRemainTime = nLimitMinute`


### GLLandMan::FrameMove — [L2386–2545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2386-L2545)

`HRESULT GLLandMan::FrameMove ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2390) **call_expression** `GLGaeaServer::GetInstance()`
- [L2390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2390) **init_declarator** `& glGaeaServer = GLGaeaServer::GetInstance()`
- [L2392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2392) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2393) **assignment_expression** `hr = UpdateItem ( fTime, fElapsedTime )`
- [L2393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2393) **call_expression** `UpdateItem ( fTime, fElapsedTime )`
- [L2394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2394) **call_expression** `FAILED(hr)`
- [L2394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2394) **if_statement** `if ( FAILED(hr) )`
- [L2396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2396) **call_expression** `PROFILE_END("<string>")`
- [L2397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2397) **return_statement** `return hr;`
- [L2399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2399) **call_expression** `PROFILE_END("<string>")`
- [L2401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2401) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2402) **assignment_expression** `hr = UpdateCrow ( fTime, fElapsedTime )`
- [L2402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2402) **call_expression** `UpdateCrow ( fTime, fElapsedTime )`
- [L2403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2403) **call_expression** `FAILED(hr)`
- [L2403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2403) **if_statement** `if ( FAILED(hr) )`
- [L2405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2405) **call_expression** `PROFILE_END("<string>")`
- [L2406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2406) **return_statement** `return hr;`
- [L2408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2408) **call_expression** `PROFILE_END("<string>")`
- [L2410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2410) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2411) **assignment_expression** `hr = m_MobSchMan.FrameMove ( fTime, fElapsedTime )`
- [L2411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2411) **call_expression** `m_MobSchMan.FrameMove ( fTime, fElapsedTime )`
- [L2412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2412) **call_expression** `FAILED(hr)`
- [L2412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2412) **if_statement** `if ( FAILED(hr) )`
- [L2414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2414) **call_expression** `PROFILE_END("<string>")`
- [L2415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2415) **return_statement** `return hr;`
- [L2417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2417) **call_expression** `PROFILE_END("<string>")`
- [L2419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2419) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2422) **call_expression** `m_MobSchManEx.FrameMove ( fTime, fElapsedTime )`
- [L2423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2423) **call_expression** `PROFILE_END("<string>")`
- [L2425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2425) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2428) **call_expression** `UpdateSkillAct(fElapsedTime)`
- [L2429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2429) **call_expression** `PROFILE_END("<string>")`
- [L2431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2431) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2432) **init_declarator** `* pCharNode = m_GlobPCList.m_pHead`
- [L2433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2433) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L2433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2433) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L2435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2435) **init_declarator** `pChar = pCharNode->Data`
- [L2436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2436) **continue_statement** `continue;`
- [L2436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2436) **if_statement** `if( !pChar )`
- [L2436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2436) **unary_expression** `!pChar`
- [L2438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2438) **call_expression** `pChar->FrameMove ( fTime, fElapsedTime )`
- [L2440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2440) **call_expression** `PROFILE_END("<string>")`
- [L2443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2443) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2444) **init_declarator** `* pPetNode = m_GlobPETList.m_pHead`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2445) **assignment_expression** `pPetNode = pPetNode->pNext`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2445) **for_statement** `for ( ; pPetNode; pPetNode = pPetNode->pNext )`
- [L2447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2447) **init_declarator** `pPetfield = pPetNode->Data`
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2448) **continue_statement** `continue;`
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2448) **if_statement** `if( !pPetfield )`
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2448) **unary_expression** `!pPetfield`
- [L2450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2450) **call_expression** `pPetfield->IsValid ()`
- [L2450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2450) **if_statement** `if ( pPetfield->IsValid () )`
- [L2452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2452) **call_expression** `pPetfield->FrameMove ( fTime, fElapsedTime )`
- [L2453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2453) **call_expression** `pPetfield->IsNotEnoughFull ()`
- [L2453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2453) **if_statement** `if ( pPetfield->IsNotEnoughFull () )`
- [L2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2455) **call_expression** `SDROPOUTPETINFO(pPetfield->m_dwGUID,false,false)`
- [L2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2455) **call_expression** `glGaeaServer.ReserveDropOutPet ( SDROPOUTPETINFO(pPetfield->m_dwGUID,false,false) )`
- [L2459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2459) **call_expression** `PROFILE_END("<string>")`
- [L2462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2462) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2463) **init_declarator** `* pSummonNode = m_GlobSummonList.m_pHead`
- [L2464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2464) **assignment_expression** `pSummonNode = pSummonNode->pNext`
- [L2464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2464) **for_statement** `for ( ; pSummonNode; pSummonNode = pSummonNode->pNext )`
- [L2466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2466) **init_declarator** `pSummonfield = pSummonNode->Data`
- [L2467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2467) **continue_statement** `continue;`
- [L2467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2467) **if_statement** `if( !pSummonfield )`
- [L2467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2467) **unary_expression** `!pSummonfield`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2469) **call_expression** `pSummonfield->IsValid ()`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2469) **if_statement** `if ( pSummonfield->IsValid () )`
- [L2471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2471) **call_expression** `pSummonfield->FrameMove ( fTime, fElapsedTime )`
- [L2474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2474) **call_expression** `pSummonfield->IsDie()`
- [L2474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2474) **if_statement** `if( pSummonfield->IsDie() )`
- [L2477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2477) **call_expression** `glGaeaServer.ReserveDropOutSummon ( pSummonfield->m_dwGUID )`
- [L2480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2480) **call_expression** `glGaeaServer.ReserveDropOutSummon ( pSummonfield->m_dwGUID )`
- [L2483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2483) **call_expression** `PROFILE_END("<string>")`
- [L2485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2485) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2488) **assignment_expression** `pCharNode = m_GlobPCList.m_pHead`
- [L2489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2489) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L2489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2489) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L2491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2491) **init_declarator** `pPC = pCharNode->Data`
- [L2492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2492) **continue_statement** `continue;`
- [L2492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2492) **if_statement** `if( !pPC )`
- [L2492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2492) **unary_expression** `!pPC`
- [L2494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2494) **call_expression** `MoveChar ( pPC->m_dwGaeaID, pPC->GetPosition() )`
- [L2494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2494) **call_expression** `pPC->GetPosition()`
- [L2496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2496) **call_expression** `PROFILE_END("<string>")`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2499) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2500) **assignment_expression** `pPetNode = m_GlobPETList.m_pHead`
- [L2501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2501) **assignment_expression** `pPetNode = pPetNode->pNext`
- [L2501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2501) **for_statement** `for ( ; pPetNode; pPetNode = pPetNode->pNext )`
- [L2503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2503) **init_declarator** `pPet = pPetNode->Data`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2504) **continue_statement** `continue;`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2504) **if_statement** `if( !pPet )`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2504) **unary_expression** `!pPet`
- [L2506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2506) **call_expression** `MovePet ( pPet->m_dwGUID, pPet->m_vPos )`
- [L2508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2508) **call_expression** `PROFILE_END("<string>")`
- [L2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2511) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2512) **assignment_expression** `pSummonNode = m_GlobSummonList.m_pHead`
- [L2513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2513) **assignment_expression** `pSummonNode = pSummonNode->pNext`
- [L2513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2513) **for_statement** `for ( ; pSummonNode; pSummonNode = pSummonNode->pNext )`
- [L2515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2515) **init_declarator** `pSummon = pSummonNode->Data`
- [L2516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2516) **continue_statement** `continue;`
- [L2516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2516) **if_statement** `if( !pSummon )`
- [L2516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2516) **unary_expression** `!pSummon`
- [L2518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2518) **call_expression** `MoveSummon ( pSummon->m_dwGUID, pSummon->m_vPos )`
- [L2520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2520) **call_expression** `PROFILE_END("<string>")`
- [L2522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2522) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2527) **assignment_expression** `pCharNode = m_GlobPCList.m_pHead`
- [L2528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2528) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L2528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2528) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L2530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2530) **init_declarator** `pChar = pCharNode->Data`
- [L2531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2531) **continue_statement** `continue;`
- [L2531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2531) **if_statement** `if( !pChar )`
- [L2531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2531) **unary_expression** `!pChar`
- [L2533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2533) **call_expression** `pChar->UpdateViewAround ()`
- [L2536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2536) **call_expression** `PROFILE_END("<string>")`
- [L2538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2538) **call_expression** `PROFILE_BEGIN("<string>")`
- [L2541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2541) **call_expression** `UpdateWeather()`
- [L2542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2542) **call_expression** `PROFILE_END("<string>")`
- [L2544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2544) **return_statement** `return S_OK;`


### GLLandMan::UpdateWeather — [L2547–2675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2547-L2675)

`void GLLandMan::UpdateWeather()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2549) **init_declarator** `dwNowWeather(0)`
- [L2550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2550) **init_declarator** `i(0)`
- [L2553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2553) **call_expression** `vecMapNowWeather.clear()`
- [L2555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2555) **call_expression** `GLGaeaServer::GetInstance()`
- [L2555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2555) **init_declarator** `& glGaeaServer = GLGaeaServer::GetInstance()`
- [L2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2556) **call_expression** `GLPeriod::GetInstance()`
- [L2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2556) **init_declarator** `& glPeriod = GLPeriod::GetInstance()`
- [L2558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2558) **call_expression** `IsWeatherActive()`
- [L2558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2558) **if_statement** `if ( IsWeatherActive() )`
- [L2564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2564) **assignment_expression** `dwNowWeather = glPeriod.GetWeather ()`
- [L2564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2564) **call_expression** `glPeriod.GetWeather ()`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2566) **binary_expression** `m_dwOldWeather != dwNowWeather`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2566) **if_statement** `if ( m_dwOldWeather != dwNowWeather )`
- [L2569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2569) **assignment_expression** `NetMsg.dwWeather = dwNowWeather`
- [L2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2571) **init_declarator** `* pCharNode = m_GlobPCList.m_pHead`
- [L2572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2572) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L2572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2572) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2574) **init_declarator** `pChar = pCharNode->Data`
- [L2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2575) **continue_statement** `continue;`
- [L2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2575) **if_statement** `if( !pChar )`
- [L2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2575) **unary_expression** `!pChar`
- [L2577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2577) **call_expression** `glGaeaServer.SENDTOCLIENT ( pChar->m_dwClientID, &NetMsg )`
- [L2580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2580) **assignment_expression** `m_dwOldWeather = dwNowWeather`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2585) **call_expression** `glPeriod.GetWhimsicalWeather()`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2585) **init_declarator** `dwWhimsical = glPeriod.GetWhimsicalWeather()`
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2586) **if_statement** `if ( dwWhimsical )`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2589) **assignment_expression** `NetMsg.dwWhimsical = dwWhimsical`
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2591) **init_declarator** `* pCharNode = m_GlobPCList.m_pHead`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2592) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2592) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L2594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2594) **init_declarator** `pChar = pCharNode->Data`
- [L2595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2595) **continue_statement** `continue;`
- [L2595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2595) **if_statement** `if( !pChar )`
- [L2595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2595) **unary_expression** `!pChar`
- [L2597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2597) **call_expression** `glGaeaServer.SENDTOCLIENT ( pChar->m_dwClientID, &NetMsg )`
- [L2604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2604) **assignment_expression** `vecMapNowWeather = glPeriod.GetOneMapWeather()`
- [L2604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2604) **call_expression** `glPeriod.GetOneMapWeather()`
- [L2605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2605) **init_declarator** `bNewWeather = FALSE`
- [L2606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2606) **binary_expression** `vecMapNowWeather.size() != m_vecMapOldWeather.size()`
- [L2606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2606) **call_expression** `m_vecMapOldWeather.size()`
- [L2606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2606) **call_expression** `vecMapNowWeather.size()`
- [L2606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2606) **if_statement** `if( vecMapNowWeather.size() != m_vecMapOldWeather.size() )`
- [L2608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2608) **assignment_expression** `bNewWeather = TRUE`
- [L2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2610) **assignment_expression** `i = 0`
- [L2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2610) **binary_expression** `i < m_vecMapOldWeather.size()`
- [L2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2610) **call_expression** `m_vecMapOldWeather.size()`
- [L2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2610) **for_statement** `for( i = 0; i < m_vecMapOldWeather.size(); i++ )`
- [L2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2610) **update_expression** `i++`
- [L2612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2612) **init_declarator** `mapNowWeather = vecMapNowWeather[i]`
- [L2613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2613) **init_declarator** `mapOldWeather = m_vecMapOldWeather[i]`
- [L2614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2614) **binary_expression** `mapNowWeather != mapOldWeather`
- [L2614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2614) **if_statement** `if( mapNowWeather != mapOldWeather )`
- [L2616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2616) **assignment_expression** `bNewWeather = TRUE`
- [L2617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2617) **break_statement** `break;`
- [L2622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2622) **if_statement** `if( bNewWeather )`
- [L2625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2625) **binary_expression** `vecMapNowWeather.size() >= 32`
- [L2625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2625) **call_expression** `vecMapNowWeather.size()`
- [L2625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2625) **if_statement** `if( vecMapNowWeather.size() >= 32 )`
- [L2627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2627) **assignment_expression** `NetMsg.dwMapWeatherSize = 31`
- [L2629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2629) **assignment_expression** `NetMsg.dwMapWeatherSize = vecMapNowWeather.size()`
- [L2629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2629) **call_expression** `vecMapNowWeather.size()`
- [L2634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2634) **assignment_expression** `i = 0`
- [L2634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2634) **binary_expression** `i < vecMapNowWeather.size()`
- [L2634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2634) **call_expression** `vecMapNowWeather.size()`
- [L2634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2634) **for_statement** `for( i = 0; i < vecMapNowWeather.size(); i++ )`
- [L2634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2634) **update_expression** `i++`
- [L2636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2636) **binary_expression** `i >= 32`
- [L2636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2636) **break_statement** `break;`
- [L2636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2636) **if_statement** `if( i >= 32 )`
- [L2637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2637) **assignment_expression** `NetMsg.MapWeather[i] = vecMapNowWeather[i]`
- [L2641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2641) **init_declarator** `* pCharNode = m_GlobPCList.m_pHead`
- [L2642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2642) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L2642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2642) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L2644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2644) **init_declarator** `pChar = pCharNode->Data`
- [L2645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2645) **continue_statement** `continue;`
- [L2645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2645) **if_statement** `if( !pChar )`
- [L2645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2645) **unary_expression** `!pChar`
- [L2647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2647) **call_expression** `glGaeaServer.SENDTOCLIENT ( pChar->m_dwClientID, &NetMsg )`
- [L2649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2649) **assignment_expression** `m_vecMapOldWeather = vecMapNowWeather`
- [L2655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2655) **assignment_expression** `i = 0`
- [L2655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2655) **binary_expression** `i < m_vecMapOldWeather.size()`
- [L2655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2655) **call_expression** `m_vecMapOldWeather.size()`
- [L2655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2655) **for_statement** `for( i = 0; i < m_vecMapOldWeather.size(); i++ )`
- [L2655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2655) **update_expression** `i++`
- [L2657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2657) **init_declarator** `dwWhimsical = m_vecMapOldWeather[i].dwWhimsicalWeather`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2658) **if_statement** `if ( dwWhimsical )`
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2661) **assignment_expression** `NetMsg.MapWeather = m_vecMapOldWeather[i]`
- [L2663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2663) **init_declarator** `* pCharNode = m_GlobPCList.m_pHead`
- [L2664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2664) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L2664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2664) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L2666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2666) **init_declarator** `pChar = pCharNode->Data`
- [L2667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2667) **continue_statement** `continue;`
- [L2667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2667) **if_statement** `if( !pChar )`
- [L2667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2667) **unary_expression** `!pChar`
- [L2669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2669) **call_expression** `glGaeaServer.SENDTOCLIENT ( pChar->m_dwClientID, &NetMsg )`


### GLLandMan::RendQuad — [L2677–2702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2677-L2702)

`HRESULT GLLandMan::RendQuad ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2681) **if_statement** `if ( m_pNaviMesh )`
- [L2684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2684) **call_expression** `m_pNaviMesh->GetAABB ( vMax, vMin )`
- [L2685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2685) **call_expression** `EDITMESHS::RENDERAABB ( pd3dDevice, vMax, vMin )`
- [L2688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2688) **call_expression** `m_LandTree.GetRootNode()`
- [L2688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2688) **if_statement** `if ( m_LandTree.GetRootNode() )`
- [L2690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2690) **call_expression** `m_LandTree.GetAxisX()`
- [L2690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2690) **call_expression** `m_LandTree.GetAxisZ()`
- [L2690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2690) **cast_expression** `(float)m_LandTree.GetAxisX()`
- [L2690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2690) **cast_expression** `(float)m_LandTree.GetAxisZ()`
- [L2690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2690) **init_declarator** `vCenter ( (float)m_LandTree.GetAxisX(), 0.f, (float)m_LandTree.GetAxisZ() )`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2691) **binary_expression** `(float)m_LandTree.GetSizeX()/2`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2691) **binary_expression** `(float)m_LandTree.GetSizeZ()/2`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2691) **call_expression** `m_LandTree.GetSizeX()`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2691) **call_expression** `m_LandTree.GetSizeZ()`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2691) **cast_expression** `(float)m_LandTree.GetSizeX()`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2691) **cast_expression** `(float)m_LandTree.GetSizeZ()`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2691) **init_declarator** `vSize ( (float)m_LandTree.GetSizeX()/2, 0.f, (float)m_LandTree.GetSizeZ()/2 )`
- [L2692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2692) **call_expression** `m_LandTree.GetDivSizeX()`
- [L2692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2692) **call_expression** `m_LandTree.GetDivSizeZ()`
- [L2692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2692) **cast_expression** `(float)m_LandTree.GetDivSizeX()`
- [L2692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2692) **cast_expression** `(float)m_LandTree.GetDivSizeZ()`
- [L2692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2692) **init_declarator** `vSnap ( (float)m_LandTree.GetDivSizeX(), 0, (float)m_LandTree.GetDivSizeZ() )`
- [L2695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2695) **call_expression** `pd3dDevice->GetRenderState ( D3DRS_ZFUNC, &dwZFunc )`
- [L2696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2696) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ZFUNC, D3DCMP_ALWAYS )`
- [L2697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2697) **call_expression** `EDITMESHS::RENDERPLANE ( pd3dDevice, vCenter, vSize, vSnap )`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2698) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ZFUNC, dwZFunc )`
- [L2701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2701) **return_statement** `return S_OK;`


### GLLandMan::Render — [L2704–2752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2704-L2752)

`HRESULT GLLandMan::Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2706) **init_declarator** `*pCurCrow = m_GlobCROWList.m_pHead`
- [L2707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2707) **assignment_expression** `pCurCrow = pCurCrow->pNext`
- [L2707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2707) **for_statement** `for ( ; pCurCrow; pCurCrow = pCurCrow->pNext )`
- [L2709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2709) **init_declarator** `pCrow = pCurCrow->Data`
- [L2710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2710) **continue_statement** `continue;`
- [L2710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2710) **if_statement** `if( !pCrow )`
- [L2710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2710) **unary_expression** `!pCrow`
- [L2715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2715) **call_expression** `pCrow->Render ( pd3dDevice, cv, TRUE )`
- [L2718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2718) **call_expression** `m_pNaviMesh->Render ( pd3dDevice )`
- [L2718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2718) **if_statement** `if ( m_pNaviMesh )`
- [L2749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2749) **call_expression** `GLLevelFile::Render ( pd3dDevice, cv )`
- [L2751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2751) **return_statement** `return S_OK;`


### GLLandMan::InitDeviceObjects — [L2755–2759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2755-L2759)

`HRESULT GLLandMan::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2757) **call_expression** `GLLevelFile::InitDeviceObjects ( m_pd3dDevice )`
- [L2758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2758) **return_statement** `return S_OK;`


### GLLandMan::RestoreDeviceObjects — [L2761–2764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2761-L2764)

`HRESULT GLLandMan::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2763) **return_statement** `return S_OK;`


### GLLandMan::InvalidateDeviceObjects — [L2766–2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2766-L2769)

`HRESULT GLLandMan::InvalidateDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2768) **return_statement** `return S_OK;`


### GLLandMan::DeleteDeviceObjects — [L2771–2775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2771-L2775)

`HRESULT GLLandMan::DeleteDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2773) **call_expression** `GLLevelFile::DeleteDeviceObjects ()`
- [L2774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2774) **return_statement** `return S_OK;`


### GLLandMan::IsCollisionNavi — [L2777–2784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2777-L2784)

`BOOL GLLandMan::IsCollisionNavi ( D3DXVECTOR3 &vPoint1, D3DXVECTOR3 &vPoint2, D3DXVECTOR3 &vCollision )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2781) **call_expression** `m_pNaviMesh->IsCollision ( vPoint1, vPoint2, vCollision, dwCollisionID, bCollision )`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2783) **return_statement** `return bCollision;`


### GLLandMan::DoSkillAct — [L2786–2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2786-L2959)

`void GLLandMan::DoSkillAct ( const SSKILLACT &sACT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2788) **call_expression** `GLGaeaServer::GetInstance()`
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2788) **call_expression** `GLGaeaServer::GetInstance().GetTarget ( this, sACT.sID_TAR )`
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2788) **init_declarator** `* pREACTOR = GLGaeaServer::GetInstance().GetTarget ( this, sACT.sID_TAR )`
- [L2789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2789) **if_statement** `if ( !pREACTOR )`
- [L2789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2789) **return_statement** `return;`
- [L2789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2789) **unary_expression** `!pREACTOR`
- [L2790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2790) **call_expression** `pREACTOR->IsValidBody()`
- [L2790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2790) **if_statement** `if ( !pREACTOR->IsValidBody() )`
- [L2790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2790) **return_statement** `return;`
- [L2790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2790) **unary_expression** `!pREACTOR->IsValidBody()`
- [L2794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2794) **init_declarator** `bREACT(true)`
- [L2795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2795) **init_declarator** `nVAR_HP = sACT.nVAR_HP`
- [L2796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2796) **call_expression** `sACT.IsATTACK()`
- [L2796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2796) **if_statement** `if( sACT.IsATTACK() )`
- [L2798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2798) **binary_expression** `pREACTOR->GetCrow()==CROW_PC`
- [L2798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2798) **binary_expression** `sACT.sID.emCrow==CROW_PC`
- [L2798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2798) **binary_expression** `sACT.sID.emCrow==CROW_PC && pREACTOR->GetCrow()==CROW_PC`
- [L2798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2798) **call_expression** `pREACTOR->GetCrow()`
- [L2798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2798) **if_statement** `if ( sACT.sID.emCrow==CROW_PC && pREACTOR->GetCrow()==CROW_PC )`
- [L2800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2800) **assignment_expression** `bREACT = false`
- [L2801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2801) **call_expression** `GLGaeaServer::GetInstance()`
- [L2801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2801) **call_expression** `GLGaeaServer::GetInstance().GetChar ( sACT.sID.dwID )`
- [L2801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2801) **init_declarator** `pCHAR = GLGaeaServer::GetInstance().GetChar ( sACT.sID.dwID )`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2802) **if_statement** `if ( pCHAR )`
- [L2804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2804) **assignment_expression** `bREACT = pCHAR->IsReActionable ( pREACTOR )`
- [L2804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2804) **call_expression** `pCHAR->IsReActionable ( pREACTOR )`
- [L2806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2806) **binary_expression** `sACT.nVAR_HP<0`
- [L2806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2806) **if_statement** `if ( sACT.nVAR_HP<0 )`
- [L2808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2808) **switch_statement** `switch ( sACT.emAPPLY )`
- [L2810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2810) **case_statement** `case SKILL::EMAPPLY_PHY_SHORT`
- [L2811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2811) **case_statement** `case SKILL::EMAPPLY_PHY_LONG`
- [L2812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2812) **assignment_expression** `nVAR_HP = int(sACT.nVAR_HP*GLCONST_CHAR::fPK_POINT_DEC_PHY)`
- [L2812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2812) **binary_expression** `sACT.nVAR_HP*GLCONST_CHAR::fPK_POINT_DEC_PHY`
- [L2812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2812) **call_expression** `int(sACT.nVAR_HP*GLCONST_CHAR::fPK_POINT_DEC_PHY)`
- [L2813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2813) **break_statement** `break;`
- [L2814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2814) **case_statement** `case SKILL::EMAPPLY_MAGIC`
- [L2815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2815) **assignment_expression** `nVAR_HP = int(sACT.nVAR_HP*GLCONST_CHAR::fPK_POINT_DEC_MAGIC)`
- [L2815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2815) **binary_expression** `sACT.nVAR_HP*GLCONST_CHAR::fPK_POINT_DEC_MAGIC`
- [L2815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2815) **call_expression** `int(sACT.nVAR_HP*GLCONST_CHAR::fPK_POINT_DEC_MAGIC)`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2816) **break_statement** `break;`
- [L2821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2821) **binary_expression** `pREACTOR->GetCrow()==CROW_PC`
- [L2821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2821) **binary_expression** `sACT.sID.emCrow==CROW_SUMMON`
- [L2821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2821) **binary_expression** `sACT.sID.emCrow==CROW_SUMMON && pREACTOR->GetCrow()==CROW_PC`
- [L2821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2821) **call_expression** `pREACTOR->GetCrow()`
- [L2821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2821) **if_statement** `if ( sACT.sID.emCrow==CROW_SUMMON && pREACTOR->GetCrow()==CROW_PC )`
- [L2823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2823) **assignment_expression** `bREACT = false`
- [L2824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2824) **call_expression** `GLGaeaServer::GetInstance()`
- [L2824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2824) **call_expression** `GLGaeaServer::GetInstance().GetSummon ( sACT.sID.dwID )`
- [L2824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2824) **init_declarator** `pSummon = GLGaeaServer::GetInstance().GetSummon ( sACT.sID.dwID )`
- [L2825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2825) **if_statement** `if ( pSummon )`
- [L2827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2827) **assignment_expression** `bREACT = pSummon->m_pOwner->IsReActionable ( pREACTOR )`
- [L2827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2827) **call_expression** `pSummon->m_pOwner->IsReActionable ( pREACTOR )`
- [L2829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2829) **binary_expression** `sACT.nVAR_HP<0`
- [L2829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2829) **if_statement** `if ( sACT.nVAR_HP<0 )`
- [L2831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2831) **switch_statement** `switch ( sACT.emAPPLY )`
- [L2833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2833) **case_statement** `case SKILL::EMAPPLY_PHY_SHORT`
- [L2834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2834) **case_statement** `case SKILL::EMAPPLY_PHY_LONG`
- [L2835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2835) **assignment_expression** `nVAR_HP = int(sACT.nVAR_HP*GLCONST_CHAR::fPK_POINT_DEC_PHY)`
- [L2835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2835) **binary_expression** `sACT.nVAR_HP*GLCONST_CHAR::fPK_POINT_DEC_PHY`
- [L2835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2835) **call_expression** `int(sACT.nVAR_HP*GLCONST_CHAR::fPK_POINT_DEC_PHY)`
- [L2836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2836) **break_statement** `break;`
- [L2837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2837) **case_statement** `case SKILL::EMAPPLY_MAGIC`
- [L2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2838) **assignment_expression** `nVAR_HP = int(sACT.nVAR_HP*GLCONST_CHAR::fPK_POINT_DEC_MAGIC)`
- [L2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2838) **binary_expression** `sACT.nVAR_HP*GLCONST_CHAR::fPK_POINT_DEC_MAGIC`
- [L2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2838) **call_expression** `int(sACT.nVAR_HP*GLCONST_CHAR::fPK_POINT_DEC_MAGIC)`
- [L2839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2839) **break_statement** `break;`
- [L2847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2847) **if_statement** `if ( !bREACT )`
- [L2847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2847) **return_statement** `return;`
- [L2847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2847) **unary_expression** `!bREACT`
- [L2849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2849) **call_expression** `sACT.VALID_VAR()`
- [L2849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2849) **if_statement** `if ( sACT.VALID_VAR() )`
- [L2853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2853) **call_expression** `pREACTOR->VAR_BODY_POINT ( sACT.sID.emCrow, sACT.sID.dwID, FALSE, nVAR_HP, sACT.nVAR_MP, sACT.nVAR_SP )`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2859) **assignment_expression** `NetMsgBRD.emCrow = sACT.sID_TAR.emCrow`
- [L2860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2860) **assignment_expression** `NetMsgBRD.dwID = sACT.sID_TAR.dwID`
- [L2863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2863) **assignment_expression** `NetMsgBRD.sACTOR.wCrow = (WORD) sACT.sID.emCrow`
- [L2863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2863) **cast_expression** `(WORD) sACT.sID.emCrow`
- [L2864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2864) **assignment_expression** `NetMsgBRD.sACTOR.wID = (WORD) sACT.sID.dwID`
- [L2864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2864) **cast_expression** `(WORD) sACT.sID.dwID`
- [L2866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2866) **assignment_expression** `NetMsgBRD.dwDamageFlag = sACT.dwDamageFlag`
- [L2867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2867) **assignment_expression** `NetMsgBRD.nVAR_HP = nVAR_HP`
- [L2868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2868) **assignment_expression** `NetMsgBRD.nVAR_MP = sACT.nVAR_MP`
- [L2869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2869) **assignment_expression** `NetMsgBRD.nVAR_SP = sACT.nVAR_SP`
- [L2873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2873) **call_expression** `pREACTOR->SNDMSGAROUND ( (NET_MSG_GENERIC*) &NetMsgBRD )`
- [L2873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2873) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBRD`
- [L2876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2876) **binary_expression** `sACT.sID_TAR.emCrow==CROW_PC`
- [L2876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2876) **binary_expression** `sACT.sID_TAR.emCrow==CROW_PC \|\| sACT.sID_TAR.emCrow==CROW_SUMMON`
- [L2876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2876) **binary_expression** `sACT.sID_TAR.emCrow==CROW_SUMMON`
- [L2876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2876) **if_statement** `if ( sACT.sID_TAR.emCrow==CROW_PC \|\| sACT.sID_TAR.emCrow==CROW_SUMMON )`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2877) **call_expression** `GLGaeaServer::GetInstance()`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2877) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( pREACTOR->GETCLIENTID (), &NetMsgBRD )`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2877) **call_expression** `pREACTOR->GETCLIENTID ()`
- [L2880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2880) **call_expression** `GLGaeaServer::GetInstance()`
- [L2880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2880) **call_expression** `GLGaeaServer::GetInstance().GetTarget ( this, sACT.sID )`
- [L2880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2880) **init_declarator** `* pACTOR = GLGaeaServer::GetInstance().GetTarget ( this, sACT.sID )`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2881) **if_statement** `if ( !pACTOR )`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2881) **return_statement** `return;`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2881) **unary_expression** `!pACTOR`
- [L2883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2883) **call_expression** `sACT.VALID_GATHER()`
- [L2883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2883) **if_statement** `if ( sACT.VALID_GATHER() )`
- [L2887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2887) **call_expression** `pACTOR->VAR_BODY_POINT ( sACT.sID.emCrow, sACT.sID.dwID, FALSE, sACT.nGATHER_HP, sACT.nGATHER_MP, sACT.nGATHER_SP )`
- [L2892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2892) **assignment_expression** `NetMsgBRD.emCrow = sACT.sID.emCrow`
- [L2893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2893) **assignment_expression** `NetMsgBRD.dwID = sACT.sID.dwID`
- [L2894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2894) **assignment_expression** `NetMsgBRD.sACTOR.wCrow = (WORD) sACT.sID.emCrow`
- [L2894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2894) **cast_expression** `(WORD) sACT.sID.emCrow`
- [L2895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2895) **assignment_expression** `NetMsgBRD.sACTOR.wID = (WORD) sACT.sID.dwID`
- [L2895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2895) **cast_expression** `(WORD) sACT.sID.dwID`
- [L2897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2897) **assignment_expression** `NetMsgBRD.dwDamageFlag = sACT.dwDamageFlag`
- [L2898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2898) **assignment_expression** `NetMsgBRD.nVAR_HP = sACT.nGATHER_HP`
- [L2899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2899) **assignment_expression** `NetMsgBRD.nVAR_MP = sACT.nGATHER_MP`
- [L2900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2900) **assignment_expression** `NetMsgBRD.nVAR_SP = sACT.nGATHER_SP`
- [L2904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2904) **call_expression** `pACTOR->SNDMSGAROUND ( (NET_MSG_GENERIC*) &NetMsgBRD )`
- [L2904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2904) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBRD`
- [L2907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2907) **call_expression** `GLGaeaServer::GetInstance()`
- [L2907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2907) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( pACTOR->GETCLIENTID(), &NetMsgBRD )`
- [L2907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2907) **call_expression** `pACTOR->GETCLIENTID()`
- [L2912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2912) **init_declarator** `_nDamage = 0`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2914) **binary_expression** `pACTOR->GetCrow() == CROW_PC`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2914) **call_expression** `pACTOR->GetCrow()`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2914) **if_statement** `if ( pACTOR->GetCrow() == CROW_PC )`
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2916) **call_expression** `GLGaeaServer::GetInstance()`
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2916) **call_expression** `GLGaeaServer::GetInstance().GetChar( sACT.sID.dwID )`
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2916) **init_declarator** `_pCHAR = GLGaeaServer::GetInstance().GetChar( sACT.sID.dwID )`
- [L2917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2917) **if_statement** `if ( _pCHAR )`
- [L2919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2919) **binary_expression** `_pCHAR->m_bCurse && _pCHAR->m_fCurseDamage != 0.0f`
- [L2919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2919) **binary_expression** `_pCHAR->m_fCurseDamage != 0.0f`
- [L2919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2919) **if_statement** `if ( _pCHAR->m_bCurse && _pCHAR->m_fCurseDamage != 0.0f )`
- [L2920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2920) **assignment_expression** `_nDamage = int(nVAR_HP*_pCHAR->m_fCurseDamage)`
- [L2920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2920) **binary_expression** `nVAR_HP*_pCHAR->m_fCurseDamage`
- [L2920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2920) **call_expression** `int(nVAR_HP*_pCHAR->m_fCurseDamage)`
- [L2923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2923) **binary_expression** `pACTOR->GetCrow() == CROW_MOB`
- [L2923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2923) **call_expression** `pACTOR->GetCrow()`
- [L2923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2923) **if_statement** `if ( pACTOR->GetCrow() == CROW_MOB )`
- [L2925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2925) **call_expression** `GetCrow( sACT.sID.dwID )`
- [L2925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2925) **init_declarator** `_pCROW = GetCrow( sACT.sID.dwID )`
- [L2926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2926) **if_statement** `if ( _pCROW )`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2928) **binary_expression** `_pCROW->m_bCurse && _pCROW->m_fCurseDamage != 0.0f`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2928) **binary_expression** `_pCROW->m_fCurseDamage != 0.0f`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2928) **if_statement** `if ( _pCROW->m_bCurse && _pCROW->m_fCurseDamage != 0.0f )`
- [L2929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2929) **assignment_expression** `_nDamage = int(nVAR_HP*_pCROW->m_fCurseDamage)`
- [L2929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2929) **binary_expression** `nVAR_HP*_pCROW->m_fCurseDamage`
- [L2929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2929) **call_expression** `int(nVAR_HP*_pCROW->m_fCurseDamage)`
- [L2932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2932) **binary_expression** `pACTOR->GetCrow() == CROW_SUMMON`
- [L2932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2932) **call_expression** `pACTOR->GetCrow()`
- [L2932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2932) **if_statement** `if ( pACTOR->GetCrow() == CROW_SUMMON )`
- [L2934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2934) **call_expression** `GLGaeaServer::GetInstance()`
- [L2934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2934) **call_expression** `GLGaeaServer::GetInstance().GetSummon( sACT.sID.dwID )`
- [L2934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2934) **init_declarator** `_pSUMMON = GLGaeaServer::GetInstance().GetSummon( sACT.sID.dwID )`
- [L2935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2935) **if_statement** `if ( _pSUMMON )`
- [L2937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2937) **binary_expression** `_pSUMMON->m_bCurse && _pSUMMON->m_fCurseDamage != 0.0f`
- [L2937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2937) **binary_expression** `_pSUMMON->m_fCurseDamage != 0.0f`
- [L2937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2937) **if_statement** `if ( _pSUMMON->m_bCurse && _pSUMMON->m_fCurseDamage != 0.0f )`
- [L2938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2938) **assignment_expression** `_nDamage = int(nVAR_HP*_pSUMMON->m_fCurseDamage)`
- [L2938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2938) **binary_expression** `nVAR_HP*_pSUMMON->m_fCurseDamage`
- [L2938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2938) **call_expression** `int(nVAR_HP*_pSUMMON->m_fCurseDamage)`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2942) **binary_expression** `_nDamage != 0`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2942) **binary_expression** `_nDamage != 0 && sACT.sID_TAR != sACT.sID`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2942) **binary_expression** `sACT.sID_TAR != sACT.sID`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2942) **if_statement** `if ( _nDamage != 0 && sACT.sID_TAR != sACT.sID )`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2945) **assignment_expression** `sSKILLACTCURSE.sID = sACT.sID_TAR`
- [L2946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2946) **assignment_expression** `sSKILLACTCURSE.sID_TAR = sACT.sID`
- [L2947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2947) **assignment_expression** `sSKILLACTCURSE.fDELAY = 0.4f`
- [L2948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2948) **assignment_expression** `sSKILLACTCURSE.emAPPLY = SKILL::EMAPPLY_PHY_LONG`
- [L2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2949) **assignment_expression** `sSKILLACTCURSE.nVAR_HP = _nDamage`
- [L2950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2950) **assignment_expression** `sSKILLACTCURSE.dwDamageFlag = DAMAGE_TYPE_NONE`
- [L2952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2952) **call_expression** `sSKILLACTCURSE.VALID()`
- [L2952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2952) **if_statement** `if ( sSKILLACTCURSE.VALID() )`
- [L2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2954) **call_expression** `RegSkillAct ( sSKILLACTCURSE )`


### GLLandMan::DoSkillActEx — [L2961–3073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2961-L3073)

`void GLLandMan::DoSkillActEx ( const SSKILLACTEX &sACTEX )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2963) **call_expression** `GLGaeaServer::GetInstance()`
- [L2963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2963) **call_expression** `GLGaeaServer::GetInstance().GetTarget ( this, sACTEX.sID_TAR )`
- [L2963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2963) **init_declarator** `* pREACTOR = GLGaeaServer::GetInstance().GetTarget ( this, sACTEX.sID_TAR )`
- [L2964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2964) **if_statement** `if ( !pREACTOR )`
- [L2964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2964) **return_statement** `return;`
- [L2964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2964) **unary_expression** `!pREACTOR`
- [L2965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2965) **call_expression** `pREACTOR->IsValidBody()`
- [L2965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2965) **if_statement** `if ( !pREACTOR->IsValidBody() )`
- [L2965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2965) **return_statement** `return;`
- [L2965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2965) **unary_expression** `!pREACTOR->IsValidBody()`
- [L2966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2966) **binary_expression** `pREACTOR->GetNowHP()==0`
- [L2966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2966) **call_expression** `pREACTOR->GetNowHP()`
- [L2966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2966) **if_statement** `if ( pREACTOR->GetNowHP()==0 )`
