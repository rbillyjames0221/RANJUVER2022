# RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp — part 3

[Back to file index](GLAgentServerMsg.cpp.md)

- [L1851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1851) **if_statement** `if ( dwPartyID==PARTY_NULL )`
- [L1853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1853) **assignment_expression** `pCharMaster->m_sReqPartyOpt = pNetMsg->sOption`
- [L1856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1856) **assignment_expression** `NetMsgLureTar.dwMasterID = dwGaeaID`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1857) **assignment_expression** `NetMsgLureTar.dwPartyID = PARTY_NULL`
- [L1858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1858) **assignment_expression** `NetMsgLureTar.sOption = pCharMaster->m_sReqPartyOpt`
- [L1860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1860) **call_expression** `SENDTOCLIENT ( pCharTar->m_dwClientID, &NetMsgLureTar )`
- [L1863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1863) **assignment_expression** `pCharMaster->m_mapPartyReq[pCharTar->m_dwCharID] = pCharTar->m_dwCharID`
- [L1865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1865) **return_statement** `return TRUE;`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1868) **call_expression** `m_cPartyMan.GetParty ( dwPartyID )`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1868) **init_declarator** `* pParty = m_cPartyMan.GetParty ( dwPartyID )`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1869) **if_statement** `if ( !pParty )`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1869) **return_statement** `return FALSE;`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1869) **unary_expression** `!pParty`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1870) **call_expression** `pParty->ISMASTER(dwGaeaID)`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1870) **if_statement** `if ( !pParty->ISMASTER(dwGaeaID) )`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1870) **return_statement** `return FALSE;`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1870) **unary_expression** `!pParty->ISMASTER(dwGaeaID)`
- [L1872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1872) **call_expression** `pParty->ISFULL()`
- [L1872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1872) **if_statement** `if ( pParty->ISFULL() )`
- [L1875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1875) **assignment_expression** `NetMsgFB.dwGaeaID = dwGaeaID`
- [L1876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1876) **assignment_expression** `NetMsgFB.emAnswer = EMPARTY_LURE_FULL`
- [L1878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1878) **call_expression** `SENDTOCLIENT ( pCharMaster->m_dwClientID, &NetMsgFB )`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1880) **return_statement** `return FALSE;`
- [L1884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1884) **assignment_expression** `pCharMaster->m_mapPartyReq[pCharTar->m_dwCharID] = pCharTar->m_dwCharID`
- [L1888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1888) **call_expression** `pParty->PREADDMEMBER ( pCharTar->m_dwGaeaID )`
- [L1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1893) **assignment_expression** `NetMsgLureTar.dwMasterID = dwGaeaID`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1894) **assignment_expression** `NetMsgLureTar.dwPartyID = dwPartyID`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1895) **assignment_expression** `NetMsgLureTar.sOption = pCharMaster->m_sReqPartyOpt`
- [L1897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1897) **call_expression** `SENDTOCLIENT ( pCharTar->m_dwClientID, &NetMsgLureTar )`
- [L1899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1899) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L1899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1899) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L1899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1899) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1900) **if_statement** `if( pCharMaster->m_bTracingUser )`
- [L1902–1903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1902-L1903) **call_expression** `CDebugSet::ToTracingFile( pCharMaster->m_szUserName, "<string>", pCharMaster->m_szUserName, pCharMaster->m_szName, pCharTar->m_szUserName, pCharTar->m_szName )`
- [L1907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1907) **return_statement** `return TRUE;`


### GLAgentServer::MsgPartyLureTarAns — [L1910–2073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1910-L2073)

`BOOL GLAgentServer::MsgPartyLureTarAns ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1912) **cast_expression** `(GLMSG::SNET_PARTY_LURE_TAR_ANS*) nmg`
- [L1912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1912) **init_declarator** `* pNetMsg = (GLMSG::SNET_PARTY_LURE_TAR_ANS*) nmg`
- [L1914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1914) **call_expression** `GetChar ( pNetMsg->dwMasterID )`
- [L1914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1914) **init_declarator** `pCharMaster = GetChar ( pNetMsg->dwMasterID )`
- [L1915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1915) **if_statement** `if ( !pCharMaster )`
- [L1915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1915) **return_statement** `return FALSE;`
- [L1915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1915) **unary_expression** `!pCharMaster`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1918) **binary_expression** `pCharMaster->GetPartyID() == PARTY_NULL`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1918) **binary_expression** `pNetMsg->dwPartyID == PARTY_NULL`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1918) **binary_expression** `pNetMsg->dwPartyID == PARTY_NULL && pCharMaster->GetPartyID() == PARTY_NULL`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1918) **call_expression** `pCharMaster->GetPartyID()`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1918) **if_statement** `if ( pNetMsg->dwPartyID == PARTY_NULL && pCharMaster->GetPartyID() == PARTY_NULL )`
- [L1920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1920) **call_expression** `GetChar ( dwGaeaID )`
- [L1920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1920) **init_declarator** `pCharTar = GetChar ( dwGaeaID )`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1921) **if_statement** `if ( !pCharTar )`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1921) **return_statement** `return FALSE;`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1921) **unary_expression** `!pCharTar`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1922) **binary_expression** `pCharTar->GetPartyID()!=PARTY_NULL`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1922) **call_expression** `pCharTar->GetPartyID()`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1922) **if_statement** `if ( pCharTar->GetPartyID()!=PARTY_NULL )`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1922) **return_statement** `return FALSE;`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1924) **binary_expression** `pNetMsg->emAnswer != EMPARTY_LURE_OK`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1924) **if_statement** `if ( pNetMsg->emAnswer != EMPARTY_LURE_OK )`
- [L1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1926) **binary_expression** `pCharMaster->m_sReqPartyOpt!=pNetMsg->sOption`
- [L1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1926) **if_statement** `if ( pCharMaster->m_sReqPartyOpt!=pNetMsg->sOption )`
- [L1929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1929) **assignment_expression** `NetMsgFB.dwGaeaID = dwGaeaID`
- [L1930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1930) **assignment_expression** `NetMsgFB.emAnswer = EMPARTY_LURE_OPT`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1932) **call_expression** `SENDTOCLIENT ( pCharMaster->GetPartyID(), &NetMsgFB )`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1932) **call_expression** `pCharMaster->GetPartyID()`
- [L1933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1933) **return_statement** `return FALSE;`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1937) **assignment_expression** `NetMsgFB.dwGaeaID = dwGaeaID`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1938) **assignment_expression** `NetMsgFB.emAnswer = pNetMsg->emAnswer`
- [L1940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1940) **call_expression** `SENDTOCLIENT ( pCharMaster->m_dwClientID, &NetMsgFB )`
- [L1943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1943) **call_expression** `pCharMaster->m_mapPartyReq.find( pCharTar->m_dwCharID )`
- [L1943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1943) **init_declarator** `iterParty = pCharMaster->m_mapPartyReq.find( pCharTar->m_dwCharID )`
- [L1944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1944) **binary_expression** `iterParty != pCharMaster->m_mapPartyReq.end()`
- [L1944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1944) **call_expression** `pCharMaster->m_mapPartyReq.end()`
- [L1944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1944) **if_statement** `if ( iterParty != pCharMaster->m_mapPartyReq.end() )`
- [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1945) **call_expression** `pCharMaster->m_mapPartyReq.erase( iterParty )`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1947) **return_statement** `return FALSE;`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1951) **call_expression** `pCharMaster->m_mapPartyReq.find( pCharTar->m_dwCharID )`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1951) **init_declarator** `iterParty = pCharMaster->m_mapPartyReq.find( pCharTar->m_dwCharID )`
- [L1952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1952) **binary_expression** `iterParty == pCharMaster->m_mapPartyReq.end()`
- [L1952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1952) **call_expression** `pCharMaster->m_mapPartyReq.end()`
- [L1952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1952) **if_statement** `if ( iterParty == pCharMaster->m_mapPartyReq.end() )`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1954) **if_statement** `if ( m_pConsoleMsg )`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1955) **call_expression** `m_pConsoleMsg->Write( LOG_TEXT_CONSOLE, "<string>", pCharTar->m_dwCharID, pCharTar->m_szName )`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1956) **return_statement** `return FALSE;`
- [L1957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1957) **call_expression** `pCharMaster->m_mapPartyReq.erase( iterParty )`
- [L1961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1961) **call_expression** `m_cPartyMan.NewParty ( pNetMsg->dwMasterID )`
- [L1961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1961) **init_declarator** `* pParty = m_cPartyMan.NewParty ( pNetMsg->dwMasterID )`
- [L1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1962) **if_statement** `if ( !pParty )`
- [L1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1962) **return_statement** `return FALSE;`
- [L1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1962) **unary_expression** `!pParty`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1966) **assignment_expression** `pParty->m_sOPTION = pNetMsg->sOption`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1970) **call_expression** `pCharTar->SetPartyID ( pParty->m_dwPARTYID )`
- [L1971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1971) **call_expression** `pParty->ADDMEMBER ( dwGaeaID )`
- [L1976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1976) **call_expression** `NetPartyInfo.SETINFO ( pParty->m_dwPARTYID, pParty->m_dwMASTER )`
- [L1977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1977) **assignment_expression** `NetPartyInfo.sOption = pParty->m_sOPTION`
- [L1979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1979) **call_expression** `pParty->m_cMEMBER.begin()`
- [L1979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1979) **init_declarator** `iter = pParty->m_cMEMBER.begin()`
- [L1980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1980) **call_expression** `pParty->m_cMEMBER.end()`
- [L1980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1980) **init_declarator** `iter_end = pParty->m_cMEMBER.end()`
- [L1982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1982) **binary_expression** `iter!=iter_end`
- [L1982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1982) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L1982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1982) **update_expression** `++iter`
- [L1984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1984) **call_expression** `GetChar ( (*iter) )`
- [L1984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1984) **init_declarator** `pCharMem = GetChar ( (*iter) )`
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1985) **call_expression** `GLPARTY_FNET(pCharMem->m_dwGaeaID,pCharMem->m_szName,pCharMem->m_emClass,pCharMem->m_sCurMapID)`
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1985) **call_expression** `NetPartyInfo.ADDMEMBER ( GLPARTY_FNET(pCharMem->m_dwGaeaID,pCharMem->m_szName,pCharMem->m_emClass,pCharMem->m_sCurMapID) )`
- [L1988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1988) **call_expression** `SENDTOALLCHANNEL ( &NetPartyInfo )`
- [L1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1990) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1990) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1990) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L1991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1991) **if_statement** `if( pCharTar->m_bTracingUser )`
- [L1993–1994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1993-L1994) **call_expression** `CDebugSet::ToTracingFile( pCharTar->m_szUserName, "<string>", pCharTar->m_szUserName, pCharTar->m_szName, pCharMaster->m_szUserName, pCharMaster->m_szName )`
- [L1998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L1998) **return_statement** `return TRUE;`
- [L2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2001) **binary_expression** `pNetMsg->dwMasterID == pCharMaster->m_dwGaeaID`
- [L2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2001) **if_statement** `if ( pNetMsg->dwMasterID == pCharMaster->m_dwGaeaID )`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2003) **call_expression** `m_cPartyMan.GetParty ( pCharMaster->GetPartyID() )`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2003) **call_expression** `pCharMaster->GetPartyID()`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2003) **init_declarator** `* pParty = m_cPartyMan.GetParty ( pCharMaster->GetPartyID() )`
- [L2004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2004) **if_statement** `if ( !pParty )`
- [L2004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2004) **return_statement** `return FALSE;`
- [L2004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2004) **unary_expression** `!pParty`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2005) **call_expression** `pParty->ISFULL()`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2005) **if_statement** `if ( pParty->ISFULL() )`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2005) **return_statement** `return FALSE;`
- [L2013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2013) **call_expression** `pParty->PREDELMEMBER ( dwGaeaID )`
- [L2015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2015) **call_expression** `GetChar ( dwGaeaID )`
- [L2015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2015) **init_declarator** `pCharTar = GetChar ( dwGaeaID )`
- [L2016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2016) **if_statement** `if ( !pCharTar )`
- [L2016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2016) **return_statement** `return FALSE;`
- [L2016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2016) **unary_expression** `!pCharTar`
- [L2018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2018) **binary_expression** `pNetMsg->emAnswer == EMPARTY_LURE_OK`
- [L2018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2018) **if_statement** `if ( pNetMsg->emAnswer == EMPARTY_LURE_OK )`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2020) **binary_expression** `pCharTar->GetPartyID()!=PARTY_NULL`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2020) **call_expression** `pCharTar->GetPartyID()`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2020) **if_statement** `if ( pCharTar->GetPartyID()!=PARTY_NULL )`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2020) **return_statement** `return FALSE;`
- [L2023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2023) **call_expression** `pCharMaster->m_mapPartyReq.find( pCharTar->m_dwCharID )`
- [L2023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2023) **init_declarator** `iterParty = pCharMaster->m_mapPartyReq.find( pCharTar->m_dwCharID )`
- [L2024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2024) **binary_expression** `iterParty == pCharMaster->m_mapPartyReq.end()`
- [L2024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2024) **call_expression** `pCharMaster->m_mapPartyReq.end()`
- [L2024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2024) **if_statement** `if ( iterParty == pCharMaster->m_mapPartyReq.end() )`
- [L2026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2026) **if_statement** `if ( m_pConsoleMsg )`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2027) **call_expression** `m_pConsoleMsg->Write( LOG_TEXT_CONSOLE, "<string>", pCharTar->m_dwCharID, pCharTar->m_szName )`
- [L2029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2029) **return_statement** `return FALSE;`
- [L2034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2034) **call_expression** `pCharMaster->GetPartyID()`
- [L2034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2034) **call_expression** `pCharTar->SetPartyID ( pCharMaster->GetPartyID() )`
- [L2035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2035) **call_expression** `pParty->ADDMEMBER ( dwGaeaID )`
- [L2040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2040) **assignment_expression** `NetPartyAdd.dwPartyID = pCharMaster->GetPartyID()`
- [L2040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2040) **call_expression** `pCharMaster->GetPartyID()`
- [L2041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2041) **assignment_expression** `NetPartyAdd.sPartyInfo = GLPARTY_FNET(pCharTar->m_dwGaeaID,pCharTar->m_szName,pCharTar->m_emClass,pCharTar->m_sCurMapID)`
- [L2041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2041) **call_expression** `GLPARTY_FNET(pCharTar->m_dwGaeaID,pCharTar->m_szName,pCharTar->m_emClass,pCharTar->m_sCurMapID)`
- [L2043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2043) **call_expression** `SENDTOALLCHANNEL ( &NetPartyAdd )`
- [L2045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2045) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L2045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2045) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L2045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2045) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2046) **if_statement** `if( pCharTar->m_bTracingUser )`
- [L2048–2049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2048-L2049) **call_expression** `CDebugSet::ToTracingFile( pCharTar->m_szUserName, "<string>", pCharTar->m_szUserName, pCharTar->m_szName, pCharMaster->m_szUserName, pCharMaster->m_szName )`
- [L2055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2055) **call_expression** `pCharMaster->m_mapPartyReq.find( pCharTar->m_dwCharID )`
- [L2055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2055) **init_declarator** `iterParty = pCharMaster->m_mapPartyReq.find( pCharTar->m_dwCharID )`
- [L2056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2056) **binary_expression** `iterParty != pCharMaster->m_mapPartyReq.end()`
- [L2056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2056) **call_expression** `pCharMaster->m_mapPartyReq.end()`
- [L2056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2056) **if_statement** `if ( iterParty != pCharMaster->m_mapPartyReq.end() )`
- [L2057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2057) **call_expression** `pCharMaster->m_mapPartyReq.erase( iterParty )`
- [L2062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2062) **assignment_expression** `NetMsgFB.dwGaeaID = dwGaeaID`
- [L2063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2063) **assignment_expression** `NetMsgFB.emAnswer = pNetMsg->emAnswer`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2065) **call_expression** `SENDTOCLIENT ( pCharMaster->m_dwClientID, &NetMsgFB )`
- [L2072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2072) **return_statement** `return TRUE;`


### GLAgentServer::MsgPartySecede — [L2075–2108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2075-L2108)

`BOOL GLAgentServer::MsgPartySecede ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2077) **cast_expression** `(GLMSG::SNET_PARTY_SECEDE*) nmg`
- [L2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2077) **init_declarator** `* pNetMsg = (GLMSG::SNET_PARTY_SECEDE*) nmg`
- [L2079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2079) **call_expression** `m_cPartyMan.GetParty ( pNetMsg->dwPartyID )`
- [L2079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2079) **init_declarator** `* pParty = m_cPartyMan.GetParty ( pNetMsg->dwPartyID )`
- [L2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2080) **if_statement** `if ( !pParty )`
- [L2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2080) **return_statement** `return FALSE;`
- [L2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2080) **unary_expression** `!pParty`
- [L2081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2081) **call_expression** `pParty->ISMEMBER(pNetMsg->dwGaeaID)`
- [L2081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2081) **if_statement** `if ( !pParty->ISMEMBER(pNetMsg->dwGaeaID) )`
- [L2081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2081) **return_statement** `return FALSE;`
- [L2081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2081) **unary_expression** `!pParty->ISMEMBER(pNetMsg->dwGaeaID)`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2085) **binary_expression** `( pNetMsg->dwGaeaID != dwGaeaID ) && !pParty->ISMASTER(dwGaeaID)`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2085) **binary_expression** `pNetMsg->dwGaeaID != dwGaeaID`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2085) **call_expression** `pParty->ISMASTER(dwGaeaID)`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2085) **if_statement** `if ( ( pNetMsg->dwGaeaID != dwGaeaID ) && !pParty->ISMASTER(dwGaeaID) )`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2085) **return_statement** `return FALSE;`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2085) **unary_expression** `!pParty->ISMASTER(dwGaeaID)`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2087) **call_expression** `GetChar ( pNetMsg->dwGaeaID )`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2087) **init_declarator** `pCharTar = GetChar ( pNetMsg->dwGaeaID )`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2088) **if_statement** `if ( !pCharTar )`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2088) **return_statement** `return FALSE;`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2088) **unary_expression** `!pCharTar`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2093) **assignment_expression** `NetMsgDel.dwPartyID = pNetMsg->dwPartyID`
- [L2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2094) **assignment_expression** `NetMsgDel.dwDelMember = pNetMsg->dwGaeaID`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2096) **call_expression** `SENDTOPARTY ( pNetMsg->dwPartyID, (NET_MSG_GENERIC*) &NetMsgDel )`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2096) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgDel`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2100) **call_expression** `SENDTOALLCHANNEL ( &NetMsgDel )`
- [L2104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2104) **call_expression** `pCharTar->ReSetPartyID ()`
- [L2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2105) **call_expression** `pParty->DELMEMBER ( pNetMsg->dwGaeaID )`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2107) **return_statement** `return TRUE;`


### GLAgentServer::MsgPartyAuthority — [L2110–2138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2110-L2138)

`BOOL GLAgentServer::MsgPartyAuthority( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2112) **cast_expression** `( GLMSG::SNET_PARTY_AUTHORITY* ) nmg`
- [L2112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2112) **init_declarator** `* pNetMsg = ( GLMSG::SNET_PARTY_AUTHORITY* ) nmg`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2114) **call_expression** `m_cPartyMan.GetParty ( pNetMsg->dwPartyID )`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2114) **init_declarator** `* pParty = m_cPartyMan.GetParty ( pNetMsg->dwPartyID )`
- [L2115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2115) **if_statement** `if ( !pParty )`
- [L2115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2115) **return_statement** `return FALSE;`
- [L2115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2115) **unary_expression** `!pParty`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2116) **call_expression** `pParty->ISMEMBER( pNetMsg->dwGaeaID )`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2116) **if_statement** `if ( !pParty->ISMEMBER( pNetMsg->dwGaeaID ) )`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2116) **return_statement** `return FALSE;`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2116) **unary_expression** `!pParty->ISMEMBER( pNetMsg->dwGaeaID )`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2118) **binary_expression** `( pNetMsg->dwGaeaID != dwGaeaID ) && !pParty->ISMASTER( dwGaeaID )`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2118) **binary_expression** `pNetMsg->dwGaeaID != dwGaeaID`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2118) **call_expression** `pParty->ISMASTER( dwGaeaID )`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2118) **if_statement** `if ( ( pNetMsg->dwGaeaID != dwGaeaID ) && !pParty->ISMASTER( dwGaeaID ) )`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2118) **return_statement** `return FALSE;`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2118) **unary_expression** `!pParty->ISMASTER( dwGaeaID )`
- [L2120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2120) **call_expression** `GetChar ( pNetMsg->dwGaeaID )`
- [L2120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2120) **init_declarator** `pCharTar = GetChar ( pNetMsg->dwGaeaID )`
- [L2121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2121) **if_statement** `if ( !pCharTar )`
- [L2121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2121) **return_statement** `return FALSE;`
- [L2121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2121) **unary_expression** `!pCharTar`
- [L2126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2126) **assignment_expression** `NetMsgAuth.dwPartyID = pNetMsg->dwPartyID`
- [L2127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2127) **assignment_expression** `NetMsgAuth.dwGaeaID = pNetMsg->dwGaeaID`
- [L2129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2129) **call_expression** `SENDTOPARTY ( pNetMsg->dwPartyID, ( NET_MSG_GENERIC* ) &NetMsgAuth )`
- [L2129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2129) **cast_expression** `( NET_MSG_GENERIC* ) &NetMsgAuth`
- [L2133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2133) **call_expression** `SENDTOALLCHANNEL ( &NetMsgAuth )`
- [L2135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2135) **call_expression** `pParty->CHANGEMASTER( pNetMsg->dwGaeaID )`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2137) **return_statement** `return TRUE;`


### GLAgentServer::MsgPartyDissolve — [L2140–2153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2140-L2153)

`BOOL GLAgentServer::MsgPartyDissolve ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2142) **cast_expression** `(GLMSG::SNET_PARTY_DISSOLVE*) nmg`
- [L2142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2142) **init_declarator** `* pNetMsg = (GLMSG::SNET_PARTY_DISSOLVE*) nmg`
- [L2144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2144) **call_expression** `m_cPartyMan.GetParty ( pNetMsg->dwPartyID )`
- [L2144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2144) **init_declarator** `* pParty = m_cPartyMan.GetParty ( pNetMsg->dwPartyID )`
- [L2145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2145) **if_statement** `if ( !pParty )`
- [L2145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2145) **return_statement** `return FALSE;`
- [L2145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2145) **unary_expression** `!pParty`
- [L2146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2146) **call_expression** `pParty->ISMASTER(dwGaeaID)`
- [L2146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2146) **if_statement** `if ( !pParty->ISMASTER(dwGaeaID) )`
- [L2146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2146) **return_statement** `return FALSE;`
- [L2146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2146) **unary_expression** `!pParty->ISMASTER(dwGaeaID)`
- [L2150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2150) **call_expression** `m_cPartyMan.DelParty ( pNetMsg->dwPartyID )`
- [L2152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2152) **return_statement** `return TRUE;`


### GLAgentServer::MsgReqGateOutFB — [L2155–2163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2155-L2163)

`BOOL GLAgentServer::MsgReqGateOutFB ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2157) **cast_expression** `(GLMSG::SNETREQ_GATEOUT_FB *) nmg`
- [L2157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2157) **init_declarator** `*pNetMsg = (GLMSG::SNETREQ_GATEOUT_FB *) nmg`
- [L2160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2160) **call_expression** `SENDTOCLIENT ( dwClientID, nmg )`
- [L2162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2162) **return_statement** `return TRUE;`


### GLAgentServer::MsgReqReBirthFB — [L2165–2173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2165-L2173)

`BOOL GLAgentServer::MsgReqReBirthFB ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2167) **cast_expression** `(GLMSG::SNETPC_REQ_REBIRTH_FB *) nmg`
- [L2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2167) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_REBIRTH_FB *) nmg`
- [L2170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2170) **call_expression** `SENDTOCLIENT ( dwClientID, nmg )`
- [L2172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2172) **return_statement** `return TRUE;`


### GLAgentServer::MsgReqCreateInstantMapFB — [L2175–2183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2175-L2183)

`BOOL GLAgentServer::MsgReqCreateInstantMapFB ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2177) **cast_expression** `(GLMSG::SNETREQ_CREATE_INSTANT_MAP_FB *) nmg`
- [L2177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2177) **init_declarator** `*pNetMsg = (GLMSG::SNETREQ_CREATE_INSTANT_MAP_FB *) nmg`
- [L2180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2180) **call_expression** `SENDTOCLIENT ( dwClientID, nmg )`
- [L2182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2182) **return_statement** `return TRUE;`


### GLAgentServer::MsgReqConfront — [L2187–2525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2187-L2525)

`BOOL GLAgentServer::MsgReqConfront ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2189) **cast_expression** `(GLMSG::SNETPC_REQ_CONFRONT *) nmg`
- [L2189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2189) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_CONFRONT *) nmg`
- [L2191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2191) **call_expression** `GetChar ( dwGaeaID )`
- [L2191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2191) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L2192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2192) **if_statement** `if ( !pMyChar )`
- [L2192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2192) **return_statement** `return FALSE;`
- [L2192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2192) **unary_expression** `!pMyChar`
- [L2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2194) **call_expression** `GetByMapID ( pMyChar->m_sCurMapID )`
- [L2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2194) **init_declarator** `* pLandMan = GetByMapID ( pMyChar->m_sCurMapID )`
- [L2195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2195) **if_statement** `if ( !pLandMan )`
- [L2195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2195) **unary_expression** `!pLandMan`
- [L2199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2199) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2200) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2201) **return_statement** `return FALSE;`
- [L2204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2204) **if_statement** `if ( pLandMan->m_bGuidBattleMap )`
- [L2208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2208) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2209) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2210) **return_statement** `return FALSE;`
- [L2213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2213) **if_statement** `if ( pLandMan->m_bClubDeathMatchMap )`
- [L2217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2217) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2218) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2219) **return_statement** `return FALSE;`
- [L2223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2223) **if_statement** `if ( pLandMan->m_bPVPTyrannyMap )`
- [L2227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2227) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2228) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2229) **return_statement** `return FALSE;`
- [L2233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2233) **if_statement** `if ( pLandMan->m_bPVPSchoolWarsMap )`
- [L2237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2237) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2238) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2239) **return_statement** `return FALSE;`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2243) **if_statement** `if ( pLandMan->m_bPVPCaptureTheFlagMap )`
- [L2247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2247) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2248) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2249) **return_statement** `return FALSE;`
- [L2252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2252) **call_expression** `GetChar ( pNetMsg->dwID )`
- [L2252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2252) **init_declarator** `pTarChar = GetChar ( pNetMsg->dwID )`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2253) **if_statement** `if ( !pTarChar )`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2253) **unary_expression** `!pTarChar`
- [L2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2257) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2258) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2259) **return_statement** `return FALSE;`
- [L2262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2262) **call_expression** `pNetMsg->sOption.VALID_OPT()`
- [L2262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2262) **if_statement** `if ( !pNetMsg->sOption.VALID_OPT() )`
- [L2262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2262) **unary_expression** `!pNetMsg->sOption.VALID_OPT()`
- [L2266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2266) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_OPTION`
- [L2267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2267) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2268) **return_statement** `return FALSE;`
- [L2271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2271) **call_expression** `pLandMan->IsPeaceZone()`
- [L2271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2271) **if_statement** `if ( pLandMan->IsPeaceZone() )`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2275) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_PEACE`
- [L2276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2276) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2277) **return_statement** `return FALSE;`
- [L2280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2280) **call_expression** `pMyChar->GetPartyID()`
- [L2280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2280) **init_declarator** `dwMY_PARTYID = pMyChar->GetPartyID()`
- [L2281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2281) **binary_expression** `PARTY_NULL!=dwMY_PARTYID`
- [L2281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2281) **if_statement** `if ( PARTY_NULL!=dwMY_PARTYID )`
- [L2283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2283) **call_expression** `m_cPartyMan.GetParty ( dwMY_PARTYID )`
- [L2283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2283) **init_declarator** `* pPARTY = m_cPartyMan.GetParty ( dwMY_PARTYID )`
- [L2284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2284) **binary_expression** `pPARTY && pPARTY->ISMEMBER(pTarChar->m_dwGaeaID)`
- [L2284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2284) **call_expression** `pPARTY->ISMEMBER(pTarChar->m_dwGaeaID)`
- [L2284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2284) **if_statement** `if ( pPARTY && pPARTY->ISMEMBER(pTarChar->m_dwGaeaID) )`
- [L2288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2288) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_PARTY`
- [L2289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2289) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2293) **call_expression** `pMyChar->GETCONFRONTING()`
- [L2293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2293) **init_declarator** `&sMYCONFTING = pMyChar->GETCONFRONTING()`
- [L2294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2294) **call_expression** `sMYCONFTING.IsCONFRONTING()`
- [L2294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2294) **if_statement** `if ( sMYCONFTING.IsCONFRONTING() )`
- [L2298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2298) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_ALREADY_ME`
- [L2299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2299) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2300) **return_statement** `return FALSE;`
- [L2303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2303) **call_expression** `pTarChar->GETCONFRONTING ()`
- [L2303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2303) **init_declarator** `&sTARCONFTING = pTarChar->GETCONFRONTING ()`
- [L2304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2304) **call_expression** `sTARCONFTING.IsCONFRONTING()`
- [L2304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2304) **if_statement** `if ( sTARCONFTING.IsCONFRONTING() )`
- [L2308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2308) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_ALREADY_TAR`
- [L2309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2309) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2310) **return_statement** `return FALSE;`
- [L2313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2313) **switch_statement** `switch ( pNetMsg->emTYPE )`
- [L2315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2315) **case_statement** `case EMCONFT_ONE`
- [L2319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2319) **init_declarator** `dwCHARID = pMyChar->m_dwCharID`
- [L2320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2320) **call_expression** `pTarChar->GETCONFRONT_LOG ( dwCHARID )`
- [L2320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2320) **init_declarator** `* pCONFT = pTarChar->GETCONFRONT_LOG ( dwCHARID )`
- [L2321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2321) **if_statement** `if ( pCONFT )`
- [L2324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2324) **binary_expression** `pCONFT->dwCOUNT >= GLCONST_CHAR::dwCONFRONT_MAX`
- [L2324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2324) **if_statement** `if ( pCONFT->dwCOUNT >= GLCONST_CHAR::dwCONFRONT_MAX )`
- [L2327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2327) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_MAX`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2328) **assignment_expression** `NetMsgFB.fTIME = GLCONST_CHAR::fCONFRONT_RESET - pCONFT->fTIMER`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2328) **binary_expression** `GLCONST_CHAR::fCONFRONT_RESET - pCONFT->fTIMER`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2329) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2330) **return_statement** `return FALSE;`
- [L2334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2334) **binary_expression** `pCONFT->fTIMER < GLCONST_CHAR::fCONFRONT_ELAP`
- [L2334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2334) **if_statement** `if ( pCONFT->fTIMER < GLCONST_CHAR::fCONFRONT_ELAP )`
- [L2337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2337) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_ELAP`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2338) **assignment_expression** `NetMsgFB.fTIME = GLCONST_CHAR::fCONFRONT_ELAP - pCONFT->fTIMER`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2338) **binary_expression** `GLCONST_CHAR::fCONFRONT_ELAP - pCONFT->fTIMER`
- [L2339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2339) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2340) **return_statement** `return FALSE;`
- [L2346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2346) **call_expression** `pMyChar->m_sREQCONFTING.RESET()`
- [L2347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2347) **assignment_expression** `pMyChar->m_sREQCONFTING.emTYPE = EMCONFT_ONE`
- [L2348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2348) **assignment_expression** `pMyChar->m_sREQCONFTING.dwTAR_ID = pTarChar->m_dwGaeaID`
- [L2349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2349) **assignment_expression** `pMyChar->m_sREQCONFTING.sOption = pNetMsg->sOption`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2354) **assignment_expression** `NetMsgTAR.dwID = dwGaeaID`
- [L2355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2355) **assignment_expression** `NetMsgTAR.sOption = pNetMsg->sOption`
- [L2356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2356) **call_expression** `SENDTOCLIENT ( pTarChar->m_dwClientID, &NetMsgTAR )`
- [L2359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2359) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L2359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2359) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L2359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2359) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2360) **if_statement** `if( pMyChar->m_bTracingUser )`
- [L2362–2363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2362-L2363) **call_expression** `CDebugSet::ToTracingFile( pMyChar->m_szUserName, "<string>", pMyChar->m_szUserName, pMyChar->m_szName, pTarChar->m_szUserName, pTarChar->m_szName )`
- [L2367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2367) **break_statement** `break;`
- [L2369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2369) **case_statement** `case EMCONFT_PARTY`
- [L2371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2371) **call_expression** `pMyChar->GetPartyID()`
- [L2371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2371) **init_declarator** `dwMyPartyID = pMyChar->GetPartyID()`
- [L2372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2372) **call_expression** `pTarChar->GetPartyID()`
- [L2372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2372) **init_declarator** `dwTarPartyID = pTarChar->GetPartyID()`
- [L2374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2374) **binary_expression** `dwMyPartyID==GAEAID_NULL`
- [L2374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2374) **if_statement** `if ( dwMyPartyID==GAEAID_NULL )`
- [L2378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2378) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_MENOTPARTY`
- [L2379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2379) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2380) **return_statement** `return FALSE;`
- [L2383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2383) **call_expression** `m_cPartyMan.GetParty(dwMyPartyID)`
- [L2383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2383) **init_declarator** `*pMyParty = m_cPartyMan.GetParty(dwMyPartyID)`
- [L2384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2384) **binary_expression** `NULL==pMyParty`
- [L2384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2384) **if_statement** `if ( NULL==pMyParty )`
- [L2388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2388) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_MENOTPARTY`
- [L2389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2389) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2390) **return_statement** `return FALSE;`
- [L2393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2393) **binary_expression** `FALSE==pMyParty->ISMASTER(pMyChar->m_dwGaeaID)`
- [L2393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2393) **call_expression** `pMyParty->ISMASTER(pMyChar->m_dwGaeaID)`
- [L2393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2393) **if_statement** `if ( FALSE==pMyParty->ISMASTER(pMyChar->m_dwGaeaID) )`
- [L2397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2397) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_MENOTMASTER`
- [L2398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2398) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2399) **return_statement** `return FALSE;`
- [L2402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2402) **binary_expression** `dwTarPartyID==GAEAID_NULL`
- [L2402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2402) **if_statement** `if ( dwTarPartyID==GAEAID_NULL )`
- [L2406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2406) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_TARMASTER`
- [L2407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2407) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2408) **return_statement** `return FALSE;`
- [L2411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2411) **call_expression** `m_cPartyMan.GetParty(dwTarPartyID)`
- [L2411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2411) **init_declarator** `*pTarParty = m_cPartyMan.GetParty(dwTarPartyID)`
- [L2412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2412) **binary_expression** `NULL==pTarParty`
- [L2412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2412) **if_statement** `if ( NULL==pTarParty )`
- [L2416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2416) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_TARMASTER`
- [L2417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2417) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2418) **return_statement** `return FALSE;`
- [L2421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2421) **binary_expression** `FALSE==pTarParty->ISMASTER(pTarChar->m_dwGaeaID)`
- [L2421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2421) **call_expression** `pTarParty->ISMASTER(pTarChar->m_dwGaeaID)`
- [L2421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2421) **if_statement** `if ( FALSE==pTarParty->ISMASTER(pTarChar->m_dwGaeaID) )`
- [L2425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2425) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_TARMASTER`
- [L2426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2426) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2427) **return_statement** `return FALSE;`
- [L2432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2432) **call_expression** `pMyChar->m_sREQCONFTING.RESET()`
- [L2433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2433) **assignment_expression** `pMyChar->m_sREQCONFTING.emTYPE = EMCONFT_PARTY`
- [L2434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2434) **assignment_expression** `pMyChar->m_sREQCONFTING.dwTAR_ID = pTarChar->m_dwGaeaID`
- [L2435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2435) **assignment_expression** `pMyChar->m_sREQCONFTING.sOption = pNetMsg->sOption`
- [L2440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2440) **assignment_expression** `NetMsgTAR.emTYPE = EMCONFT_PARTY`
- [L2441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2441) **assignment_expression** `NetMsgTAR.dwID = dwGaeaID`
- [L2442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2442) **assignment_expression** `NetMsgTAR.sOption = pNetMsg->sOption`
- [L2443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2443) **call_expression** `SENDTOCLIENT ( pTarChar->m_dwClientID, &NetMsgTAR )`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2445) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2445) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2445) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L2446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2446) **if_statement** `if( pMyChar->m_bTracingUser )`
- [L2448–2449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2448-L2449) **call_expression** `CDebugSet::ToTracingFile( pMyChar->m_szUserName, "<string>", pMyChar->m_szUserName, pMyChar->m_szName, pTarChar->m_szUserName, pTarChar->m_szName )`
- [L2453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2453) **break_statement** `break;`
- [L2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2455) **case_statement** `case EMCONFT_GUILD`
- [L2457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2457) **init_declarator** `dwMyClubID = pMyChar->m_dwGuild`
- [L2458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2458) **init_declarator** `dwTarClubID = pTarChar->m_dwGuild`
- [L2460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2460) **binary_expression** `dwTarClubID==CLUB_NULL`
- [L2460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2460) **if_statement** `if ( dwTarClubID==CLUB_NULL )`
- [L2464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2464) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2465) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2466) **return_statement** `return FALSE;`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2469) **call_expression** `m_cClubMan.GetClub ( dwTarClubID )`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2469) **init_declarator** `*pTarClub = m_cClubMan.GetClub ( dwTarClubID )`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2470) **binary_expression** `!pTarClub \|\| pTarClub->m_dwMasterID!=pTarChar->m_dwCharID`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2470) **binary_expression** `pTarClub->m_dwMasterID!=pTarChar->m_dwCharID`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2470) **if_statement** `if ( !pTarClub \|\| pTarClub->m_dwMasterID!=pTarChar->m_dwCharID )`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2470) **unary_expression** `!pTarClub`
- [L2474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2474) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2475) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2476) **return_statement** `return FALSE;`
- [L2479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2479) **binary_expression** `dwMyClubID==CLUB_NULL`
- [L2479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2479) **if_statement** `if ( dwMyClubID==CLUB_NULL )`
- [L2483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2483) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2484) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2485) **return_statement** `return FALSE;`
- [L2488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2488) **call_expression** `m_cClubMan.GetClub ( dwMyClubID )`
- [L2488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2488) **init_declarator** `*pMyClub = m_cClubMan.GetClub ( dwMyClubID )`
- [L2489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2489) **binary_expression** `!pMyClub \|\| pMyClub->m_dwMasterID!=pMyChar->m_dwCharID`
- [L2489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2489) **binary_expression** `pMyClub->m_dwMasterID!=pMyChar->m_dwCharID`
- [L2489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2489) **if_statement** `if ( !pMyClub \|\| pMyClub->m_dwMasterID!=pMyChar->m_dwCharID )`
- [L2489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2489) **unary_expression** `!pMyClub`
- [L2493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2493) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2494) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2495) **return_statement** `return FALSE;`
- [L2500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2500) **call_expression** `pMyChar->m_sREQCONFTING.RESET()`
- [L2501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2501) **assignment_expression** `pMyChar->m_sREQCONFTING.emTYPE = EMCONFT_GUILD`
- [L2502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2502) **assignment_expression** `pMyChar->m_sREQCONFTING.dwTAR_ID = pTarChar->m_dwGaeaID`
- [L2503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2503) **assignment_expression** `pMyChar->m_sREQCONFTING.sOption = pNetMsg->sOption`
- [L2508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2508) **assignment_expression** `NetMsgTAR.emTYPE = EMCONFT_GUILD`
- [L2509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2509) **assignment_expression** `NetMsgTAR.dwID = dwGaeaID`
- [L2510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2510) **assignment_expression** `NetMsgTAR.sOption = pNetMsg->sOption`
- [L2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2511) **call_expression** `SENDTOCLIENT ( pTarChar->m_dwClientID, &NetMsgTAR )`
- [L2513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2513) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L2513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2513) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L2513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2513) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L2514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2514) **if_statement** `if( pMyChar->m_bTracingUser )`
- [L2516–2517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2516-L2517) **call_expression** `CDebugSet::ToTracingFile( pMyChar->m_szUserName, "<string>", pMyChar->m_szUserName, pMyChar->m_szName, pTarChar->m_szUserName, pTarChar->m_szName )`
- [L2521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2521) **break_statement** `break;`
- [L2524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2524) **return_statement** `return TRUE;`


### GLAgentServer::MsgAnsConfront — [L2527–2690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2527-L2690)

`BOOL GLAgentServer::MsgAnsConfront ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2529) **cast_expression** `(GLMSG::SNETPC_REQ_CONFRONT_ANS *) nmg`
- [L2529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2529) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_CONFRONT_ANS *) nmg`
- [L2532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2532) **if_statement** `if ( GLCONST_CHAR::bPKLESS )`
- [L2532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2532) **return_statement** `return FALSE;`
- [L2534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2534) **binary_expression** `pNetMsg->emFB == EMCONFRONT_REFUSE`
- [L2534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2534) **if_statement** `if ( pNetMsg->emFB == EMCONFRONT_REFUSE )`
- [L2536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2536) **call_expression** `GetChar ( pNetMsg->dwID )`
- [L2536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2536) **init_declarator** `pReqChar = GetChar ( pNetMsg->dwID )`
- [L2537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2537) **if_statement** `if ( !pReqChar )`
- [L2537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2537) **return_statement** `return FALSE;`
- [L2537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2537) **unary_expression** `!pReqChar`
- [L2540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2540) **assignment_expression** `NetMsgFB.emTYPE = pNetMsg->emTYPE`
- [L2541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2541) **assignment_expression** `NetMsgFB.dwID = dwGaeaID`
- [L2542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2542) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_REFUSE`
- [L2544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2544) **call_expression** `SENDTOCLIENT ( pReqChar->m_dwClientID, &NetMsgFB )`
- [L2546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2546) **binary_expression** `pNetMsg->emFB == EMCONFRONT_AGREE`
- [L2546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2546) **if_statement** `if ( pNetMsg->emFB == EMCONFRONT_AGREE )`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2548) **init_declarator** `emTYPE = pNetMsg->emTYPE`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2549) **init_declarator** `dwMY_ID = dwGaeaID`
- [L2550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2550) **init_declarator** `dwREQ_ID = pNetMsg->dwID`
- [L2551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2551) **init_declarator** `_sOption = pNetMsg->sOption`
- [L2553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2553) **init_declarator** `dwMY_TAR = dwREQ_ID`
- [L2554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2554) **init_declarator** `dwREQ_TAR = dwMY_ID`
- [L2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2556) **call_expression** `GetChar ( dwMY_ID )`
- [L2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2556) **init_declarator** `pMyChar = GetChar ( dwMY_ID )`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2557) **if_statement** `if ( !pMyChar )`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2557) **return_statement** `return FALSE;`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2557) **unary_expression** `!pMyChar`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2559) **call_expression** `GetChar ( dwREQ_ID )`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2559) **init_declarator** `pReqChar = GetChar ( dwREQ_ID )`
- [L2560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2560) **if_statement** `if ( !pReqChar )`
- [L2560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2560) **return_statement** `return FALSE;`
- [L2560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2560) **unary_expression** `!pReqChar`
- [L2562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2562) **call_expression** `pMyChar->GETCONFRONTING()`
- [L2562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2562) **init_declarator** `& sMY_CONFTING = pMyChar->GETCONFRONTING()`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2563) **call_expression** `pReqChar->GETCONFRONTING()`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2563) **init_declarator** `& sREQ_CONFTING = pReqChar->GETCONFRONTING()`
- [L2565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2565) **binary_expression** `sMY_CONFTING.IsCONFRONTING() \|\| sREQ_CONFTING.IsCONFRONTING()`
- [L2565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2565) **call_expression** `sMY_CONFTING.IsCONFRONTING()`
- [L2565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2565) **call_expression** `sREQ_CONFTING.IsCONFRONTING()`
- [L2565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2565) **if_statement** `if ( sMY_CONFTING.IsCONFRONTING() \|\| sREQ_CONFTING.IsCONFRONTING() )`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2566) **return_statement** `return FALSE;`
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2568) **binary_expression** `emTYPE != pReqChar->m_sREQCONFTING.emTYPE`
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2568) **if_statement** `if ( emTYPE != pReqChar->m_sREQCONFTING.emTYPE )`
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2568) **return_statement** `return FALSE;`
- [L2569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2569) **binary_expression** `dwREQ_TAR != pReqChar->m_sREQCONFTING.dwTAR_ID`
- [L2569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2569) **if_statement** `if ( dwREQ_TAR != pReqChar->m_sREQCONFTING.dwTAR_ID )`
- [L2569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2569) **return_statement** `return FALSE;`
- [L2570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2570) **binary_expression** `_sOption != pReqChar->m_sREQCONFTING.sOption`
- [L2570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2570) **if_statement** `if ( _sOption != pReqChar->m_sREQCONFTING.sOption )`
- [L2570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2570) **return_statement** `return FALSE;`
- [L2572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2572) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L2572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2572) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L2572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2572) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L2573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2573) **if_statement** `if( pMyChar->m_bTracingUser )`
- [L2575–2576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2575-L2576) **call_expression** `CDebugSet::ToTracingFile( pMyChar->m_szUserName, "<string>", pMyChar->m_szUserName, pMyChar->m_szName, pReqChar->m_szUserName, pReqChar->m_szName )`
- [L2580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2580) **switch_statement** `switch ( emTYPE )`
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2582) **case_statement** `case EMCONFT_ONE`
- [L2584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2584) **init_declarator** `sREQOption = _sOption`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2585) **init_declarator** `sMYOption = _sOption`
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2586) **assignment_expression** `sMYOption.fHP_RATE = _sOption.fTAR_HP_RATE`
- [L2588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2588) **call_expression** `pMyChar->StartConfront ( emTYPE, dwMY_TAR, sMYOption )`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2589) **call_expression** `pReqChar->StartConfront ( emTYPE, dwREQ_TAR, sREQOption )`
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2591) **break_statement** `break;`
- [L2593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2593) **case_statement** `case EMCONFT_PARTY`
- [L2595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2595) **init_declarator** `bmyparty(false)`
- [L2595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2595) **init_declarator** `breqparty(false)`
- [L2596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2596) **call_expression** `pMyChar->GetPartyID()`
- [L2596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2596) **init_declarator** `dwMyPartyID = pMyChar->GetPartyID()`
- [L2597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2597) **call_expression** `pReqChar->GetPartyID()`
- [L2597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2597) **init_declarator** `dwReqPartyID = pReqChar->GetPartyID()`
- [L2599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2599) **binary_expression** `dwMyPartyID!=GAEAID_NULL`
- [L2599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2599) **if_statement** `if ( dwMyPartyID!=GAEAID_NULL )`
- [L2601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2601) **call_expression** `m_cPartyMan.GetParty(dwMyPartyID)`
- [L2601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2601) **init_declarator** `*pMyParty = m_cPartyMan.GetParty(dwMyPartyID)`
- [L2602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2602) **binary_expression** `pMyParty && pMyParty->ISMASTER(pMyChar->m_dwGaeaID)`
- [L2602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2602) **call_expression** `pMyParty->ISMASTER(pMyChar->m_dwGaeaID)`
- [L2602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2602) **if_statement** `if ( pMyParty && pMyParty->ISMASTER(pMyChar->m_dwGaeaID) )`
- [L2604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2604) **assignment_expression** `bmyparty = true`
- [L2608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2608) **binary_expression** `dwReqPartyID!=GAEAID_NULL`
- [L2608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2608) **if_statement** `if ( dwReqPartyID!=GAEAID_NULL )`
- [L2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2610) **call_expression** `m_cPartyMan.GetParty(dwReqPartyID)`
- [L2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2610) **init_declarator** `*pReqParty = m_cPartyMan.GetParty(dwReqPartyID)`
- [L2611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2611) **binary_expression** `pReqParty && pReqParty->ISMASTER(pReqChar->m_dwGaeaID)`
- [L2611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2611) **call_expression** `pReqParty->ISMASTER(pReqChar->m_dwGaeaID)`
- [L2611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2611) **if_statement** `if ( pReqParty && pReqParty->ISMASTER(pReqChar->m_dwGaeaID) )`
- [L2613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2613) **assignment_expression** `breqparty = true`
- [L2617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2617) **binary_expression** `bmyparty && breqparty`
- [L2617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2617) **if_statement** `if ( bmyparty && breqparty )`
- [L2620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2620) **assignment_expression** `NetMsgCheck.sMapID = pReqChar->m_sCurMapID`
- [L2621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2621) **assignment_expression** `NetMsgCheck.dwPARTY_A = dwReqPartyID`
- [L2622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2622) **assignment_expression** `NetMsgCheck.dwPARTY_B = dwMyPartyID`
- [L2623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2623) **assignment_expression** `NetMsgCheck.sOption = _sOption`
- [L2625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2625) **call_expression** `SENDTOFIELDSVR ( pMyChar->m_nChannel, pMyChar->m_dwCurFieldSvr, &NetMsgCheck )`
- [L2630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2630) **assignment_expression** `NetMsgFB.emTYPE = emTYPE`
- [L2631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2631) **assignment_expression** `NetMsgFB.dwID = dwGaeaID`
- [L2632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2632) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2634) **call_expression** `SENDTOCLIENT ( pMyChar->m_dwClientID, &NetMsgFB )`
- [L2635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2635) **call_expression** `SENDTOCLIENT ( pReqChar->m_dwClientID, &NetMsgFB )`
- [L2638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2638) **break_statement** `break;`
- [L2640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2640) **case_statement** `case EMCONFT_GUILD`
- [L2642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2642) **init_declarator** `bmyclub(false)`
- [L2642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2642) **init_declarator** `breqclub(false)`
- [L2643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2643) **init_declarator** `dwMyClubID = pMyChar->m_dwGuild`
- [L2644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2644) **init_declarator** `dwReqClubID = pReqChar->m_dwGuild`
- [L2646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2646) **binary_expression** `dwMyClubID!=CLUB_NULL`
- [L2646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2646) **if_statement** `if ( dwMyClubID!=CLUB_NULL )`
- [L2648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2648) **call_expression** `m_cClubMan.GetClub ( dwMyClubID )`
- [L2648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2648) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( dwMyClubID )`
- [L2649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2649) **binary_expression** `pCLUB && pCLUB->m_dwMasterID==pMyChar->m_dwCharID`
- [L2649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2649) **binary_expression** `pCLUB->m_dwMasterID==pMyChar->m_dwCharID`
- [L2649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2649) **if_statement** `if ( pCLUB && pCLUB->m_dwMasterID==pMyChar->m_dwCharID )`
- [L2651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2651) **assignment_expression** `bmyclub = true`
- [L2655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2655) **binary_expression** `dwReqClubID!=GAEAID_NULL`
- [L2655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2655) **if_statement** `if ( dwReqClubID!=GAEAID_NULL )`
- [L2657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2657) **call_expression** `m_cClubMan.GetClub ( dwReqClubID )`
- [L2657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2657) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( dwReqClubID )`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2658) **binary_expression** `pCLUB && pCLUB->m_dwMasterID==pReqChar->m_dwCharID`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2658) **binary_expression** `pCLUB->m_dwMasterID==pReqChar->m_dwCharID`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2658) **if_statement** `if ( pCLUB && pCLUB->m_dwMasterID==pReqChar->m_dwCharID )`
- [L2660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2660) **assignment_expression** `breqclub = true`
- [L2664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2664) **binary_expression** `bmyclub && breqclub`
- [L2664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2664) **if_statement** `if ( bmyclub && breqclub )`
- [L2667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2667) **assignment_expression** `NetMsgCheck.sMapID = pReqChar->m_sCurMapID`
- [L2668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2668) **assignment_expression** `NetMsgCheck.dwCLUB_A = dwReqClubID`
- [L2669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2669) **assignment_expression** `NetMsgCheck.dwCLUB_B = dwMyClubID`
- [L2670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2670) **assignment_expression** `NetMsgCheck.sOption = _sOption`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2672) **call_expression** `SENDTOFIELDSVR ( pMyChar->m_nChannel, pMyChar->m_dwCurFieldSvr, &NetMsgCheck )`
- [L2677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2677) **assignment_expression** `NetMsgFB.emTYPE = emTYPE`
- [L2678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2678) **assignment_expression** `NetMsgFB.dwID = dwGaeaID`
- [L2679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2679) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L2681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2681) **call_expression** `SENDTOCLIENT ( pMyChar->m_dwClientID, &NetMsgFB )`
- [L2682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2682) **call_expression** `SENDTOCLIENT ( pReqChar->m_dwClientID, &NetMsgFB )`
- [L2685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2685) **break_statement** `break;`
- [L2689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2689) **return_statement** `return TRUE;`


### GLAgentServer::MsgConfrontPtyCheckMber — [L2692–2700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2692-L2700)

`BOOL GLAgentServer::MsgConfrontPtyCheckMber ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2694) **cast_expression** `(GLMSG::SNETPC_CONFRONTPTY_CHECKMBR2_AGT *) nmg`
- [L2694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2694) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_CONFRONTPTY_CHECKMBR2_AGT *) nmg`
- [L2696–2697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2696-L2697) **call_expression** `StartPartyConfront ( pNetMsg->dwPARTY_A, pNetMsg->dwPARTY_B, pNetMsg->sMapID, pNetMsg->sOption, pNetMsg->dwPARTY_A_MEMBER, pNetMsg->dwPARTY_B_MEMBER, pNetMsg->vPosition )`
- [L2699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2699) **return_statement** `return TRUE;`


### GLAgentServer::MsgConfrontClbCheckMber — [L2702–2791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2702-L2791)

`BOOL GLAgentServer::MsgConfrontClbCheckMber ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2704) **cast_expression** `(GLMSG::SNET_CONFRONTCLB_CHECKMBR_AGT *) nmg`
- [L2704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2704) **init_declarator** `*pNetMsg = (GLMSG::SNET_CONFRONTCLB_CHECKMBR_AGT *) nmg`
- [L2706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2706) **call_expression** `m_cClubMan.GetClub(pNetMsg->dwCLUB_A)`
- [L2706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2706) **init_declarator** `*pClubA = m_cClubMan.GetClub(pNetMsg->dwCLUB_A)`
- [L2707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2707) **call_expression** `m_cClubMan.GetClub(pNetMsg->dwCLUB_B)`
- [L2707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2707) **init_declarator** `*pClubB = m_cClubMan.GetClub(pNetMsg->dwCLUB_B)`
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2708) **binary_expression** `!pClubA \|\| !pClubB`
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2708) **if_statement** `if ( !pClubA \|\| !pClubB )`
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2708) **return_statement** `return FALSE;`
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2708) **unary_expression** `!pClubA`
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2708) **unary_expression** `!pClubB`
- [L2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2712) **init_declarator** `sOPT_A = pNetMsg->sOption`
- [L2713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2713) **init_declarator** `sOPT_B = pNetMsg->sOption`
- [L2715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2715) **init_declarator** `i(0)`
- [L2717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2717) **call_expression** `pClubA->CLEARCONFT()`
- [L2719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2719) **assignment_expression** `i=0`
- [L2719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2719) **binary_expression** `i<pNetMsg->dwCLUB_A_NUM`
- [L2719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2719) **for_statement** `for ( i=0; i<pNetMsg->dwCLUB_A_NUM; ++i )`
- [L2719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2719) **update_expression** `++i`
- [L2721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2721) **init_declarator** `dwMBR = pNetMsg->dwCLUB_A_MEMBER[i]`
- [L2723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2723) **call_expression** `GetCharID ( dwMBR )`
- [L2723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2723) **init_declarator** `pChar = GetCharID ( dwMBR )`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2724) **continue_statement** `continue;`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2724) **if_statement** `if ( !pChar )`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2724) **unary_expression** `!pChar`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2725) **binary_expression** `pChar->m_sCurMapID != pNetMsg->sMapID`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2725) **continue_statement** `continue;`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2725) **if_statement** `if ( pChar->m_sCurMapID != pNetMsg->sMapID )`
- [L2727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2727) **call_expression** `pChar->m_sCONFTING.RESET()`
- [L2728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2728) **assignment_expression** `pChar->m_sCONFTING.emTYPE = EMCONFT_GUILD`
- [L2729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2729) **assignment_expression** `pChar->m_sCONFTING.dwTAR_ID = pNetMsg->dwCLUB_B`
- [L2730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2730) **assignment_expression** `pChar->m_sCONFTING.sOption = sOPT_A`
- [L2732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2732) **call_expression** `pClubA->ADDCONFT_MEMBER ( dwMBR )`
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2735) **binary_expression** `pClubA->GETCONFT_NUM()==0`
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2735) **call_expression** `pClubA->GETCONFT_NUM()`
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2735) **if_statement** `if ( pClubA->GETCONFT_NUM()==0 )`
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2735) **return_statement** `return FALSE;`
- [L2737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2737) **call_expression** `pClubB->CLEARCONFT()`
- [L2739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2739) **assignment_expression** `i=0`
- [L2739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2739) **binary_expression** `i<pNetMsg->dwCLUB_B_NUM`
- [L2739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2739) **for_statement** `for ( i=0; i<pNetMsg->dwCLUB_B_NUM; ++i )`
- [L2739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2739) **update_expression** `++i`
- [L2741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2741) **init_declarator** `dwMBR = pNetMsg->dwCLUB_B_MEMBER[i]`
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2743) **call_expression** `GetCharID ( dwMBR )`
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2743) **init_declarator** `pChar = GetCharID ( dwMBR )`
- [L2744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2744) **continue_statement** `continue;`
- [L2744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2744) **if_statement** `if ( !pChar )`
- [L2744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2744) **unary_expression** `!pChar`
- [L2745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2745) **binary_expression** `pChar->m_sCurMapID != pNetMsg->sMapID`
- [L2745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2745) **continue_statement** `continue;`
- [L2745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2745) **if_statement** `if ( pChar->m_sCurMapID != pNetMsg->sMapID )`
- [L2747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2747) **call_expression** `pChar->m_sCONFTING.RESET()`
- [L2748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2748) **assignment_expression** `pChar->m_sCONFTING.emTYPE = EMCONFT_GUILD`
- [L2749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2749) **assignment_expression** `pChar->m_sCONFTING.dwTAR_ID = pNetMsg->dwCLUB_A`
- [L2750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2750) **assignment_expression** `pChar->m_sCONFTING.sOption = sOPT_B`
- [L2752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2752) **call_expression** `pClubB->ADDCONFT_MEMBER ( dwMBR )`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2755) **binary_expression** `pClubB->GETCONFT_NUM()==0`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2755) **call_expression** `pClubB->GETCONFT_NUM()`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2755) **if_statement** `if ( pClubB->GETCONFT_NUM()==0 )`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2755) **return_statement** `return FALSE;`
- [L2757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2757) **assignment_expression** `pClubA->m_conftOPT = sOPT_A`
- [L2758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2758) **assignment_expression** `pClubA->m_dwconftCLUB = pNetMsg->dwCLUB_B`
- [L2759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2759) **assignment_expression** `pClubA->m_fconftTIMER = 0.0f`
- [L2760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2760) **call_expression** `pClubA->SETCONFT_MEMBER()`
- [L2762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2762) **assignment_expression** `pClubB->m_conftOPT = sOPT_B`
- [L2763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2763) **assignment_expression** `pClubB->m_dwconftCLUB = pNetMsg->dwCLUB_A`
- [L2764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2764) **assignment_expression** `pClubB->m_fconftTIMER = 0.0f`
- [L2765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2765) **call_expression** `pClubB->SETCONFT_MEMBER()`
- [L2768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2768) **assignment_expression** `NetMsgFld.sMapID = pNetMsg->sMapID`
- [L2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2769) **assignment_expression** `NetMsgFld.dwCLUB_A= pNetMsg->dwCLUB_A`
- [L2770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2770) **assignment_expression** `NetMsgFld.dwCLUB_B= pNetMsg->dwCLUB_B`
- [L2771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2771) **assignment_expression** `NetMsgFld.sOption = sOPT_A`
- [L2772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2772) **assignment_expression** `NetMsgFld.vPos = pNetMsg->vPosition`
- [L2774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2774) **assignment_expression** `pos = pClubA->m_setConftCURRENT.begin()`
- [L2774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2774) **call_expression** `pClubA->m_setConftCURRENT.begin()`
- [L2775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2775) **assignment_expression** `end = pClubA->m_setConftCURRENT.end()`
- [L2775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2775) **call_expression** `pClubA->m_setConftCURRENT.end()`
- [L2776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2776) **binary_expression** `pos!=end`
- [L2776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2776) **for_statement** `for ( ; pos!=end; ++pos )`
- [L2776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2776) **update_expression** `++pos`
- [L2778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2778) **assignment_expression** `NetMsgFld.dwCLUB_A_MEMBER[NetMsgFld.dwCLUB_A_NUM++] = (*pos)`
- [L2778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2778) **update_expression** `NetMsgFld.dwCLUB_A_NUM++`
- [L2781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2781) **assignment_expression** `pos = pClubB->m_setConftCURRENT.begin()`
- [L2781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2781) **call_expression** `pClubB->m_setConftCURRENT.begin()`
- [L2782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2782) **assignment_expression** `end = pClubB->m_setConftCURRENT.end()`
- [L2782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2782) **call_expression** `pClubB->m_setConftCURRENT.end()`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2783) **binary_expression** `pos!=end`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2783) **for_statement** `for ( ; pos!=end; ++pos )`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2783) **update_expression** `++pos`
- [L2785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2785) **assignment_expression** `NetMsgFld.dwCLUB_B_MEMBER[NetMsgFld.dwCLUB_B_NUM++] = (*pos)`
- [L2785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2785) **update_expression** `NetMsgFld.dwCLUB_B_NUM++`
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2788) **call_expression** `SENDTOALLCHANNEL ( &NetMsgFld )`
- [L2790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2790) **return_statement** `return TRUE;`


### GLAgentServer::MsgAnsConfrontFB — [L2793–2852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2793-L2852)

`BOOL GLAgentServer::MsgAnsConfrontFB ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2795) **cast_expression** `(GLMSG::SNETPC_REQ_CONFRONT_FB *)nmg`
- [L2795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2795) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_CONFRONT_FB *)nmg`
- [L2797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2797) **switch_statement** `switch ( pNetMsg->emTYPE )`
- [L2799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2799) **case_statement** `case EMCONFT_ONE`
- [L2801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2801) **call_expression** `GetChar(pNetMsg->dwID)`
- [L2801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2801) **init_declarator** `pCHAR = GetChar(pNetMsg->dwID)`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2802) **call_expression** `pCHAR->m_sCONFTING.IsCONFRONTING()`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2802) **if_statement** `if ( pCHAR->m_sCONFTING.IsCONFRONTING() )`
- [L2804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2804) **call_expression** `GetChar(pCHAR->m_sCONFTING.dwTAR_ID)`
- [L2804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2804) **init_declarator** `pTAR = GetChar(pCHAR->m_sCONFTING.dwTAR_ID)`
- [L2805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2805) **if_statement** `if ( pTAR )`
- [L2807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2807) **call_expression** `pTAR->m_sCONFTING.RESET()`
- [L2809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2809) **binary_expression** `pNetMsg->emFB == EMCONFRONT_FAIL`
- [L2809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2809) **if_statement** `if( pNetMsg->emFB == EMCONFRONT_FAIL )`
- [L2810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2810) **call_expression** `SENDTOCLIENT(pTAR->m_dwClientID,pNetMsg)`
- [L2814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2814) **call_expression** `pCHAR->m_sCONFTING.RESET()`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2816) **call_expression** `SENDTOCLIENT(pCHAR->m_dwClientID,pNetMsg)`
- [L2818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2818) **break_statement** `break;`
- [L2820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2820) **case_statement** `case EMCONFT_PARTY`
- [L2822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2822) **call_expression** `m_cPartyMan.ConfrontFB ( (NET_MSG_GENERIC*) pNetMsg )`
- [L2822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2822) **cast_expression** `(NET_MSG_GENERIC*) pNetMsg`
- [L2824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2824) **break_statement** `break;`
- [L2826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2826) **case_statement** `case EMCONFT_GUILD`
- [L2828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2828) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwID )`
- [L2828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2828) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( pNetMsg->dwID )`
- [L2829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2829) **if_statement** `if ( pCLUB )`
- [L2831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2831) **call_expression** `pCLUB->CLEARCONFT()`
- [L2833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2833) **call_expression** `pCLUB->m_mapMembers.begin()`
- [L2833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2833) **init_declarator** `pos = pCLUB->m_mapMembers.begin()`
- [L2834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2834) **call_expression** `pCLUB->m_mapMembers.end()`
- [L2834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2834) **init_declarator** `end = pCLUB->m_mapMembers.end()`
- [L2835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2835) **binary_expression** `pos!=end`
- [L2835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2835) **for_statement** `for ( ; pos!=end; ++pos )`
- [L2835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2835) **update_expression** `++pos`
- [L2837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2837) **call_expression** `GetCharID((*pos).first)`
- [L2837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2837) **init_declarator** `pCHAR = GetCharID((*pos).first)`
- [L2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2838) **continue_statement** `continue;`
- [L2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2838) **if_statement** `if ( !pCHAR )`
- [L2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2838) **unary_expression** `!pCHAR`
- [L2840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2840) **call_expression** `pCHAR->m_sCONFTING.RESET ()`
- [L2843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2843) **assignment_expression** `NetMsgFB.emFB = pNetMsg->emFB`
- [L2844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2844) **call_expression** `SENDTOCLIENT(pCHAR->m_dwClientID,&NetMsgFB)`
- [L2848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2848) **break_statement** `break;`
- [L2851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2851) **return_statement** `return TRUE;`


### GLAgentServer::MsgConfrontEnd2Agt — [L2854–2900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2854-L2900)

`BOOL GLAgentServer::MsgConfrontEnd2Agt ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2856) **cast_expression** `(GLMSG::SNETPC_CONFRONT_END2_AGT *)nmg`
- [L2856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2856) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_CONFRONT_END2_AGT *)nmg`
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2858) **call_expression** `GetChar ( dwGaeaID )`
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2858) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2859) **if_statement** `if ( !pMyChar )`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2859) **return_statement** `return FALSE;`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2859) **unary_expression** `!pMyChar`
- [L2861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2861) **call_expression** `pMyChar->GETCONFRONTING()`
- [L2861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2861) **init_declarator** `&sCONFT = pMyChar->GETCONFRONTING()`
- [L2863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2863) **switch_statement** `switch ( sCONFT.emTYPE )`
- [L2865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2865) **case_statement** `case EMCONFT_ONE`
- [L2867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2867) **init_declarator** `dwTAR_ID = sCONFT.dwTAR_ID`
- [L2868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2868) **call_expression** `pMyChar->ResetConfrontOk ()`
- [L2870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2870) **call_expression** `GetChar ( dwTAR_ID )`
- [L2870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2870) **init_declarator** `pTarChar = GetChar ( dwTAR_ID )`
- [L2871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2871) **if_statement** `if ( !pTarChar )`
- [L2871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2871) **return_statement** `return TRUE;`
- [L2871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2871) **unary_expression** `!pTarChar`
- [L2872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2872) **call_expression** `pTarChar->ResetConfrontOk ()`
- [L2874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2874) **break_statement** `break;`
- [L2876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2876) **case_statement** `case EMCONFT_PARTY`
- [L2878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2878) **call_expression** `pMyChar->ResetConfrontOk()`
- [L2880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2880) **call_expression** `GetParty ( pMyChar->GetPartyID() )`
- [L2880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2880) **call_expression** `pMyChar->GetPartyID()`
- [L2880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2880) **init_declarator** `*pParty = GetParty ( pMyChar->GetPartyID() )`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2881) **if_statement** `if ( !pParty )`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2881) **return_statement** `return FALSE;`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2881) **unary_expression** `!pParty`
- [L2883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2883) **call_expression** `pParty->DELCONFT_MEMBER ( pMyChar->m_dwGaeaID )`
- [L2885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2885) **break_statement** `break;`
- [L2887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2887) **case_statement** `case EMCONFT_GUILD`
- [L2889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2889) **call_expression** `pMyChar->ResetConfrontOk()`
- [L2891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2891) **call_expression** `m_cClubMan.GetClub ( pMyChar->m_dwGuild )`
- [L2891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2891) **init_declarator** `*pCLUB = m_cClubMan.GetClub ( pMyChar->m_dwGuild )`
- [L2892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2892) **if_statement** `if ( !pCLUB )`
- [L2892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2892) **return_statement** `return FALSE;`
- [L2892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2892) **unary_expression** `!pCLUB`
- [L2894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2894) **call_expression** `pCLUB->DELCONFT_MEMBER ( pMyChar->m_dwCharID )`
- [L2896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2896) **break_statement** `break;`
- [L2899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2899) **return_statement** `return TRUE;`


### GLAgentServer::MsgServerCtrlWeather — [L2902–2911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2902-L2911)

`BOOL GLAgentServer::MsgServerCtrlWeather ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2904) **call_expression** `GetChar ( dwGaeaID )`
- [L2904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2904) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2905) **if_statement** `if ( !pMyChar )`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2905) **return_statement** `return FALSE;`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2905) **unary_expression** `!pMyChar`
- [L2906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2906) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM3`
- [L2906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2906) **if_statement** `if ( pMyChar->m_dwUserLvl < USER_GM3 )`
- [L2906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2906) **return_statement** `return FALSE;`
- [L2908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2908) **call_expression** `SENDTOALLCHANNEL ( nmg )`
- [L2910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2910) **return_statement** `return TRUE;`


### GLAgentServer::MsgServerCtrlGenHold — [L2913–2922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2913-L2922)

`BOOL GLAgentServer::MsgServerCtrlGenHold ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2915) **call_expression** `GetChar ( dwGaeaID )`
- [L2915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2915) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2916) **if_statement** `if ( !pMyChar )`
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2916) **return_statement** `return FALSE;`
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2916) **unary_expression** `!pMyChar`
- [L2917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp#L2917) **binary_expression** `pMyChar->m_dwUserLvl < USER_GM1`
