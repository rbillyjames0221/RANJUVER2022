# RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp — part 3

[Back to file index](GLGaeaServerMsg.cpp.md)

- [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1763) **call_expression** `pMyChar->m_sTrade.GetTarget()`
- [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1763) **init_declarator** `dwTargetID = pMyChar->m_sTrade.GetTarget()`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1764) **call_expression** `GetChar ( dwTargetID )`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1764) **init_declarator** `pTarChar = GetChar ( dwTargetID )`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1766) **binary_expression** `!pTarChar \|\| pTarChar->m_sTrade.GetTarget()!=dwGaeaID`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1766) **binary_expression** `pTarChar->m_sTrade.GetTarget()!=dwGaeaID`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1766) **call_expression** `pTarChar->m_sTrade.GetTarget()`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1766) **if_statement** `if ( !pTarChar \|\| pTarChar->m_sTrade.GetTarget()!=dwGaeaID )`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1766) **unary_expression** `!pTarChar`
- [L1769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1769) **call_expression** `pMyChar->m_sTrade.Reset ()`
- [L1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1773) **call_expression** `SENDTOAGENT ( pMyChar->m_dwClientID, &NetMsg )`
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1775) **return_statement** `return FALSE;`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1778) **if_statement** `if( pTarChar->m_bDisTrade )`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1778) **return_statement** `return FALSE;`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1781) **call_expression** `pMyChar->m_sTrade.SetAgree ()`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1781) **init_declarator** `bOk = pMyChar->m_sTrade.SetAgree ()`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1783) **if_statement** `if ( !bOk )`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1783) **unary_expression** `!bOk`
- [L1787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1787) **assignment_expression** `NetMsgAgreeTar.dwGaeaID = dwGaeaID`
- [L1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1788) **assignment_expression** `NetMsgAgreeTar.emFB = EMTRADE_AGREE_TIME`
- [L1790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1790) **call_expression** `SENDTOAGENT ( pMyChar->m_dwClientID, &NetMsgAgreeTar )`
- [L1792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1792) **return_statement** `return FALSE;`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1795) **binary_expression** `pMyChar->m_sTrade.GetAgree() && pTarChar->m_sTrade.GetAgree()`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1795) **call_expression** `pMyChar->m_sTrade.GetAgree()`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1795) **call_expression** `pTarChar->m_sTrade.GetAgree()`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1795) **if_statement** `if ( pMyChar->m_sTrade.GetAgree() && pTarChar->m_sTrade.GetAgree() )`
- [L1798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1798) **init_declarator** `emCancelFB = EMTRADE_CANCEL_NORMAL`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1800) **do_statement** `do`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1804) **binary_expression** `!pMyChar->IsVaildTradeData() \|\| !pTarChar->IsVaildTradeData()`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1804) **call_expression** `pMyChar->IsVaildTradeData()`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1804) **call_expression** `pTarChar->IsVaildTradeData()`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1804) **if_statement** `if ( !pMyChar->IsVaildTradeData() \|\| !pTarChar->IsVaildTradeData() )`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1804) **unary_expression** `!pMyChar->IsVaildTradeData()`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1804) **unary_expression** `!pTarChar->IsVaildTradeData()`
- [L1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1806) **break_statement** `break;`
- [L1812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1812) **assignment_expression** `bOk = pMyChar->IsVaildTradeInvenSpace ( pTarChar->m_sTrade.GetTradeBox() )`
- [L1812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1812) **call_expression** `pMyChar->IsVaildTradeInvenSpace ( pTarChar->m_sTrade.GetTradeBox() )`
- [L1812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1812) **call_expression** `pTarChar->m_sTrade.GetTradeBox()`
- [L1813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1813) **if_statement** `if ( !bOk )`
- [L1813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1813) **unary_expression** `!bOk`
- [L1815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1815) **assignment_expression** `emCancelFB = EMTRADE_CANCEL_MYINVEN`
- [L1816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1816) **break_statement** `break;`
- [L1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1819) **assignment_expression** `bOk = pTarChar->IsVaildTradeInvenSpace ( pMyChar->m_sTrade.GetTradeBox() )`
- [L1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1819) **call_expression** `pMyChar->m_sTrade.GetTradeBox()`
- [L1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1819) **call_expression** `pTarChar->IsVaildTradeInvenSpace ( pMyChar->m_sTrade.GetTradeBox() )`
- [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1820) **if_statement** `if ( !bOk )`
- [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1820) **unary_expression** `!bOk`
- [L1822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1822) **assignment_expression** `emCancelFB = EMTRADE_CANCEL_TARINVEN`
- [L1823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1823) **break_statement** `break;`
- [L1828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1828) **assignment_expression** `bOk = pMyChar->DoTrade ( pTarChar->m_sTrade, pTarChar->m_dwCharID )`
- [L1828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1828) **call_expression** `pMyChar->DoTrade ( pTarChar->m_sTrade, pTarChar->m_dwCharID )`
- [L1829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1829) **break_statement** `break;`
- [L1829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1829) **if_statement** `if ( !bOk )`
- [L1829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1829) **unary_expression** `!bOk`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1832) **assignment_expression** `bOk = pTarChar->DoTrade ( pMyChar->m_sTrade, pMyChar->m_dwCharID )`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1832) **call_expression** `pTarChar->DoTrade ( pMyChar->m_sTrade, pMyChar->m_dwCharID )`
- [L1833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1833) **break_statement** `break;`
- [L1833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1833) **if_statement** `if ( !bOk )`
- [L1833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1833) **unary_expression** `!bOk`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1838) **call_expression** `pMyChar->m_sTrade.Reset()`
- [L1839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1839) **call_expression** `pTarChar->m_sTrade.Reset()`
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1844) **call_expression** `SENDTOAGENT ( pMyChar->m_dwClientID, &NetMsgComplete )`
- [L1845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1845) **call_expression** `SENDTOAGENT ( pTarChar->m_dwClientID, &NetMsgComplete )`
- [L1847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1847) **return_statement** `return TRUE;`
- [L1853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1853) **call_expression** `pMyChar->m_sTrade.Reset()`
- [L1854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1854) **call_expression** `pTarChar->m_sTrade.Reset()`
- [L1860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1860) **assignment_expression** `NetMsgCancelTar.emCancel = emCancelFB`
- [L1861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1861) **call_expression** `SENDTOAGENT ( pMyChar->m_dwClientID, &NetMsgCancelTar )`
- [L1867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1867) **binary_expression** `emCancelFB==EMTRADE_CANCEL_MYINVEN`
- [L1867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1867) **binary_expression** `emCancelFB==EMTRADE_CANCEL_MYINVEN \|\| emCancelFB==EMTRADE_CANCEL_TARINVEN`
- [L1867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1867) **binary_expression** `emCancelFB==EMTRADE_CANCEL_TARINVEN`
- [L1867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1867) **if_statement** `if ( emCancelFB==EMTRADE_CANCEL_MYINVEN \|\| emCancelFB==EMTRADE_CANCEL_TARINVEN )`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1869) **assignment_expression** `emCancelFB = ( emCancelFB==EMTRADE_CANCEL_MYINVEN ? EMTRADE_CANCEL_TARINVEN : EMTRADE_CANCEL_MYINVEN )`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1869) **binary_expression** `emCancelFB==EMTRADE_CANCEL_MYINVEN`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1869) **conditional_expression** `emCancelFB==EMTRADE_CANCEL_MYINVEN ? EMTRADE_CANCEL_TARINVEN : EMTRADE_CANCEL_MYINVEN`
- [L1873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1873) **assignment_expression** `NetMsgCancelTar.emCancel = emCancelFB`
- [L1874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1874) **call_expression** `SENDTOAGENT ( pTarChar->m_dwClientID, &NetMsgCancelTar )`
- [L1881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1881) **assignment_expression** `NetMsgAgreeTar.dwGaeaID = dwGaeaID`
- [L1882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1882) **assignment_expression** `NetMsgAgreeTar.emFB = EMTRADE_AGREE_OK`
- [L1884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1884) **call_expression** `SENDTOAGENT ( pMyChar->m_dwClientID, &NetMsgAgreeTar )`
- [L1885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1885) **call_expression** `SENDTOAGENT ( pTarChar->m_dwClientID, &NetMsgAgreeTar )`
- [L1888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1888) **return_statement** `return TRUE;`


### GLGaeaServer::RequestTradeCancel — [L1891–1929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1891-L1929)

`BOOL GLGaeaServer::RequestTradeCancel ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_TRADE_CANCEL *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1893) **call_expression** `GetChar ( dwGaeaID )`
- [L1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1893) **init_declarator** `pMyChar = GetChar ( dwGaeaID )`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1894) **if_statement** `if ( !pMyChar )`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1894) **return_statement** `return FALSE;`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1894) **unary_expression** `!pMyChar`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1895) **call_expression** `pMyChar->m_sTrade.Valid()`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1895) **if_statement** `if ( !pMyChar->m_sTrade.Valid() )`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1895) **return_statement** `return FALSE;`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1895) **unary_expression** `!pMyChar->m_sTrade.Valid()`
- [L1897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1897) **call_expression** `pMyChar->m_sTrade.GetTarget()`
- [L1897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1897) **init_declarator** `dwTargetID = pMyChar->m_sTrade.GetTarget()`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1898) **call_expression** `GetChar ( dwTargetID )`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1898) **init_declarator** `pTarChar = GetChar ( dwTargetID )`
- [L1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1900) **binary_expression** `!pTarChar \|\| pTarChar->m_sTrade.GetTarget()!=dwGaeaID`
- [L1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1900) **binary_expression** `pTarChar->m_sTrade.GetTarget()!=dwGaeaID`
- [L1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1900) **call_expression** `pTarChar->m_sTrade.GetTarget()`
- [L1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1900) **if_statement** `if ( !pTarChar \|\| pTarChar->m_sTrade.GetTarget()!=dwGaeaID )`
- [L1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1900) **unary_expression** `!pTarChar`
- [L1903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1903) **call_expression** `pMyChar->m_sTrade.Reset ()`
- [L1907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1907) **call_expression** `SENDTOAGENT ( pMyChar->m_dwClientID, &NetMsg )`
- [L1909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1909) **return_statement** `return FALSE;`
- [L1913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1913) **call_expression** `pMyChar->m_sTrade.Reset()`
- [L1914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1914) **call_expression** `pTarChar->m_sTrade.Reset()`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1918) **assignment_expression** `NetMsg.emCancel = EMTRADE_CANCEL_NORMAL`
- [L1919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1919) **call_expression** `SENDTOAGENT ( pMyChar->m_dwClientID, &NetMsg )`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1924) **assignment_expression** `NetMsg.emCancel = EMTRADE_CANCEL_OTHER`
- [L1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1925) **call_expression** `SENDTOAGENT ( pTarChar->m_dwClientID, &NetMsg )`
- [L1928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1928) **return_statement** `return TRUE;`


### GLGaeaServer::RequestFieldSvrCharChk — [L1931–2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1931-L2077)

`BOOL GLGaeaServer::RequestFieldSvrCharChk ( DWORD dwClientID, GLMSG::SNETPC_FIELDSVR_CHARCHK *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1933) **init_declarator** `bExist(false)`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1937) **call_expression** `m_PCNameMap.find(pNetMsg->szName)`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1937) **init_declarator** `name_iter = m_PCNameMap.find(pNetMsg->szName)`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1938) **binary_expression** `name_iter != m_PCNameMap.end()`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1938) **call_expression** `m_PCNameMap.end()`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1938) **if_statement** `if ( name_iter != m_PCNameMap.end() )`
- [L1940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1940) **init_declarator** `pChar = (*name_iter).second`
- [L1942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1942) **assignment_expression** `bExist = true`
- [L1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1946) **assignment_expression** `NetMsgForced.emForced = EMDROPOUT_ERROR`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1947) **call_expression** `SENDTOAGENT ( pChar->m_dwClientID, &NetMsgForced )`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1951) **call_expression** `pChar->SavePosition ()`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1955) **call_expression** `pChar->IsSTATE(EM_ACT_DIE)`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1955) **if_statement** `if ( pChar->IsSTATE(EM_ACT_DIE) )`
- [L1958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1958) **call_expression** `pChar->ReBirthDecExp ()`
- [L1961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1961) **if_statement** `if ( m_pDBMan )`
- [L1964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1964) **call_expression** `SetSaveDBUserID(pChar->GetUserID())`
- [L1964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1964) **call_expression** `pChar->GetUserID()`
- [L1967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1967) **binary_expression** `pChar->m_dwGuild!=CLUB_NULL`
- [L1967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1967) **if_statement** `if ( pChar->m_dwGuild!=CLUB_NULL )`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1969) **call_expression** `GLGaeaServer::GetInstance()`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1969) **call_expression** `GLGaeaServer::GetInstance().GetClubMan()`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1969) **call_expression** `GLGaeaServer::GetInstance().GetClubMan().GetClub ( pChar->m_dwGuild )`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1969) **init_declarator** `*pCLUB = GLGaeaServer::GetInstance().GetClubMan().GetClub ( pChar->m_dwGuild )`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1970) **binary_expression** `pCLUB && pChar->m_dwCharID==pCLUB->m_dwMasterID`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1970) **binary_expression** `pChar->m_dwCharID==pCLUB->m_dwMasterID`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1970) **if_statement** `if ( pCLUB && pChar->m_dwCharID==pCLUB->m_dwMasterID )`
- [L1972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1972) **call_expression** `pCLUB->SAVESTORAGE2DB ()`
- [L1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1973) **call_expression** `pCLUB->RESET_STORAGE ()`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1978) **init_declarator** `*pSaveDB = new CDbActSaveChar`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1978) **new_expression** `new CDbActSaveChar`
- [L1979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1979) **call_expression** `pSaveDB->SetInfo ( pChar->m_dwClientID, pChar->m_dwGaeaID, pChar )`
- [L1980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1980) **call_expression** `m_pDBMan->AddJob ( pSaveDB )`
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1985) **call_expression** `DropOutPC(pChar->m_dwGaeaID)`
- [L1991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1991) **call_expression** `GetChar(pNetMsg->dwGaeaID)`
- [L1991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1991) **if_statement** `if ( GetChar(pNetMsg->dwGaeaID) )`
- [L1993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1993) **call_expression** `GetChar(pNetMsg->dwGaeaID)`
- [L1993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1993) **init_declarator** `pChar = GetChar(pNetMsg->dwGaeaID)`
- [L1995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1995) **if_statement** `if ( pChar )`
- [L1997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L1997) **assignment_expression** `bExist = true`
- [L2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2001) **assignment_expression** `NetMsgForced.emForced = EMDROPOUT_ERROR`
- [L2002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2002) **call_expression** `SENDTOAGENT ( pChar->m_dwClientID, &NetMsgForced )`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2006) **call_expression** `pChar->SavePosition ()`
- [L2010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2010) **call_expression** `pChar->IsSTATE(EM_ACT_DIE)`
- [L2010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2010) **if_statement** `if ( pChar->IsSTATE(EM_ACT_DIE) )`
- [L2013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2013) **call_expression** `pChar->ReBirthDecExp ()`
- [L2016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2016) **if_statement** `if ( m_pDBMan )`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2020) **call_expression** `SetSaveDBUserID(pChar->GetUserID())`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2020) **call_expression** `pChar->GetUserID()`
- [L2023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2023) **binary_expression** `pChar->m_dwGuild!=CLUB_NULL`
- [L2023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2023) **if_statement** `if ( pChar->m_dwGuild!=CLUB_NULL )`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2025) **call_expression** `GLGaeaServer::GetInstance()`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2025) **call_expression** `GLGaeaServer::GetInstance().GetClubMan()`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2025) **call_expression** `GLGaeaServer::GetInstance().GetClubMan().GetClub ( pChar->m_dwGuild )`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2025) **init_declarator** `*pCLUB = GLGaeaServer::GetInstance().GetClubMan().GetClub ( pChar->m_dwGuild )`
- [L2026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2026) **binary_expression** `pCLUB && pChar->m_dwCharID==pCLUB->m_dwMasterID`
- [L2026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2026) **binary_expression** `pChar->m_dwCharID==pCLUB->m_dwMasterID`
- [L2026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2026) **if_statement** `if ( pCLUB && pChar->m_dwCharID==pCLUB->m_dwMasterID )`
- [L2028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2028) **call_expression** `pCLUB->SAVESTORAGE2DB ()`
- [L2029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2029) **call_expression** `pCLUB->RESET_STORAGE ()`
- [L2034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2034) **init_declarator** `*pSaveDB = new CDbActSaveChar`
- [L2034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2034) **new_expression** `new CDbActSaveChar`
- [L2035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2035) **call_expression** `pSaveDB->SetInfo ( pChar->m_dwClientID, pChar->m_dwGaeaID, pChar )`
- [L2036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2036) **call_expression** `m_pDBMan->AddJob ( pSaveDB )`
- [L2041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2041) **call_expression** `DropOutPC(pChar->m_dwGaeaID)`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2046) **call_expression** `FindSaveDBUserID ( pNetMsg->dwUserID )`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2046) **if_statement** `if ( FindSaveDBUserID ( pNetMsg->dwUserID ) )`
- [L2048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2048) **assignment_expression** `bExist = true`
- [L2054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2054) **assignment_expression** `NetMsgFb.bExist = bExist`
- [L2055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2055) **assignment_expression** `NetMsgFb.nChannel = m_nServerChannel`
- [L2056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2056) **assignment_expression** `NetMsgFb.dwFIELDID = m_dwFieldSvrID`
- [L2057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2057) **assignment_expression** `NetMsgFb.dwGaeaID = pNetMsg->dwGaeaID`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2058) **binary_expression** `CHR_ID_LENGTH+1`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2058) **call_expression** `StringCchCopy ( NetMsgFb.szName, CHR_ID_LENGTH+1, pNetMsg->szName )`
- [L2060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2060) **if_statement** `if ( bExist )`
- [L2062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2062) **if_statement** `if ( m_pDBMan )`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2065) **init_declarator** `*pToAgent = new CDbActToAgentMsg`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2065) **new_expression** `new CDbActToAgentMsg`
- [L2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2066) **call_expression** `pToAgent->SetMsg ( dwClientID, (NET_MSG_GENERIC*)&NetMsgFb )`
- [L2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2066) **cast_expression** `(NET_MSG_GENERIC*)&NetMsgFb`
- [L2067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2067) **call_expression** `m_pDBMan->AddJob ( pToAgent )`
- [L2073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2073) **call_expression** `SENDTOAGENT ( dwClientID, &NetMsgFb )`
- [L2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2076) **return_statement** `return TRUE;`


### GLGaeaServer::ServerFieldInfoReset — [L2079–2084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2079-L2084)

`BOOL GLGaeaServer::ServerFieldInfoReset ( GLMSG::SNET_FIELDINFO_RESET* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2081) **call_expression** `m_cPartyFieldMan.DelPartyAll()`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2083) **return_statement** `return TRUE;`


### GLGaeaServer::ServerSchoolFreePk — [L2086–2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2086-L2105)

`BOOL GLGaeaServer::ServerSchoolFreePk ( GLMSG::SNETPC_SCHOOLFREEPK_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2088) **if_statement** `if( GLCONST_CHAR::bPKLESS )`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2088) **return_statement** `return FALSE;`
- [L2090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2090) **call_expression** `GLSchoolFreePK::GetInstance()`
- [L2090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2090) **call_expression** `GLSchoolFreePK::GetInstance().SET ( pNetMsg->bSCHOOL_FREEPK )`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2093) **assignment_expression** `NetMsgServerInfo.bSCHOOL_FREEPK = GLSchoolFreePK::GetInstance().IsON()`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2093) **call_expression** `GLSchoolFreePK::GetInstance()`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2093) **call_expression** `GLSchoolFreePK::GetInstance().IsON()`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2095) **init_declarator** `pCHAR = NULL`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2096) **binary_expression** `i<m_dwMaxClient`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2096) **for_statement** `for ( DWORD i=0; i<m_dwMaxClient; ++i )`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2096) **init_declarator** `i=0`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2096) **update_expression** `++i`
- [L2098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2098) **assignment_expression** `pCHAR = GetChar(i)`
- [L2098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2098) **call_expression** `GetChar(i)`
- [L2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2099) **continue_statement** `continue;`
- [L2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2099) **if_statement** `if ( !pCHAR )`
- [L2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2099) **unary_expression** `!pCHAR`
- [L2101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2101) **call_expression** `SENDTOCLIENT ( pCHAR->m_dwClientID, &NetMsgServerInfo )`
- [L2104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2104) **return_statement** `return TRUE;`


### GLGaeaServer::ServerCtrlPeriod — [L2107–2112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2107-L2112)

`BOOL GLGaeaServer::ServerCtrlPeriod ( GLMSG::SNET_PERIOD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2109) **call_expression** `GLPeriod::GetInstance()`
- [L2109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2109) **call_expression** `GLPeriod::GetInstance().SetPeriod ( pNetMsg->sPRERIODTIME )`
- [L2111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2111) **return_statement** `return TRUE;`


### GLGaeaServer::ServerCtrlWeather — [L2114–2120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2114-L2120)

`BOOL GLGaeaServer::ServerCtrlWeather ( GLMSG::SNETSERVER_CTRL_WEATHER *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2116) **call_expression** `GLPeriod::GetInstance()`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2116) **call_expression** `GLPeriod::GetInstance().SetActiveWeather ( pNetMsg->bActive )`
- [L2117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2117) **call_expression** `GLPeriod::GetInstance()`
- [L2117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2117) **call_expression** `GLPeriod::GetInstance().SetWeather ( pNetMsg->dwWeather )`
- [L2119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2119) **return_statement** `return TRUE;`


### GLGaeaServer::ServerCtrlWeather2 — [L2122–2139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2122-L2139)

`BOOL GLGaeaServer::ServerCtrlWeather2 ( GLMSG::SNETSERVER_CTRL_WEATHER2 *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2125) **assignment_expression** `oneMapWeather.dwWeather = pNetMsg->dwWeather`
- [L2126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2126) **assignment_expression** `oneMapWeather.dwApplyTime = pNetMsg->dwApplyTime`
- [L2127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2127) **assignment_expression** `oneMapWeather.map_mID = pNetMsg->map_mID`
- [L2128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2128) **assignment_expression** `oneMapWeather.map_sID = pNetMsg->map_sID`
- [L2130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2130) **binary_expression** `pNetMsg->dwWeather == NULL`
- [L2130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2130) **if_statement** `if( pNetMsg->dwWeather == NULL )`
- [L2132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2132) **call_expression** `GLPeriod::GetInstance()`
- [L2132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2132) **call_expression** `GLPeriod::GetInstance().SetActiveWeather ( FALSE )`
- [L2134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2134) **call_expression** `GLPeriod::GetInstance()`
- [L2134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2134) **call_expression** `GLPeriod::GetInstance().SetActiveWeather ( TRUE )`
- [L2136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2136) **call_expression** `GLPeriod::GetInstance()`
- [L2136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2136) **call_expression** `GLPeriod::GetInstance().SetOneMapActiveWeather( oneMapWeather )`
- [L2138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2138) **return_statement** `return TRUE;`


### GLGaeaServer::ServerCtrlTime — [L2141–2154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2141-L2154)

`BOOL GLGaeaServer::ServerCtrlTime ( GLMSG::SNETSERVER_CTRL_TIME *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2143) **call_expression** `GLPeriod::GetInstance()`
- [L2143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2143) **call_expression** `GLPeriod::GetInstance().SetHour ( pNetMsg->dwTime )`
- [L2145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2145) **binary_expression** `i<m_dwMaxClient`
- [L2145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2145) **for_statement** `for ( DWORD i=0; i<m_dwMaxClient; ++i )`
- [L2145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2145) **init_declarator** `i=0`
- [L2145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2145) **update_expression** `++i`
- [L2147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2147) **call_expression** `GetChar(i)`
- [L2147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2147) **init_declarator** `pChar = GetChar(i)`
- [L2148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2148) **continue_statement** `continue;`
- [L2148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2148) **if_statement** `if ( !pChar )`
- [L2148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2148) **unary_expression** `!pChar`
- [L2150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2150) **call_expression** `pChar->MsgSendPeriod ()`
- [L2153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2153) **return_statement** `return TRUE;`


### GLGaeaServer::ServerCtrlMonth — [L2156–2160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2156-L2160)

`BOOL GLGaeaServer::ServerCtrlMonth ( GLMSG::SNETSERVER_CTRL_MONTH *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2159) **return_statement** `return TRUE;`


### GLGaeaServer::ServerCtrlGenItemHold — [L2162–2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2162-L2167)

`BOOL GLGaeaServer::ServerCtrlGenItemHold ( GLMSG::SNETSERVER_CTRL_GENITEMHOLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2164) **assignment_expression** `m_bGenItemHold = pNetMsg->bHold`
- [L2166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2166) **return_statement** `return TRUE;`


### GLGaeaServer::ServerCtrlPlayerKillingMode — [L2169–2174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2169-L2174)

`BOOL GLGaeaServer::ServerCtrlPlayerKillingMode ( GLMSG::SNET_SERVER_PLAYERKILLING_MODE *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2171) **assignment_expression** `GLCONST_CHAR::bPK_MODE = pNetMsg->bMODE`
- [L2173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2173) **return_statement** `return TRUE;`


### GLGaeaServer::VietnamAllInitTime — [L2176–2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2176-L2194)

`BOOL GLGaeaServer::VietnamAllInitTime ( GLMSG::SNETPC_VIETNAM_ALLINITTIME *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2181) **call_expression** `GetConsoleMsg()`
- [L2181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2181) **call_expression** `GetConsoleMsg()->Write ( LOG_TEXT_CONSOLE, "<string>" )`
- [L2183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2183) **init_declarator** `pCHAR = NULL`
- [L2184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2184) **call_expression** `m_mapCHARID.begin()`
- [L2184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2184) **init_declarator** `iter = m_mapCHARID.begin()`
- [L2186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2186) **binary_expression** `iter != m_mapCHARID.end()`
- [L2186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2186) **call_expression** `m_mapCHARID.end()`
- [L2186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2186) **for_statement** `for( ; iter != m_mapCHARID.end(); ++iter )`
- [L2186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2186) **update_expression** `++iter`
- [L2188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2188) **assignment_expression** `pCHAR = GetChar((*iter).second)`
- [L2188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2188) **call_expression** `GetChar((*iter).second)`
- [L2189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2189) **continue_statement** `continue;`
- [L2189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2189) **if_statement** `if ( !pCHAR )`
- [L2189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2189) **unary_expression** `!pCHAR`
- [L2191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2191) **call_expression** `pCHAR->ReceiveVietnam( pNetMsg->initTime )`
- [L2193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2193) **return_statement** `return TRUE;`


### GLGaeaServer::MsgVietTimeReset — [L2196–2215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2196-L2215)

`BOOL GLGaeaServer::MsgVietTimeReset( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNETPC_VIETNAM_TIME_REQ_FB *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2200) **call_expression** `GetChar(dwGaeaID)`
- [L2200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2200) **init_declarator** `pChar = GetChar(dwGaeaID)`
- [L2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2201) **if_statement** `if( !pChar )`
- [L2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2201) **return_statement** `return FALSE;`
- [L2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2201) **unary_expression** `!pChar`
- [L2203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2203) **assignment_expression** `pChar->m_dwVietnamGainType = GAINTYPE_MAX`
- [L2204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2204) **call_expression** `pChar->m_sVietnamSystem.Init()`
- [L2205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2205) **assignment_expression** `pChar->m_sVietnamSystem.loginTime = pNetMsg->loginTime`
- [L2206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2206) **assignment_expression** `pChar->m_sVietnamSystem.gameTime = 0`
- [L2209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2209) **assignment_expression** `NetMsg.initTime = pNetMsg->loginTime`
- [L2210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2210) **call_expression** `SENDTOCLIENT(dwClientID,&NetMsg)`
- [L2214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2214) **return_statement** `return TRUE;`


### GLGaeaServer::ServerCtrlCharDropOutForced — [L2217–2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2217-L2225)

`BOOL GLGaeaServer::ServerCtrlCharDropOutForced ( GLMSG::SNET_DROP_OUT_FORCED *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2219) **call_expression** `GetCharID ( pNetMsg->dwCharID )`
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2219) **init_declarator** `pPC = GetCharID ( pNetMsg->dwCharID )`
- [L2220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2220) **if_statement** `if ( !pPC )`
- [L2220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2220) **return_statement** `return FALSE;`
- [L2220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2220) **unary_expression** `!pPC`
- [L2222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2222) **call_expression** `ReserveDropOutPC ( pPC->m_dwGaeaID )`
- [L2224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2224) **return_statement** `return TRUE;`


### GLGaeaServer::CyberCafeClassUpdate — [L2227–2235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2227-L2235)

`BOOL GLGaeaServer::CyberCafeClassUpdate( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_CYBERCAFECLASS_UPDATE *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2229) **call_expression** `GetChar ( dwGaeaID )`
- [L2229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2229) **init_declarator** `pCHAR = GetChar ( dwGaeaID )`
- [L2230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2230) **if_statement** `if( !pCHAR )`
- [L2230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2230) **return_statement** `return FALSE;`
- [L2230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2230) **unary_expression** `!pCHAR`
- [L2231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2231) **assignment_expression** `pCHAR->m_dwThaiCCafeClass = pNetMsg->dwCyberCafeClass`
- [L2232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2232) **assignment_expression** `pCHAR->m_nMyCCafeClass = pNetMsg->dwCyberCafeClass`
- [L2234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2234) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolMove2Gate — [L2237–2276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2237-L2276)

`BOOL GLGaeaServer::GMCtrolMove2Gate ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_MOVE2GATE_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2239) **call_expression** `GetChar ( pNetMsg->dwGaeaID )`
- [L2239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2239) **init_declarator** `pPC = GetChar ( pNetMsg->dwGaeaID )`
- [L2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2240) **if_statement** `if ( !pPC )`
- [L2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2240) **return_statement** `return FALSE;`
- [L2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2240) **unary_expression** `!pPC`
- [L2242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2242) **binary_expression** `m_dwAgentSlot != dwClientID`
- [L2242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2242) **if_statement** `if ( m_dwAgentSlot != dwClientID )`
- [L2242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2242) **return_statement** `return FALSE;`
- [L2245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2245) **init_declarator** `* pInLandMan = NULL`
- [L2246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2246) **init_declarator** `* pInGateMan = NULL`
- [L2247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2247) **init_declarator** `pInGate = NULL`
- [L2248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2248) **init_declarator** `vStartPos(0,0,0)`
- [L2250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2250) **init_declarator** `* pGateMan = NULL`
- [L2251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2251) **init_declarator** `pGate = NULL`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2253) **assignment_expression** `pGateMan = &pPC->m_pLandMan->GetLandGateMan()`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2253) **call_expression** `pPC->m_pLandMan->GetLandGateMan()`
- [L2254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2254) **assignment_expression** `pGate = pGateMan->FindLandGate ( pNetMsg->dwGATE )`
- [L2254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2254) **call_expression** `pGateMan->FindLandGate ( pNetMsg->dwGATE )`
- [L2255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2255) **if_statement** `if ( !pGate )`
- [L2255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2255) **return_statement** `return FALSE;`
- [L2255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2255) **unary_expression** `!pGate`
- [L2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2257) **assignment_expression** `vStartPos = pGate->GetGenPos ( DxLandGate::GEN_RENDUM )`
- [L2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2257) **call_expression** `pGate->GetGenPos ( DxLandGate::GEN_RENDUM )`
- [L2261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2261) **call_expression** `pPC->SetPosition ( vStartPos )`
- [L2266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2266) **assignment_expression** `NetMsgFB.vPOS = pPC->m_vPos`
- [L2267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2267) **call_expression** `SENDTOCLIENT ( pPC->m_dwClientID, &NetMsgFB )`
- [L2270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2270) **assignment_expression** `NetMsgBrd.dwGaeaID = pPC->m_dwGaeaID`
- [L2271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2271) **assignment_expression** `NetMsgBrd.vPOS = pPC->m_vPos`
- [L2273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2273) **call_expression** `pPC->SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgBrd )`
- [L2273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2273) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBrd`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2275) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolMove2MapPos — [L2278–2343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2278-L2343)

`BOOL GLGaeaServer::GMCtrolMove2MapPos ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_MOVE2MAPPOS_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2280) **call_expression** `GetChar ( pNetMsg->dwGaeaID )`
- [L2280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2280) **init_declarator** `pChar = GetChar ( pNetMsg->dwGaeaID )`
- [L2281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2281) **if_statement** `if ( !pChar )`
- [L2281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2281) **return_statement** `return FALSE;`
- [L2281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2281) **unary_expression** `!pChar`
- [L2283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2283) **binary_expression** `m_dwAgentSlot != dwClientID`
- [L2283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2283) **if_statement** `if ( m_dwAgentSlot != dwClientID )`
- [L2283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2283) **return_statement** `return FALSE;`
- [L2285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2285) **init_declarator** `nidMAP = pNetMsg->nidMAP`
- [L2287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2287) **binary_expression** `nidMAP==SNATIVEID(false)`
- [L2287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2287) **call_expression** `SNATIVEID(false)`
- [L2287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2287) **if_statement** `if ( nidMAP==SNATIVEID(false) )`
- [L2287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2287) **return_statement** `return FALSE;`
- [L2289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2289) **call_expression** `m_MapList.find ( nidMAP.dwID )`
- [L2289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2289) **init_declarator** `iter = m_MapList.find ( nidMAP.dwID )`
- [L2290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2290) **binary_expression** `iter==m_MapList.end()`
- [L2290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2290) **call_expression** `m_MapList.end()`
- [L2290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2290) **if_statement** `if ( iter==m_MapList.end() )`
- [L2290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2290) **return_statement** `return FALSE;`
- [L2292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2292) **init_declarator** `*pMapNode = &(*iter).second`
- [L2295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2295) **call_expression** `pMapNode->strFile.c_str()`
- [L2295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2295) **call_expression** `sMapAxisInfo.LoadFile ( pMapNode->strFile.c_str() )`
- [L2297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2297) **init_declarator** `vPOS(0,0,0)`
- [L2298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2298) **call_expression** `sMapAxisInfo.MapPos2MiniPos ( pNetMsg->dwPOSX, pNetMsg->dwPOSY, vPOS.x, vPOS.z )`
- [L2301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2301) **binary_expression** `pMapNode->dwFieldSID!=m_dwFieldSvrID`
- [L2301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2301) **if_statement** `if ( pMapNode->dwFieldSID!=m_dwFieldSvrID )`
- [L2304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2304) **assignment_expression** `NetMsgAg.sMAPID = nidMAP`
- [L2305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2305) **assignment_expression** `NetMsgAg.dwGATEID = UINT_MAX`
- [L2306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2306) **assignment_expression** `NetMsgAg.vPOS = vPOS`
- [L2307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2307) **call_expression** `GLGaeaServer::GetInstance()`
- [L2307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2307) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( pChar->m_dwClientID, &NetMsgAg )`
- [L2314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2314) **init_declarator** `sCurMapID = pChar->m_sMapID`
- [L2316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2316) **call_expression** `RequestInvenRecallThisSvr ( pChar, nidMAP, UINT_MAX, vPOS )`
- [L2316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2316) **init_declarator** `bOK = RequestInvenRecallThisSvr ( pChar, nidMAP, UINT_MAX, vPOS )`
- [L2317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2317) **if_statement** `if ( !bOK )`
- [L2317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2317) **unary_expression** `!bOK`
- [L2319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2319) **assignment_expression** `NetMsgFB.emFB = EMREQ_RECALL_FB_FAIL`
- [L2320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2320) **call_expression** `SENDTOCLIENT ( pChar->m_dwClientID, &NetMsgFB )`
- [L2321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2321) **return_statement** `return FALSE;`
- [L2325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2325) **binary_expression** `sCurMapID != nidMAP`
- [L2325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2325) **if_statement** `if ( sCurMapID != nidMAP )`
- [L2327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2327) **binary_expression** `i<EMBLOW_MULTI`
- [L2327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2327) **call_expression** `pChar->DISABLEBLOW ( i )`
- [L2327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2327) **for_statement** `for ( int i=0; i<EMBLOW_MULTI; ++i )`
- [L2327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2327) **init_declarator** `i=0`
- [L2327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2327) **update_expression** `++i`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2328) **binary_expression** `i<SKILLFACT_SIZE`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2328) **call_expression** `pChar->DISABLESKEFF ( i )`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2328) **for_statement** `for ( int i=0; i<SKILLFACT_SIZE; ++i )`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2328) **init_declarator** `i=0`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2328) **update_expression** `++i`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2329) **call_expression** `pChar->DISABLEALLLANDEFF()`
- [L2332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2332) **call_expression** `pChar->ResetAction()`
- [L2336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2336) **assignment_expression** `NetMsgFB.emFB = EMREQ_RECALL_FB_OK`
- [L2337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2337) **assignment_expression** `NetMsgFB.sMAPID = nidMAP`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2338) **assignment_expression** `NetMsgFB.vPOS = pChar->m_vPos`
- [L2339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2339) **call_expression** `GLGaeaServer::GetInstance()`
- [L2339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2339) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( pChar->m_dwClientID, &NetMsgFB )`
- [L2342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2342) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrlWhereNpc — [L2345–2378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2345-L2378)

`BOOL GLGaeaServer::GMCtrlWhereNpc ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_WHERE_NPC_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2347) **if_statement** `if ( !m_bEmulator )`
- [L2347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2347) **unary_expression** `!m_bEmulator`
- [L2349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2349) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2349) **if_statement** `if ( dwClientID != m_dwAgentSlot )`
- [L2349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2349) **return_statement** `return FALSE;`
- [L2353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2353) **call_expression** `GetChar ( pNetMsg->dwGaeaID )`
- [L2353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2353) **init_declarator** `pCHAR = GetChar ( pNetMsg->dwGaeaID )`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2354) **if_statement** `if ( !pCHAR )`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2354) **return_statement** `return FALSE;`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2354) **unary_expression** `!pCHAR`
- [L2356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2356) **if_statement** `if ( pCHAR->m_pLandMan )`
- [L2358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2358) **init_declarator** `*pLandMan = pCHAR->m_pLandMan`
- [L2361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2361) **init_declarator** `pCrow = NULL`
- [L2363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2363) **binary_expression** `i<MAXCROW`
- [L2363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2363) **for_statement** `for ( DWORD i=0; i<MAXCROW; ++i )`
- [L2363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2363) **init_declarator** `i=0`
- [L2363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2363) **update_expression** `++i`
- [L2365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2365) **assignment_expression** `pCrow = pLandMan->GetCrow(i)`
- [L2365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2365) **call_expression** `pLandMan->GetCrow(i)`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2366) **binary_expression** `pCrow && pCrow->m_pCrowData->sNativeID==pNetMsg->nidNPC`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2366) **binary_expression** `pCrow->m_pCrowData->sNativeID==pNetMsg->nidNPC`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2366) **if_statement** `if ( pCrow && pCrow->m_pCrowData->sNativeID==pNetMsg->nidNPC )`
- [L2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2368) **call_expression** `pCrow->GetPosition()`
- [L2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2368) **call_expression** `pLandMan->GetMapAxisInfo()`
- [L2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2368) **call_expression** `pLandMan->GetMapAxisInfo().Convert2MapPos ( pCrow->GetPosition().x, pCrow->GetPosition().z, nPosX, nPosY )`
- [L2370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2370) **assignment_expression** `NetMsgFB.nPosX = nPosX`
- [L2371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2371) **assignment_expression** `NetMsgFB.nPosY = nPosY`
- [L2372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2372) **call_expression** `GLGaeaServer::GetInstance()`
- [L2372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2372) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( pCHAR->m_dwClientID, &NetMsgFB )`
- [L2377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2377) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolWherePcPos — [L2380–2403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2380-L2403)

`BOOL GLGaeaServer::GMCtrolWherePcPos ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_WHERE_PC_POS *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2382) **call_expression** `GetChar ( dwGaeaID )`
- [L2382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2382) **init_declarator** `pCHAR = GetChar ( dwGaeaID )`
- [L2383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2383) **if_statement** `if ( !pCHAR )`
- [L2383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2383) **return_statement** `return FALSE;`
- [L2383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2383) **unary_expression** `!pCHAR`
- [L2384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2384) **binary_expression** `pCHAR->m_dwUserLvl < USER_GM3`
- [L2384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2384) **if_statement** `if ( pCHAR->m_dwUserLvl < USER_GM3 )`
- [L2384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2384) **return_statement** `return FALSE;`
- [L2386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2386) **init_declarator** `bFOUD(false)`
- [L2389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2389) **assignment_expression** `pCHAR = GetCharID(pNetMsg->dwCHARID)`
- [L2389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2389) **call_expression** `GetCharID(pNetMsg->dwCHARID)`
- [L2390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2390) **binary_expression** `pCHAR && pCHAR->m_pLandMan`
- [L2390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2390) **if_statement** `if ( pCHAR && pCHAR->m_pLandMan )`
- [L2392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2392) **assignment_expression** `bFOUD = true`
- [L2393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2393) **call_expression** `pCHAR->m_pLandMan->GetMapAxisInfo()`
- [L2393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2393) **call_expression** `pCHAR->m_pLandMan->GetMapAxisInfo().Convert2MapPos ( pCHAR->m_vPos.x, pCHAR->m_vPos.z, nPosX, nPosY )`
- [L2397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2397) **assignment_expression** `NetMsgFB.bFOUND = bFOUD`
- [L2398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2398) **assignment_expression** `NetMsgFB.nPosX = nPosX`
- [L2399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2399) **assignment_expression** `NetMsgFB.nPosY = nPosY`
- [L2400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2400) **call_expression** `GLGaeaServer::GetInstance()`
- [L2400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2400) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L2402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2402) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrlWarningMSG — [L2405–2446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2405-L2446)

`BOOL GLGaeaServer::GMCtrlWarningMSG ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_WARNING_MSG_FLD* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2408) **assignment_expression** `NetMsgBrd.bOn = pNetMsg->bOn`
- [L2410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2410) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2410) **if_statement** `if ( dwClientID != m_dwAgentSlot )`
- [L2410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2410) **return_statement** `return FALSE;`
- [L2412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2412) **call_expression** `GetChar ( pNetMsg->dwGaeaID )`
- [L2412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2412) **init_declarator** `pCHAR = GetChar ( pNetMsg->dwGaeaID )`
- [L2413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2413) **if_statement** `if ( !pCHAR )`
- [L2413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2413) **return_statement** `return FALSE;`
- [L2413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2413) **unary_expression** `!pCHAR`
- [L2415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2415) **call_expression** `pCHAR->m_pLandMan->GetLandTree()`
- [L2415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2415) **init_declarator** `* pLandTree = pCHAR->m_pLandMan->GetLandTree()`
- [L2416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2416) **if_statement** `if ( !pLandTree )`
- [L2416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2416) **return_statement** `return FALSE;`
- [L2416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2416) **unary_expression** `!pLandTree`
- [L2420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2420) **call_expression** `pCHAR->m_pLandMan->GetNaviMeshAABB ( vMax, vMin )`
- [L2422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2422) **init_declarator** `* pQuadNode = NULL`
- [L2423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2423) **cast_expression** `(int)vMax.x`
- [L2423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2423) **cast_expression** `(int)vMax.z`
- [L2423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2423) **cast_expression** `(int)vMin.x`
- [L2423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2423) **cast_expression** `(int)vMin.z`
- [L2423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2423) **init_declarator** `bRect( (int)vMax.x,(int)vMax.z,(int)vMin.x,(int)vMin.z )`
- [L2424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2424) **call_expression** `pLandTree->FindNodes ( bRect, pLandTree->GetRootNode(), &pQuadNode )`
- [L2424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2424) **call_expression** `pLandTree->GetRootNode()`
- [L2426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2426) **init_declarator** `* pLandNode = NULL`
- [L2427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2427) **init_declarator** `*pCharCur = NULL`
- [L2428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2428) **init_declarator** `pGLChar = NULL`
- [L2429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2429) **assignment_expression** `pQuadNode = pQuadNode->pFindNext`
- [L2429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2429) **for_statement** `for ( ; pQuadNode; pQuadNode = pQuadNode->pFindNext )`
- [L2431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2431) **assignment_expression** `pLandNode = pQuadNode->pData`
- [L2433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2433) **binary_expression** `pLandTree->GetCellNum()>pQuadNode->dwCID`
- [L2433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2433) **binary_expression** `pLandTree->GetCellNum()>pQuadNode->dwCID&&"<string>"`
- [L2433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2433) **call_expression** `GASSERT(pLandTree->GetCellNum()>pQuadNode->dwCID&&"<string>")`
- [L2433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2433) **call_expression** `pLandTree->GetCellNum()`
- [L2435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2435) **assignment_expression** `pCharCur = pLandNode->m_PCList.m_pHead`
- [L2436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2436) **assignment_expression** `pCharCur = pCharCur->pNext`
- [L2436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2436) **for_statement** `for ( ; pCharCur; pCharCur = pCharCur->pNext )`
- [L2438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2438) **assignment_expression** `pGLChar = pCharCur->Data`
- [L2439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2439) **continue_statement** `continue;`
- [L2439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2439) **if_statement** `if( !pGLChar )`
- [L2439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2439) **unary_expression** `!pGLChar`
- [L2441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2441) **call_expression** `SENDTOCLIENT ( pGLChar->m_dwClientID, &NetMsgBrd )`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2445) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolBigHead — [L2448–2455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2448-L2455)

`BOOL GLGaeaServer::GMCtrolBigHead ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_BIGHEAD* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2450) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2450) **if_statement** `if ( dwClientID != m_dwAgentSlot )`
- [L2450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2450) **return_statement** `return FALSE;`
- [L2452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2452) **assignment_expression** `m_bBigHead = pNetMsg->bBIGHEAD`
- [L2454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2454) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolBigHand — [L2457–2464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2457-L2464)

`BOOL GLGaeaServer::GMCtrolBigHand ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_BIGHAND *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2459) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2459) **if_statement** `if ( dwClientID != m_dwAgentSlot )`
- [L2459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2459) **return_statement** `return FALSE;`
- [L2461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2461) **assignment_expression** `m_bBigHand = pNetMsg->bBIGHAND`
- [L2463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2463) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolFreePK — [L2466–2476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2466-L2476)

`BOOL GLGaeaServer::GMCtrolFreePK ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_FREEPK *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2468) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2468) **if_statement** `if ( dwClientID != m_dwAgentSlot )`
- [L2468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2468) **return_statement** `return FALSE;`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2470) **binary_expression** `pNetMsg->dwPKTIME != 0`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2470) **if_statement** `if ( pNetMsg->dwPKTIME != 0 )`
- [L2471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2471) **assignment_expression** `m_bBrightEvent = true`
- [L2473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2473) **assignment_expression** `m_bBrightEvent = false`
- [L2475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2475) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolSetPrivateMarket — [L2479–2488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2479-L2488)

`BOOL GLGaeaServer::GMCtrolSetPrivateMarket ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_SET_PRIVATE_MARKET *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2481) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2481) **if_statement** `if ( dwClientID != m_dwAgentSlot )`
- [L2481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2481) **return_statement** `return FALSE;`
- [L2483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2483) **assignment_expression** `m_bAllowPrivateMarket = pNetMsg->bEnable`
- [L2485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2485) **call_expression** `GetConsoleMsg()`
- [L2485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2485) **call_expression** `GetConsoleMsg()->Write ( LOG_TEXT_CONSOLE, "<string>", m_bAllowPrivateMarket? "<string>":"<string>" )`
- [L2485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2485) **conditional_expression** `m_bAllowPrivateMarket? "<string>":"<string>"`
- [L2487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2487) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolSetMegaPhone — [L2491–2500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2491-L2500)

`BOOL GLGaeaServer::GMCtrolSetMegaPhone ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_SET_MEGAPHONE *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2493) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2493) **if_statement** `if ( dwClientID != m_dwAgentSlot )`
- [L2493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2493) **return_statement** `return FALSE;`
- [L2495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2495) **assignment_expression** `m_bAllowMegaPhone = pNetMsg->bEnable`
- [L2497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2497) **call_expression** `GetConsoleMsg()`
- [L2497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2497) **call_expression** `GetConsoleMsg()->Write ( LOG_TEXT_CONSOLE, "<string>", m_bAllowMegaPhone? "<string>":"<string>" )`
- [L2497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2497) **conditional_expression** `m_bAllowMegaPhone? "<string>":"<string>"`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2499) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolEventEx — [L2502–2522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2502-L2522)

`BOOL GLGaeaServer::GMCtrolEventEx ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_EVENT_EX *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2504) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2504) **if_statement** `if( dwClientID != m_dwAgentSlot )`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2504) **return_statement** `return FALSE;`
- [L2505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2505) **if_statement** `if( !pNetMsg )`
- [L2505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2505) **return_statement** `return FALSE;`
- [L2505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2505) **unary_expression** `!pNetMsg`
- [L2506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2506) **binary_expression** `pNetMsg->emType == EMGM_EVENT_NONE`
- [L2506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2506) **if_statement** `if( pNetMsg->emType == EMGM_EVENT_NONE )`
- [L2506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2506) **return_statement** `return FALSE;`
- [L2508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2508) **call_expression** `m_sEVENTFACT.SetEVENT( pNetMsg->emType, pNetMsg->wValue )`
- [L2510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2510) **init_declarator** `pCHAR = NULL`
- [L2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2511) **call_expression** `m_mapCHARID.begin()`
- [L2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2511) **init_declarator** `iter = m_mapCHARID.begin()`
- [L2513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2513) **binary_expression** `iter != m_mapCHARID.end()`
- [L2513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2513) **call_expression** `m_mapCHARID.end()`
- [L2513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2513) **for_statement** `for( ; iter != m_mapCHARID.end(); ++iter )`
- [L2513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2513) **update_expression** `++iter`
- [L2515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2515) **assignment_expression** `pCHAR = GetChar((*iter).second)`
- [L2515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2515) **call_expression** `GetChar((*iter).second)`
- [L2516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2516) **continue_statement** `continue;`
- [L2516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2516) **if_statement** `if ( !pCHAR )`
- [L2516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2516) **unary_expression** `!pCHAR`
- [L2518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2518) **call_expression** `pCHAR->ReceiveEventEx( pNetMsg->emType, pNetMsg->wValue )`
- [L2521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2521) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolEventExEnd — [L2524–2544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2524-L2544)

`BOOL GLGaeaServer::GMCtrolEventExEnd ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_EVENT_EX_END *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2526) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2526) **if_statement** `if( dwClientID != m_dwAgentSlot )`
- [L2526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2526) **return_statement** `return FALSE;`
- [L2527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2527) **if_statement** `if( !pNetMsg )`
- [L2527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2527) **return_statement** `return FALSE;`
- [L2527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2527) **unary_expression** `!pNetMsg`
- [L2528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2528) **binary_expression** `pNetMsg->emType == EMGM_EVENT_NONE`
- [L2528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2528) **if_statement** `if( pNetMsg->emType == EMGM_EVENT_NONE )`
- [L2528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2528) **return_statement** `return FALSE;`
- [L2530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2530) **call_expression** `m_sEVENTFACT.ResetEVENT( pNetMsg->emType )`
- [L2532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2532) **init_declarator** `pCHAR = NULL`
- [L2533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2533) **call_expression** `m_mapCHARID.begin()`
- [L2533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2533) **init_declarator** `iter = m_mapCHARID.begin()`
- [L2535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2535) **binary_expression** `iter != m_mapCHARID.end()`
- [L2535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2535) **call_expression** `m_mapCHARID.end()`
- [L2535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2535) **for_statement** `for( ; iter != m_mapCHARID.end(); ++iter )`
- [L2535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2535) **update_expression** `++iter`
- [L2537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2537) **assignment_expression** `pCHAR = GetChar((*iter).second)`
- [L2537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2537) **call_expression** `GetChar((*iter).second)`
- [L2538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2538) **continue_statement** `continue;`
- [L2538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2538) **if_statement** `if ( !pCHAR )`
- [L2538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2538) **unary_expression** `!pCHAR`
- [L2540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2540) **call_expression** `pCHAR->ReceiveEventEx( pNetMsg->emType, 0 )`
- [L2543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2543) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolLimitEventBegin — [L2546–2578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2546-L2578)

`BOOL GLGaeaServer::GMCtrolLimitEventBegin ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_LIMIT_EVENT_BEGIN *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2548) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2548) **if_statement** `if( dwClientID != m_dwAgentSlot )`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2548) **return_statement** `return FALSE;`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2549) **if_statement** `if( !pNetMsg )`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2549) **return_statement** `return FALSE;`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2549) **unary_expression** `!pNetMsg`
- [L2553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2553) **assignment_expression** `sEventState.bEventStart = TRUE`
- [L2554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2554) **assignment_expression** `sEventState.fItemGainRate = pNetMsg->itemGain_Rate`
- [L2555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2555) **assignment_expression** `sEventState.fExpGainRate = pNetMsg->expGain_Rate`
- [L2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2556) **assignment_expression** `sEventState.MinEventLevel = pNetMsg->start_Lv`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2557) **assignment_expression** `sEventState.MaxEventLevel = pNetMsg->end_Lv`
- [L2560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2560) **assignment_expression** `sEventState.EventPlayTime = pNetMsg->play_Time * 60`
- [L2560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2560) **binary_expression** `pNetMsg->play_Time * 60`
- [L2561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2561) **assignment_expression** `sEventState.EventBusterTime = pNetMsg->buster_Time * 60`
- [L2561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2561) **binary_expression** `pNetMsg->buster_Time * 60`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2563) **assignment_expression** `m_sEventState = sEventState`
- [L2565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2565) **init_declarator** `pCHAR = NULL`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2566) **call_expression** `m_mapCHARID.begin()`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2566) **init_declarator** `iter = m_mapCHARID.begin()`
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2568) **binary_expression** `iter != m_mapCHARID.end()`
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2568) **call_expression** `m_mapCHARID.end()`
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2568) **for_statement** `for( ; iter != m_mapCHARID.end(); ++iter )`
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2568) **update_expression** `++iter`
- [L2570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2570) **assignment_expression** `pCHAR = GetChar((*iter).second)`
- [L2570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2570) **call_expression** `GetChar((*iter).second)`
- [L2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2571) **continue_statement** `continue;`
- [L2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2571) **if_statement** `if ( !pCHAR )`
- [L2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2571) **unary_expression** `!pCHAR`
- [L2573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2573) **call_expression** `pCHAR->ReceiveBeginEvent( sEventState )`
- [L2577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2577) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolLimitEventTimeReset — [L2580–2590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2580-L2590)

`BOOL GLGaeaServer::GMCtrolLimitEventTimeReset ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_LIMIT_EVENT_TIME_RESET *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2582) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2582) **if_statement** `if( dwClientID != m_dwAgentSlot )`
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2582) **return_statement** `return FALSE;`
- [L2583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2583) **if_statement** `if( !pNetMsg )`
- [L2583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2583) **return_statement** `return FALSE;`
- [L2583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2583) **unary_expression** `!pNetMsg`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2585) **init_declarator** `pCHAR = NULL`
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2586) **assignment_expression** `pCHAR = GetChar( pNetMsg->dwGaeaID )`
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2586) **call_expression** `GetChar( pNetMsg->dwGaeaID )`
- [L2587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2587) **assignment_expression** `pCHAR->m_sEventTime.loginTime = pNetMsg->loginTime`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2589) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolLimitEventEnd — [L2592–2616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2592-L2616)

`BOOL GLGaeaServer::GMCtrolLimitEventEnd ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_LIMIT_EVENT_END *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2594) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2594) **if_statement** `if( dwClientID != m_dwAgentSlot )`
- [L2594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2594) **return_statement** `return FALSE;`
- [L2595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2595) **if_statement** `if( !pNetMsg )`
- [L2595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2595) **return_statement** `return FALSE;`
- [L2595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2595) **unary_expression** `!pNetMsg`
- [L2598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2598) **assignment_expression** `sEventState.bEventStart = FALSE`
- [L2599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2599) **assignment_expression** `m_sEventState = sEventState`
- [L2602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2602) **init_declarator** `pCHAR = NULL`
- [L2603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2603) **call_expression** `m_mapCHARID.begin()`
- [L2603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2603) **init_declarator** `iter = m_mapCHARID.begin()`
- [L2606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2606) **binary_expression** `iter != m_mapCHARID.end()`
- [L2606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2606) **call_expression** `m_mapCHARID.end()`
- [L2606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2606) **for_statement** `for( ; iter != m_mapCHARID.end(); ++iter )`
- [L2606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2606) **update_expression** `++iter`
- [L2608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2608) **assignment_expression** `pCHAR = GetChar((*iter).second)`
- [L2608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2608) **call_expression** `GetChar((*iter).second)`
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2609) **continue_statement** `continue;`
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2609) **if_statement** `if ( !pCHAR )`
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2609) **unary_expression** `!pCHAR`
- [L2611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2611) **call_expression** `SENDTOCLIENT ( pCHAR->m_dwClientID, &NetMsgEventEndFb )`
- [L2615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2615) **return_statement** `return TRUE;`


### GLGaeaServer::GMKicUser — [L2619–2634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2619-L2634)

`BOOL GLGaeaServer::GMKicUser( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_KICK_USER_PROC_FLD* pNetMsgFld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2621) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2621) **if_statement** `if ( dwClientID != m_dwAgentSlot )`
- [L2621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2621) **return_statement** `return FALSE;`
- [L2623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2623) **call_expression** `GetCharID ( pNetMsgFld->dwID )`
- [L2623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2623) **init_declarator** `pTARCHAR = GetCharID ( pNetMsgFld->dwID )`
- [L2624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2624) **if_statement** `if ( !pTARCHAR )`
- [L2624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2624) **return_statement** `return FALSE;`
- [L2624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2624) **unary_expression** `!pTARCHAR`
- [L2626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2626) **call_expression** `GetChar( dwGaeaID )`
- [L2626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2626) **init_declarator** `pMyChar = GetChar( dwGaeaID )`
- [L2627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2627) **if_statement** `if( !pMyChar )`
- [L2627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2627) **return_statement** `return FALSE;`
- [L2627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2627) **unary_expression** `!pMyChar`
- [L2629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2629) **call_expression** `CDebugSet::ToFileWithTime( "<string>", "<string>", pMyChar->m_dwCharID, pMyChar->m_szName, pTARCHAR->m_dwCharID, pTARCHAR->m_szName )`
- [L2631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2631) **call_expression** `ReserveDropOutPC ( pTARCHAR->GetCtrlID() )`
- [L2631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2631) **call_expression** `pTARCHAR->GetCtrlID()`
- [L2633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2633) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolShowMeTheMoney — [L2636–2653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2636-L2653)

`BOOL GLGaeaServer::GMCtrolShowMeTheMoney( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_SHOWMETHEMONEY_FLD* pNetMsgFld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2638) **binary_expression** `defined(_RELEASED) \|\| defined(KRT_PARAM)`
- [L2639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2639) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2639) **if_statement** `if ( dwClientID != m_dwAgentSlot )`
- [L2639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2639) **return_statement** `return FALSE;`
- [L2641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2641) **call_expression** `GetChar ( pNetMsgFld->dwGaeaID )`
- [L2641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2641) **init_declarator** `pCHAR = GetChar ( pNetMsgFld->dwGaeaID )`
- [L2642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2642) **if_statement** `if ( !pCHAR )`
- [L2642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2642) **return_statement** `return FALSE;`
- [L2642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2642) **unary_expression** `!pCHAR`
- [L2644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2644) **call_expression** `pCHAR->CheckMoneyUpdate( pCHAR->m_lnMoney, pNetMsgFld->llMoney, TRUE, "<string>" )`
- [L2645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2645) **assignment_expression** `pCHAR->m_lnMoney += pNetMsgFld->llMoney`
- [L2648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2648) **assignment_expression** `NetMsgFB.llMoney = pCHAR->m_lnMoney`
- [L2649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2649) **call_expression** `SENDTOCLIENT ( pCHAR->m_dwClientID, &NetMsgFB )`
- [L2652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2652) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolMoPrintCrowList — [L2656–2728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2656-L2728)

`BOOL GLGaeaServer::GMCtrolMoPrintCrowList ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_PRINT_CROWLIST_FLD* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2658) **binary_expression** `!m_bEmulator && dwClientID != m_dwAgentSlot`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2658) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2658) **if_statement** `if ( !m_bEmulator && dwClientID != m_dwAgentSlot )`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2658) **return_statement** `return FALSE;`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2658) **unary_expression** `!m_bEmulator`
- [L2660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2660) **call_expression** `GetChar ( pNetMsg->dwGaeaID )`
- [L2660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2660) **init_declarator** `pCHAR = GetChar ( pNetMsg->dwGaeaID )`
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2661) **if_statement** `if ( !pCHAR )`
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2661) **return_statement** `return FALSE;`
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2661) **unary_expression** `!pCHAR`
- [L2662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2662) **if_statement** `if ( !pCHAR->m_pLandMan )`
- [L2662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2662) **return_statement** `return FALSE;`
- [L2662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2662) **unary_expression** `!pCHAR->m_pLandMan`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2672) **assignment_expression** `emCrow = CROW_MOB`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2672) **binary_expression** `pNetMsg->dwFindMob == 1`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2672) **if_statement** `if ( pNetMsg->dwFindMob == 1 )`
- [L2673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2673) **assignment_expression** `emCrow = CROW_NPC`
- [L2673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2673) **binary_expression** `pNetMsg->dwFindMob == 2`
- [L2673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2673) **if_statement** `if ( pNetMsg->dwFindMob == 2 )`
- [L2676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2676) **assignment_expression** `i = 0`
- [L2676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2676) **binary_expression** `i < MAXCROW`
- [L2676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2676) **for_statement** `for ( i = 0; i < MAXCROW; i++ )`
- [L2676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2676) **update_expression** `i++`
- [L2678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2678) **assignment_expression** `pCrow = NULL`
- [L2679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2679) **assignment_expression** `pCrowData = NULL`
- [L2681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2681) **assignment_expression** `pCrow = pCHAR->m_pLandMan->GetCrow( i )`
- [L2681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2681) **call_expression** `pCHAR->m_pLandMan->GetCrow( i )`
- [L2682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2682) **binary_expression** `pCrow == NULL`
- [L2682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2682) **continue_statement** `continue;`
- [L2682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2682) **if_statement** `if( pCrow == NULL )`
- [L2684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2684) **assignment_expression** `pCrowData = pCrow->m_pCrowData`
- [L2685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2685) **binary_expression** `pCrowData == NULL`
- [L2685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2685) **continue_statement** `continue;`
- [L2685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2685) **if_statement** `if( pCrowData == NULL )`
- [L2686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2686) **binary_expression** `pNetMsg->dwFindMob != 0`
- [L2686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2686) **if_statement** `if( pNetMsg->dwFindMob != 0 )`
- [L2688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2688) **binary_expression** `pCrowData->m_emCrow != emCrow`
- [L2688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2688) **continue_statement** `continue;`
- [L2688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2688) **if_statement** `if( pCrowData->m_emCrow != emCrow )`
- [L2689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2689) **binary_expression** `pCrowData->m_emCrow != emCrow`
- [L2689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2689) **continue_statement** `continue;`
- [L2689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2689) **if_statement** `if( pCrowData->m_emCrow != emCrow )`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2693) **assignment_expression** `dwID = pCrow->m_sNativeID.dwID`
- [L2695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2695) **binary_expression** `vecCrowDataList.count( dwID ) == 0`
- [L2695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2695) **call_expression** `vecCrowDataList.count( dwID )`
- [L2695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2695) **if_statement** `if( vecCrowDataList.count( dwID ) == 0 )`
- [L2697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2697) **call_expression** `std::make_pair( dwID, 1 )`
- [L2697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2697) **call_expression** `vecCrowDataList.insert( std::make_pair( dwID, 1 ) )`
- [L2701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2701) **assignment_expression** `vecCrowDataList[dwID] += 1`
- [L2706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2706) **call_expression** `vecCrowDataList.begin()`
- [L2706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2706) **init_declarator** `iter = vecCrowDataList.begin()`
- [L2707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2707) **call_expression** `vecCrowDataList.end()`
- [L2707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2707) **init_declarator** `iter_end = vecCrowDataList.end()`
- [L2710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2710) **assignment_expression** `NetMsgFB.emCrow = emCrow`
- [L2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2712) **binary_expression** `iter != iter_end`
- [L2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2712) **for_statement** `for ( ; iter != iter_end; ++iter )`
- [L2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2712) **update_expression** `++iter`
- [L2714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2714) **init_declarator** `sID = iter->first`
- [L2715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2715) **init_declarator** `nNum = iter->second`
- [L2718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2718) **assignment_expression** `NetMsgFB.mID = sID.wMainID`
- [L2719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2719) **assignment_expression** `NetMsgFB.sID = sID.wSubID`
- [L2720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2720) **assignment_expression** `NetMsgFB.wNum = nNum`
- [L2722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2722) **call_expression** `GLGaeaServer::GetInstance()`
- [L2722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2722) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( pCHAR->m_dwClientID, &NetMsgFB )`
- [L2727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2727) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolMobGen — [L2730–2751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2730-L2751)

`BOOL GLGaeaServer::GMCtrolMobGen ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_MOB_GEN_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2732) **binary_expression** `!m_bEmulator && dwClientID != m_dwAgentSlot`
- [L2732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2732) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2732) **if_statement** `if ( !m_bEmulator && dwClientID != m_dwAgentSlot )`
- [L2732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2732) **return_statement** `return FALSE;`
- [L2732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2732) **unary_expression** `!m_bEmulator`
- [L2734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2734) **init_declarator** `sID(pNetMsg->wMainID,pNetMsg->wSubID)`
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2735) **call_expression** `GLCrowDataMan::GetInstance()`
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2735) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( sID )`
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2735) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( sID )`
- [L2736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2736) **if_statement** `if ( !pCrowData )`
- [L2736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2736) **return_statement** `return FALSE;`
- [L2736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2736) **unary_expression** `!pCrowData`
- [L2738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2738) **call_expression** `GetChar ( pNetMsg->dwGaeaID )`
- [L2738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2738) **init_declarator** `pCHAR = GetChar ( pNetMsg->dwGaeaID )`
- [L2739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2739) **if_statement** `if ( !pCHAR )`
- [L2739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2739) **return_statement** `return FALSE;`
- [L2739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2739) **unary_expression** `!pCHAR`
- [L2742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2742) **call_expression** `GetByMapID ( pCHAR->m_sMapID )`
- [L2742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2742) **init_declarator** `* pLandMan = GetByMapID ( pCHAR->m_sMapID )`
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2743) **if_statement** `if( !pLandMan )`
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2743) **return_statement** `return FALSE;`
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2743) **unary_expression** `!pLandMan`
- [L2745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2745) **binary_expression** `pCrowData->m_emCrow == CROW_MATERIAL`
- [L2745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2745) **if_statement** `if ( pCrowData->m_emCrow == CROW_MATERIAL )`
- [L2746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2746) **call_expression** `pLandMan->DropMaterial ( sID, pNetMsg->wPosX, pNetMsg->wPosY )`
- [L2748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2748) **call_expression** `pLandMan->DropCrow ( sID, pNetMsg->wPosX, pNetMsg->wPosY )`
- [L2750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2750) **return_statement** `return TRUE;`


### GLGaeaServer::GMCtrolMobGenEx — [L2753–2798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2753-L2798)

`BOOL GLGaeaServer::GMCtrolMobGenEx ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_GM_MOB_GEN_EX_FLD *pNetMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2755) **binary_expression** `!m_bEmulator && dwClientID != m_dwAgentSlot`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2755) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2755) **if_statement** `if ( !m_bEmulator && dwClientID != m_dwAgentSlot )`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2755) **return_statement** `return FALSE;`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2755) **unary_expression** `!m_bEmulator`
- [L2757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2757) **init_declarator** `sMobID(pNetMsg->wMobMID,pNetMsg->wMobSID)`
- [L2758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2758) **call_expression** `GLCrowDataMan::GetInstance()`
- [L2758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2758) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( sMobID )`
- [L2758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2758) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( sMobID )`
- [L2759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2759) **if_statement** `if ( !pCrowData )`
- [L2759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2759) **return_statement** `return FALSE;`
- [L2759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2759) **unary_expression** `!pCrowData`
- [L2761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2761) **init_declarator** `sMapID(pNetMsg->wMapMID,pNetMsg->wMapSID)`
- [L2762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2762) **call_expression** `GetByMapID ( sMapID )`
- [L2762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2762) **init_declarator** `* pLandMan = GetByMapID ( sMapID )`
- [L2763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2763) **if_statement** `if ( !pLandMan )`
- [L2763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2763) **return_statement** `return FALSE;`
- [L2763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2763) **unary_expression** `!pLandMan`
- [L2765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2765) **init_declarator** `vBasePos(0,0,0)`
- [L2765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2765) **init_declarator** `vGenPos(0,0,0)`
- [L2766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2766) **call_expression** `pLandMan->GetMapAxisInfo ()`
- [L2766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2766) **init_declarator** `& MapAxisInfo = pLandMan->GetMapAxisInfo ()`
- [L2767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2767) **call_expression** `MapAxisInfo.MapPos2MiniPos ( pNetMsg->wPosX, pNetMsg->wPosY, vBasePos.x, vBasePos.z )`
- [L2768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2768) **assignment_expression** `vBasePos.x -= (float)pNetMsg->wRange*50`
- [L2768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2768) **binary_expression** `(float)pNetMsg->wRange*50`
- [L2768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2768) **cast_expression** `(float)pNetMsg->wRange`
- [L2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2769) **assignment_expression** `vBasePos.z -= (float)pNetMsg->wRange*50`
- [L2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2769) **binary_expression** `(float)pNetMsg->wRange*50`
- [L2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2769) **cast_expression** `(float)pNetMsg->wRange`
- [L2770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2770) **binary_expression** `pNetMsg->wRange*100`
- [L2770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2770) **init_declarator** `wRange = pNetMsg->wRange*100`
- [L2772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L2772) **binary_expression** `wRange < pNetMsg->wNum`
