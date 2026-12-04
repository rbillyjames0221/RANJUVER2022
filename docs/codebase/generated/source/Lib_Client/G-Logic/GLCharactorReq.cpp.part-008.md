# RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp — part 8

[Back to file index](GLCharactorReq.cpp.md)

- [L6130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6130) **assignment_expression** `NetMsgAns.bOK = bOK`
- [L6131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6131) **call_expression** `NETSEND(&NetMsgAns)`
- [L6133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6133) **return_statement** `return S_OK;`


### GLCharacter::ReqAllianceBattleArmisticeAns — [L6137–6145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6137-L6145)

`HRESULT GLCharacter::ReqAllianceBattleArmisticeAns( DWORD dwCLUBID, bool bOK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6140) **assignment_expression** `NetMsgAns.dwClubID = dwCLUBID`
- [L6141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6141) **assignment_expression** `NetMsgAns.bOK = bOK`
- [L6142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6142) **call_expression** `NETSEND(&NetMsgAns)`
- [L6144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6144) **return_statement** `return S_OK;`


### GLCharacter::ReqClubBattleSubmission — [L6149–6180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6149-L6180)

`HRESULT GLCharacter::ReqClubBattleSubmission ( DWORD dwCLUBID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6151) **binary_expression** `m_dwGuild==CLUB_NULL`
- [L6151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6151) **if_statement** `if ( m_dwGuild==CLUB_NULL )`
- [L6153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6153) **call_expression** `CInnerInterface::GetInstance()`
- [L6153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6153) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L6153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6153) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6154) **return_statement** `return S_FALSE;`
- [L6157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6157) **call_expression** `m_sCLUB.IsMaster(m_dwCharID)`
- [L6157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6157) **if_statement** `if ( !m_sCLUB.IsMaster(m_dwCharID) )`
- [L6157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6157) **unary_expression** `!m_sCLUB.IsMaster(m_dwCharID)`
- [L6159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6159) **call_expression** `CInnerInterface::GetInstance()`
- [L6159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6159) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L6159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6159) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6160) **return_statement** `return S_FALSE;`
- [L6163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6163) **call_expression** `m_sCLUB.IsBattle( dwCLUBID )`
- [L6163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6163) **if_statement** `if ( !m_sCLUB.IsBattle( dwCLUBID ) )`
- [L6163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6163) **unary_expression** `!m_sCLUB.IsBattle( dwCLUBID )`
- [L6165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6165) **call_expression** `CInnerInterface::GetInstance()`
- [L6165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6165) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L6165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6165) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6166) **return_statement** `return S_FALSE;`
- [L6169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6169) **call_expression** `m_sCLUB.IsBattleStop( dwCLUBID )`
- [L6169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6169) **if_statement** `if ( !m_sCLUB.IsBattleStop( dwCLUBID ) )`
- [L6169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6169) **unary_expression** `!m_sCLUB.IsBattleStop( dwCLUBID )`
- [L6171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6171) **call_expression** `CInnerInterface::GetInstance()`
- [L6171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6171) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L6171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6171) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6172) **return_statement** `return S_FALSE;`
- [L6176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6176) **assignment_expression** `NetMsg.dwClubID = dwCLUBID`
- [L6177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6177) **call_expression** `NETSEND(&NetMsg)`
- [L6179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6179) **return_statement** `return S_OK;`


### GLCharacter::ReqAllianceBattleSubmission — [L6183–6220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6183-L6220)

`HRESULT GLCharacter::ReqAllianceBattleSubmission ( DWORD dwCLUBID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6185) **binary_expression** `m_dwGuild==CLUB_NULL`
- [L6185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6185) **if_statement** `if ( m_dwGuild==CLUB_NULL )`
- [L6187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6187) **call_expression** `CInnerInterface::GetInstance()`
- [L6187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6187) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L6187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6187) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6188) **return_statement** `return S_FALSE;`
- [L6191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6191) **call_expression** `m_sCLUB.IsMaster(m_dwCharID)`
- [L6191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6191) **if_statement** `if ( !m_sCLUB.IsMaster(m_dwCharID) )`
- [L6191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6191) **unary_expression** `!m_sCLUB.IsMaster(m_dwCharID)`
- [L6193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6193) **call_expression** `CInnerInterface::GetInstance()`
- [L6193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6193) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L6193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6193) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6194) **return_statement** `return S_FALSE;`
- [L6197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6197) **binary_expression** `!m_sCLUB.IsAlliance() \|\| !m_sCLUB.IsChief()`
- [L6197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6197) **call_expression** `m_sCLUB.IsAlliance()`
- [L6197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6197) **call_expression** `m_sCLUB.IsChief()`
- [L6197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6197) **if_statement** `if ( !m_sCLUB.IsAlliance() \|\| !m_sCLUB.IsChief() )`
- [L6197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6197) **unary_expression** `!m_sCLUB.IsAlliance()`
- [L6197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6197) **unary_expression** `!m_sCLUB.IsChief()`
- [L6199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6199) **call_expression** `CInnerInterface::GetInstance()`
- [L6199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6199) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L6199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6199) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6200) **return_statement** `return S_FALSE;`
- [L6203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6203) **call_expression** `m_sCLUB.IsBattleAlliance( dwCLUBID )`
- [L6203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6203) **if_statement** `if ( !m_sCLUB.IsBattleAlliance( dwCLUBID ) )`
- [L6203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6203) **unary_expression** `!m_sCLUB.IsBattleAlliance( dwCLUBID )`
- [L6205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6205) **call_expression** `CInnerInterface::GetInstance()`
- [L6205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6205) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L6205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6205) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6206) **return_statement** `return S_FALSE;`
- [L6209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6209) **call_expression** `m_sCLUB.IsBattleStop( dwCLUBID )`
- [L6209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6209) **if_statement** `if ( !m_sCLUB.IsBattleStop( dwCLUBID ) )`
- [L6209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6209) **unary_expression** `!m_sCLUB.IsBattleStop( dwCLUBID )`
- [L6211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6211) **call_expression** `CInnerInterface::GetInstance()`
- [L6211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6211) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L6211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6211) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6212) **return_statement** `return S_FALSE;`
- [L6216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6216) **assignment_expression** `NetMsg.dwClubID = dwCLUBID`
- [L6217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6217) **call_expression** `NETSEND(&NetMsg)`
- [L6219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6219) **return_statement** `return S_OK;`


### GLCharacter::IsKEEP_CLUB_STORAGE — [L6222–6232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6222-L6232)

`bool GLCharacter::IsKEEP_CLUB_STORAGE ( DWORD dwCHANNEL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6224) **binary_expression** `m_sCLUB.m_dwID==CLUB_NULL`
- [L6224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6224) **if_statement** `if ( m_sCLUB.m_dwID==CLUB_NULL )`
- [L6224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6224) **return_statement** `return false;`
- [L6225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6225) **binary_expression** `m_sCLUB.m_dwMasterID!=m_dwCharID`
- [L6225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6225) **if_statement** `if ( m_sCLUB.m_dwMasterID!=m_dwCharID )`
- [L6225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6225) **return_statement** `return false;`
- [L6227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6227) **if_statement** `if ( !m_sCLUB.m_bVALID_STORAGE )`
- [L6227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6227) **return_statement** `return false;`
- [L6227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6227) **unary_expression** `!m_sCLUB.m_bVALID_STORAGE`
- [L6229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6229) **binary_expression** `m_sCLUB.m_dwRank < dwCHANNEL`
- [L6229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6229) **if_statement** `if ( m_sCLUB.m_dwRank < dwCHANNEL )`
- [L6229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6229) **return_statement** `return false;`
- [L6231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6231) **return_statement** `return true;`


### GLCharacter::ReqGetClubStorage — [L6235–6257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6235-L6257)

`HRESULT GLCharacter::ReqGetClubStorage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6237) **call_expression** `IsValidBody()`
- [L6237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6237) **if_statement** `if ( !IsValidBody() )`
- [L6237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6237) **return_statement** `return S_FALSE;`
- [L6237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6237) **unary_expression** `!IsValidBody()`
- [L6238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6238) **binary_expression** `m_sCLUB.m_dwID==CLUB_NULL`
- [L6238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6238) **if_statement** `if ( m_sCLUB.m_dwID==CLUB_NULL )`
- [L6238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6238) **return_statement** `return S_FALSE;`
- [L6239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6239) **binary_expression** `m_sCLUB.m_dwMasterID!=m_dwCharID`
- [L6239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6239) **if_statement** `if ( m_sCLUB.m_dwMasterID!=m_dwCharID )`
- [L6239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6239) **return_statement** `return S_FALSE;`
- [L6242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6242) **if_statement** `if ( !m_sCLUB.m_bVALID_STORAGE )`
- [L6242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6242) **unary_expression** `!m_sCLUB.m_bVALID_STORAGE`
- [L6247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6247) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L6253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6253) **call_expression** `NETSENDTOFIELD ( &NetMsgReNew )`
- [L6256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6256) **return_statement** `return S_OK;`


### GLCharacter::ReqClubStorageTo — [L6260–6334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6260-L6334)

`HRESULT GLCharacter::ReqClubStorageTo ( DWORD dwChannel, WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6262) **binary_expression** `MAX_CLUBSTORAGE>dwChannel`
- [L6262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6262) **call_expression** `GASSERT(MAX_CLUBSTORAGE>dwChannel)`
- [L6263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6263) **binary_expression** `MAX_CLUBSTORAGE<=dwChannel`
- [L6263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6263) **if_statement** `if ( MAX_CLUBSTORAGE<=dwChannel )`
- [L6263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6263) **return_statement** `return false;`
- [L6265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6265) **call_expression** `IsValidBody()`
- [L6265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6265) **if_statement** `if ( !IsValidBody() )`
- [L6265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6265) **return_statement** `return S_FALSE;`
- [L6265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6265) **unary_expression** `!IsValidBody()`
- [L6266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6266) **call_expression** `ValidWindowOpen()`
- [L6266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6266) **if_statement** `if ( ValidWindowOpen() )`
- [L6266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6266) **return_statement** `return S_FALSE;`
- [L6268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6268) **call_expression** `IsKEEP_CLUB_STORAGE(dwChannel)`
- [L6268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6268) **if_statement** `if ( !IsKEEP_CLUB_STORAGE(dwChannel) )`
- [L6268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6268) **return_statement** `return S_FALSE;`
- [L6268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6268) **unary_expression** `!IsKEEP_CLUB_STORAGE(dwChannel)`
- [L6271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6271) **call_expression** `VALID_HOLD_ITEM ()`
- [L6271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6271) **if_statement** `if ( VALID_HOLD_ITEM () )`
- [L6273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6273) **call_expression** `GET_HOLD_ITEM()`
- [L6273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6273) **call_expression** `GLItemMan::GetInstance()`
- [L6273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6273) **call_expression** `GLItemMan::GetInstance().GetItem ( GET_HOLD_ITEM().sNativeID )`
- [L6273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6273) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( GET_HOLD_ITEM().sNativeID )`
- [L6274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6274) **if_statement** `if ( !pITEM )`
- [L6274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6274) **return_statement** `return S_FALSE;`
- [L6274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6274) **unary_expression** `!pITEM`
- [L6278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6278) **binary_expression** `!pITEM->sBasicOp.IsEXCHANGE() && pITEM->sBasicOp.emItemType != ITEM_WRAPPER_BOX`
- [L6278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6278) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_WRAPPER_BOX`
- [L6278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6278) **call_expression** `pITEM->sBasicOp.IsEXCHANGE()`
- [L6278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6278) **if_statement** `if ( !pITEM->sBasicOp.IsEXCHANGE() && pITEM->sBasicOp.emItemType != ITEM_WRAPPER_BOX )`
- [L6278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6278) **return_statement** `return S_FALSE;`
- [L6278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6278) **unary_expression** `!pITEM->sBasicOp.IsEXCHANGE()`
- [L6279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6279) **call_expression** `GET_HOLD_ITEM()`
- [L6279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6279) **call_expression** `GET_HOLD_ITEM().IsGM_GENITEM()`
- [L6279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6279) **if_statement** `if ( GET_HOLD_ITEM().IsGM_GENITEM() )`
- [L6280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6280) **call_expression** `CInnerInterface::GetInstance()`
- [L6280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6280) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::YELLOW, "<string>" )`
- [L6281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6281) **return_statement** `return S_FALSE;`
- [L6285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6285) **call_expression** `m_sCLUB.m_cStorage[dwChannel].FindPosItem ( wPosX, wPosY )`
- [L6285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6285) **init_declarator** `* pInvenItem = m_sCLUB.m_cStorage[dwChannel].FindPosItem ( wPosX, wPosY )`
- [L6286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6286) **binary_expression** `!VALID_HOLD_ITEM () && !pInvenItem`
- [L6286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6286) **call_expression** `VALID_HOLD_ITEM ()`
- [L6286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6286) **if_statement** `if ( !VALID_HOLD_ITEM () && !pInvenItem )`
- [L6286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6286) **return_statement** `return E_FAIL;`
- [L6286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6286) **unary_expression** `!VALID_HOLD_ITEM ()`
- [L6286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6286) **unary_expression** `!pInvenItem`
- [L6288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6288) **binary_expression** `VALID_HOLD_ITEM () && pInvenItem`
- [L6288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6288) **call_expression** `VALID_HOLD_ITEM ()`
- [L6288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6288) **if_statement** `if ( VALID_HOLD_ITEM () && pInvenItem )`
- [L6291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6291) **call_expression** `GET_HOLD_ITEM()`
- [L6291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6291) **if_statement** `if ( GET_HOLD_ITEM().bVietnamGainItem )`
- [L6291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6291) **return_statement** `return E_FAIL;`
- [L6294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6294) **assignment_expression** `NetMsg.dwChannel = dwChannel`
- [L6295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6295) **assignment_expression** `NetMsg.wPosX = pInvenItem->wPosX`
- [L6296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6296) **assignment_expression** `NetMsg.wPosY = pInvenItem->wPosY`
- [L6297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6297) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L6299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6299) **if_statement** `if ( pInvenItem )`
- [L6302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6302) **assignment_expression** `NetMsg.dwChannel = dwChannel`
- [L6303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6303) **assignment_expression** `NetMsg.wPosX = pInvenItem->wPosX`
- [L6304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6304) **assignment_expression** `NetMsg.wPosY = pInvenItem->wPosY`
- [L6305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6305) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L6307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6307) **call_expression** `VALID_HOLD_ITEM ()`
- [L6307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6307) **if_statement** `if ( VALID_HOLD_ITEM () )`
- [L6310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6310) **call_expression** `GET_HOLD_ITEM()`
- [L6310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6310) **if_statement** `if ( GET_HOLD_ITEM().bVietnamGainItem )`
- [L6310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6310) **return_statement** `return E_FAIL;`
- [L6315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6315) **call_expression** `GET_HOLD_ITEM()`
- [L6315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6315) **call_expression** `GLItemMan::GetInstance()`
- [L6315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6315) **call_expression** `GLItemMan::GetInstance().GetItem ( GET_HOLD_ITEM().sNativeID )`
- [L6315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6315) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( GET_HOLD_ITEM().sNativeID )`
- [L6316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6316) **binary_expression** `pItem&&"<string>"`
- [L6316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6316) **call_expression** `GASSERT(pItem&&"<string>")`
- [L6318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6318) **call_expression** `m_sCLUB.m_cStorage[dwChannel].IsInsertable ( pItem->sBasicOp.wInvenSizeX, pItem->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L6318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6318) **init_declarator** `bOk = m_sCLUB.m_cStorage[dwChannel].IsInsertable ( pItem->sBasicOp.wInvenSizeX, pItem->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L6319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6319) **if_statement** `if ( !bOk )`
- [L6319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6319) **unary_expression** `!bOk`
- [L6322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6322) **return_statement** `return E_FAIL;`
- [L6326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6326) **assignment_expression** `NetMsg.dwChannel = dwChannel`
- [L6327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6327) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L6328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6328) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L6330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6330) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L6333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6333) **return_statement** `return S_OK;`


### GLCharacter::IsClubStorageSplitItem — [L6336–6359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6336-L6359)

`bool GLCharacter::IsClubStorageSplitItem ( DWORD dwChannel, WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6338) **binary_expression** `MAX_CLUBSTORAGE>dwChannel`
- [L6338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6338) **call_expression** `GASSERT(MAX_CLUBSTORAGE>dwChannel)`
- [L6339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6339) **binary_expression** `MAX_CLUBSTORAGE<=dwChannel`
- [L6339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6339) **if_statement** `if ( MAX_CLUBSTORAGE<=dwChannel )`
- [L6339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6339) **return_statement** `return false;`
- [L6341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6341) **call_expression** `IsValidBody()`
- [L6341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6341) **if_statement** `if ( !IsValidBody() )`
- [L6341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6341) **return_statement** `return false;`
- [L6341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6341) **unary_expression** `!IsValidBody()`
- [L6342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6342) **call_expression** `ValidWindowOpen()`
- [L6342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6342) **if_statement** `if ( ValidWindowOpen() )`
- [L6342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6342) **return_statement** `return false;`
- [L6344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6344) **call_expression** `IsKEEP_CLUB_STORAGE(dwChannel)`
- [L6344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6344) **if_statement** `if ( !IsKEEP_CLUB_STORAGE(dwChannel) )`
- [L6344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6344) **return_statement** `return false;`
- [L6344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6344) **unary_expression** `!IsKEEP_CLUB_STORAGE(dwChannel)`
- [L6346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6346) **call_expression** `m_sCLUB.m_cStorage[dwChannel].FindPosItem ( wPosX, wPosY )`
- [L6346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6346) **init_declarator** `* pInvenItem = m_sCLUB.m_cStorage[dwChannel].FindPosItem ( wPosX, wPosY )`
- [L6347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6347) **if_statement** `if ( !pInvenItem )`
- [L6347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6347) **return_statement** `return false;`
- [L6347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6347) **unary_expression** `!pInvenItem`
- [L6350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6350) **call_expression** `GLItemMan::GetInstance()`
- [L6350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6350) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L6350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6350) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L6351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6351) **binary_expression** `pItem&&"<string>"`
- [L6351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6351) **call_expression** `GASSERT(pItem&&"<string>")`
- [L6353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6353) **init_declarator** `bSPLIT(false)`
- [L6354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6354) **assignment_expression** `bSPLIT = ( pItem->ISPILE() )`
- [L6354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6354) **call_expression** `pItem->ISPILE()`
- [L6355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6355) **if_statement** `if ( !bSPLIT )`
- [L6355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6355) **return_statement** `return false;`
- [L6355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6355) **unary_expression** `!bSPLIT`
- [L6356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6356) **assignment_expression** `bSPLIT = ( pInvenItem->sItemCustom.wTurnNum>1 )`
- [L6356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6356) **binary_expression** `pInvenItem->sItemCustom.wTurnNum>1`
- [L6358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6358) **return_statement** `return bSPLIT;`


### GLCharacter::ReqClubStorageSplit — [L6362–6383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6362-L6383)

`HRESULT GLCharacter::ReqClubStorageSplit ( DWORD dwChannel, WORD wPosX, WORD wPosY, WORD wSplitNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6364) **call_expression** `IsClubStorageSplitItem(dwChannel,wPosX,wPosY)`
- [L6364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6364) **if_statement** `if ( !IsClubStorageSplitItem(dwChannel,wPosX,wPosY) )`
- [L6364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6364) **return_statement** `return E_FAIL;`
- [L6364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6364) **unary_expression** `!IsClubStorageSplitItem(dwChannel,wPosX,wPosY)`
- [L6366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6366) **call_expression** `m_sCLUB.m_cStorage[dwChannel].FindPosItem ( wPosX, wPosY )`
- [L6366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6366) **init_declarator** `* pInvenItem = m_sCLUB.m_cStorage[dwChannel].FindPosItem ( wPosX, wPosY )`
- [L6367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6367) **if_statement** `if ( !pInvenItem )`
- [L6367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6367) **return_statement** `return false;`
- [L6367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6367) **unary_expression** `!pInvenItem`
- [L6369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6369) **binary_expression** `pInvenItem->sItemCustom.wTurnNum <= wSplitNum`
- [L6369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6369) **if_statement** `if ( pInvenItem->sItemCustom.wTurnNum <= wSplitNum )`
- [L6371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6371) **return_statement** `return E_FAIL;`
- [L6376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6376) **assignment_expression** `NetMsg.dwChannel = dwChannel`
- [L6377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6377) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L6378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6378) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L6379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6379) **assignment_expression** `NetMsg.wSplit = wSplitNum`
- [L6380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6380) **call_expression** `NETSENDTOFIELD(&NetMsg)`
- [L6382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6382) **return_statement** `return S_OK;`


### GLCharacter::ReqClubStorageSaveMoney — [L6386–6403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6386-L6403)

`HRESULT GLCharacter::ReqClubStorageSaveMoney ( LONGLONG lnMoney )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6388) **binary_expression** `m_sCLUB.m_dwID==CLUB_NULL`
- [L6388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6388) **if_statement** `if( m_sCLUB.m_dwID==CLUB_NULL )`
- [L6388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6388) **return_statement** `return E_FAIL;`
- [L6389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6389) **binary_expression** `m_sCLUB.m_dwMasterID!=m_dwCharID`
- [L6389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6389) **if_statement** `if( m_sCLUB.m_dwMasterID!=m_dwCharID )`
- [L6389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6389) **return_statement** `return E_FAIL;`
- [L6390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6390) **if_statement** `if( !m_sCLUB.m_bVALID_STORAGE )`
- [L6390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6390) **return_statement** `return E_FAIL;`
- [L6390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6390) **unary_expression** `!m_sCLUB.m_bVALID_STORAGE`
- [L6395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6395) **binary_expression** `m_lnMoney < lnMoney`
- [L6395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6395) **if_statement** `if ( m_lnMoney < lnMoney )`
- [L6395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6395) **return_statement** `return E_FAIL;`
- [L6396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6396) **call_expression** `ValidWindowOpen()`
- [L6396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6396) **if_statement** `if ( ValidWindowOpen() )`
- [L6396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6396) **return_statement** `return E_FAIL;`
- [L6399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6399) **assignment_expression** `NetMsg.lnMoney = lnMoney`
- [L6400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6400) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L6402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6402) **return_statement** `return S_OK;`


### GLCharacter::ReqClubStorageDrawMoney — [L6406–6424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6406-L6424)

`HRESULT GLCharacter::ReqClubStorageDrawMoney ( LONGLONG lnMoney )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6408) **binary_expression** `m_sCLUB.m_dwID==CLUB_NULL`
- [L6408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6408) **if_statement** `if ( m_sCLUB.m_dwID==CLUB_NULL )`
- [L6408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6408) **return_statement** `return E_FAIL;`
- [L6409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6409) **binary_expression** `m_sCLUB.m_dwMasterID!=m_dwCharID`
- [L6409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6409) **if_statement** `if ( m_sCLUB.m_dwMasterID!=m_dwCharID )`
- [L6409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6409) **return_statement** `return E_FAIL;`
- [L6411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6411) **if_statement** `if ( !m_sCLUB.m_bVALID_STORAGE )`
- [L6411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6411) **return_statement** `return E_FAIL;`
- [L6411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6411) **unary_expression** `!m_sCLUB.m_bVALID_STORAGE`
- [L6416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6416) **binary_expression** `m_sCLUB.m_lnStorageMoney < lnMoney`
- [L6416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6416) **if_statement** `if ( m_sCLUB.m_lnStorageMoney < lnMoney )`
- [L6416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6416) **return_statement** `return E_FAIL;`
- [L6417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6417) **call_expression** `ValidWindowOpen()`
- [L6417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6417) **if_statement** `if ( ValidWindowOpen() )`
- [L6417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6417) **return_statement** `return E_FAIL;`
- [L6420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6420) **assignment_expression** `NetMsg.lnMoney = lnMoney`
- [L6421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6421) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L6423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6423) **return_statement** `return S_OK;`


### GLCharacter::ReqGarbageOpen — [L6426–6432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6426-L6432)

`HRESULT GLCharacter::ReqGarbageOpen()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6428) **call_expression** `InitGarbageData()`
- [L6429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6429) **call_expression** `OpenGarbage()`
- [L6431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6431) **return_statement** `return S_OK;`


### GLCharacter::ReqGarbageMoveItem — [L6434–6463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6434-L6463)

`HRESULT GLCharacter::ReqGarbageMoveItem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6436) **call_expression** `m_sPreInventoryItem.VALID()`
- [L6436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6436) **if_statement** `if( m_sPreInventoryItem.VALID() )`
- [L6439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6439) **call_expression** `GET_PREHOLD_ITEM()`
- [L6439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6439) **init_declarator** `sPreItem = GET_PREHOLD_ITEM()`
- [L6440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6440) **call_expression** `GLItemMan::GetInstance()`
- [L6440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6440) **call_expression** `GLItemMan::GetInstance().GetItem( sPreItem.sNativeID )`
- [L6440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6440) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( sPreItem.sNativeID )`
- [L6443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6443) **binary_expression** `pItem->sBasicOp.emItemType == ITEM_PET_CARD`
- [L6443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6443) **if_statement** `if ( pItem->sBasicOp.emItemType == ITEM_PET_CARD )`
- [L6445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6445) **call_expression** `GLGaeaClient::GetInstance()`
- [L6445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6445) **call_expression** `GLGaeaClient::GetInstance().GetPetClient ()`
- [L6445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6445) **init_declarator** `* pMyPet = GLGaeaClient::GetInstance().GetPetClient ()`
- [L6446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6446) **binary_expression** `pMyPet && pMyPet->IsVALID ()`
- [L6446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6446) **binary_expression** `pMyPet && pMyPet->IsVALID () && sPreItem.dwPetID == pMyPet->m_dwPetID`
- [L6446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6446) **binary_expression** `sPreItem.dwPetID == pMyPet->m_dwPetID`
- [L6446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6446) **call_expression** `pMyPet->IsVALID ()`
- [L6446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6446) **if_statement** `if ( pMyPet && pMyPet->IsVALID () && sPreItem.dwPetID == pMyPet->m_dwPetID )`
- [L6448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6448) **call_expression** `m_sPreInventoryItem.RESET()`
- [L6449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6449) **return_statement** `return E_FAIL;`
- [L6454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6454) **binary_expression** `pItem && pItem->sBasicOp.IsGarbage()`
- [L6454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6454) **call_expression** `pItem->sBasicOp.IsGarbage()`
- [L6454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6454) **if_statement** `if( pItem && pItem->sBasicOp.IsGarbage() )`
- [L6456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6456) **call_expression** `m_sGarbageItem.SET( m_sPreInventoryItem.wPosX, m_sPreInventoryItem.wPosY )`
- [L6459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6459) **call_expression** `m_sPreInventoryItem.RESET()`
- [L6462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6462) **return_statement** `return S_OK;`


### GLCharacter::ReqGarbageResult — [L6465–6479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6465-L6479)

`HRESULT GLCharacter::ReqGarbageResult()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6468) **call_expression** `m_sGarbageItem.VALID()`
- [L6468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6468) **if_statement** `if( !m_sGarbageItem.VALID() )`
- [L6468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6468) **unary_expression** `!m_sGarbageItem.VALID()`
- [L6469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6469) **return_statement** `return S_FALSE;`
- [L6473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6473) **assignment_expression** `NetMsg.wPosX = m_sGarbageItem.wPosX`
- [L6474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6474) **assignment_expression** `NetMsg.wPosY = m_sGarbageItem.wPosY`
- [L6476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6476) **call_expression** `NETSENDTOFIELD( &NetMsg )`
- [L6478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6478) **return_statement** `return S_OK;`


### GLCharacter::ReqGarbageClose — [L6481–6487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6481-L6487)

`HRESULT GLCharacter::ReqGarbageClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6483) **call_expression** `InitGarbageData()`
- [L6484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6484) **call_expression** `CloseGarbage()`
- [L6486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6486) **return_statement** `return S_OK;`


### GLCharacter::GET_GARBAGE_ITEM — [L6489–6504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6489-L6504)

`const SITEMCUSTOM& GLCharacter::GET_GARBAGE_ITEM() // ITEMREBUILD_MARK`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6492) **assignment_expression** `sItemCustom.sNativeID = NATIVEID_NULL()`
- [L6492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6492) **call_expression** `NATIVEID_NULL()`
- [L6494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6494) **call_expression** `m_sGarbageItem.VALID()`
- [L6494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6494) **if_statement** `if( !m_sGarbageItem.VALID() )`
- [L6494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6494) **unary_expression** `!m_sGarbageItem.VALID()`
- [L6495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6495) **return_statement** `return sItemCustom;`
- [L6497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6497) **call_expression** `m_cInventory.GetItem( m_sGarbageItem.wPosX, m_sGarbageItem.wPosY )`
- [L6497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6497) **init_declarator** `* pResistItem = m_cInventory.GetItem( m_sGarbageItem.wPosX, m_sGarbageItem.wPosY )`
- [L6498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6498) **if_statement** `if( !pResistItem )`
- [L6498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6498) **unary_expression** `!pResistItem`
- [L6499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6499) **return_statement** `return sItemCustom;`
- [L6501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6501) **assignment_expression** `sItemCustom = pResistItem->sItemCustom`
- [L6503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6503) **return_statement** `return sItemCustom;`


### GLCharacter::InitGarbageData — [L6506–6510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6506-L6510)

`VOID GLCharacter::InitGarbageData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6508) **call_expression** `m_sGarbageItem.RESET()`
- [L6509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6509) **call_expression** `m_sPreInventoryItem.RESET()`


### GLCharacter::ReqRebuildOpen — [L6512–6524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6512-L6524)

`HRESULT GLCharacter::ReqRebuildOpen() // ITEMREBUILD_MARK`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6514) **call_expression** `InitRebuildData()`
- [L6515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6515) **call_expression** `OpenRebuild()`
- [L6519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6519) **assignment_expression** `NetMsg.emResult = EMREBUILD_RESULT_OPEN`
- [L6521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6521) **call_expression** `NETSENDTOFIELD( &NetMsg )`
- [L6523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6523) **return_statement** `return S_OK;`


### GLCharacter::ReqRebuildMoveItem — [L6526–6550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6526-L6550)

`HRESULT GLCharacter::ReqRebuildMoveItem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6530) **call_expression** `m_sPreInventoryItem.VALID()`
- [L6530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6530) **if_statement** `if( m_sPreInventoryItem.VALID() )`
- [L6533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6533) **call_expression** `GET_PREHOLD_ITEM()`
- [L6533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6533) **init_declarator** `sPreItem = GET_PREHOLD_ITEM()`
- [L6534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6534) **call_expression** `GLItemMan::GetInstance()`
- [L6534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6534) **call_expression** `GLItemMan::GetInstance().GetItem( sPreItem.sNativeID )`
- [L6534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6534) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( sPreItem.sNativeID )`
- [L6535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6535) **binary_expression** `pItem && pItem->sBasicOp.emItemType == ITEM_SUIT`
- [L6535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6535) **binary_expression** `pItem->sBasicOp.emItemType == ITEM_SUIT`
- [L6535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6535) **if_statement** `if( pItem && pItem->sBasicOp.emItemType == ITEM_SUIT )`
- [L6538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6538) **binary_expression** `strlen( pItem->sRandomOpt.szNAME ) > 3`
- [L6538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6538) **call_expression** `strlen( pItem->sRandomOpt.szNAME )`
- [L6538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6538) **if_statement** `if( strlen( pItem->sRandomOpt.szNAME ) > 3 )`
- [L6540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6540) **assignment_expression** `NetMsg.wPosX = m_sPreInventoryItem.wPosX`
- [L6541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6541) **assignment_expression** `NetMsg.wPosY = m_sPreInventoryItem.wPosY`
- [L6544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6544) **call_expression** `m_sPreInventoryItem.RESET()`
- [L6547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6547) **call_expression** `NETSENDTOFIELD( &NetMsg )`
- [L6549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6549) **return_statement** `return S_OK;`


### GLCharacter::ReqRebuildInputMoney — [L6552–6562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6552-L6562)

`HRESULT GLCharacter::ReqRebuildInputMoney( LONGLONG i64InputMoney )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6556) **assignment_expression** `NetMsg.i64InputMoney = (LONGLONG)max( 0, i64InputMoney )`
- [L6556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6556) **call_expression** `max( 0, i64InputMoney )`
- [L6556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6556) **cast_expression** `(LONGLONG)max( 0, i64InputMoney )`
- [L6557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6557) **assignment_expression** `NetMsg.i64InputMoney = (LONGLONG)min( NetMsg.i64InputMoney, m_lnMoney )`
- [L6557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6557) **call_expression** `min( NetMsg.i64InputMoney, m_lnMoney )`
- [L6557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6557) **cast_expression** `(LONGLONG)min( NetMsg.i64InputMoney, m_lnMoney )`
- [L6559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6559) **call_expression** `NETSENDTOFIELD( &NetMsg )`
- [L6561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6561) **return_statement** `return S_OK;`


### GLCharacter::ReqRebuildResult — [L6564–6584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6564-L6584)

`HRESULT GLCharacter::ReqRebuildResult( SITEMSEALDATA pData1, SITEMSEALDATA pData2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6566) **call_expression** `m_sRebuildItem.VALID()`
- [L6566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6566) **if_statement** `if( !m_sRebuildItem.VALID() )`
- [L6566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6566) **unary_expression** `!m_sRebuildItem.VALID()`
- [L6567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6567) **return_statement** `return S_FALSE;`
- [L6569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6569) **binary_expression** `m_i64RebuildInput != m_i64RebuildCost`
- [L6569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6569) **binary_expression** `m_i64RebuildInput != m_i64RebuildCost \|\| m_lnMoney < m_i64RebuildCost`
- [L6569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6569) **binary_expression** `m_lnMoney < m_i64RebuildCost`
- [L6569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6569) **if_statement** `if( m_i64RebuildInput != m_i64RebuildCost \|\| m_lnMoney < m_i64RebuildCost )`
- [L6571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6571) **call_expression** `CInnerInterface::GetInstance()`
- [L6571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6571) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT( "<string>" ) )`
- [L6571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6571) **call_expression** `ID2GAMEINTEXT( "<string>" )`
- [L6572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6572) **return_statement** `return E_FAIL;`
- [L6576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6576) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L6577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6577) **assignment_expression** `NetMsg.Data1 = pData1`
- [L6578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6578) **assignment_expression** `NetMsg.Data2 = pData2`
- [L6579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6579) **assignment_expression** `NetMsg.emResult = EMREBUILD_RESULT_SUCCESS`
- [L6581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6581) **call_expression** `NETSENDTOFIELD( &NetMsg )`
- [L6583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6583) **return_statement** `return S_OK;`


### GLCharacter::ReqRebuildMoveSeal — [L6586–6618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6586-L6618)

`HRESULT GLCharacter::ReqRebuildMoveSeal()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6588) **call_expression** `IsValidBody()`
- [L6588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6588) **if_statement** `if ( !IsValidBody() )`
- [L6588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6588) **return_statement** `return E_FAIL;`
- [L6588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6588) **unary_expression** `!IsValidBody()`
- [L6591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6591) **call_expression** `m_sRebuildSeal.RESET()`
- [L6592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6592) **assignment_expression** `m_wSealType = 0`
- [L6594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6594) **call_expression** `m_sPreInventoryItem.VALID()`
- [L6594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6594) **if_statement** `if( m_sPreInventoryItem.VALID() )`
- [L6596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6596) **call_expression** `GET_REBUILD_ITEM()`
- [L6596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6596) **init_declarator** `sCustom = GET_REBUILD_ITEM()`
- [L6597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6597) **call_expression** `sCustom.sNativeID.IsValidNativeID()`
- [L6597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6597) **if_statement** `if ( !sCustom.sNativeID.IsValidNativeID() )`
- [L6597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6597) **unary_expression** `!sCustom.sNativeID.IsValidNativeID()`
- [L6599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6599) **call_expression** `CInnerInterface::GetInstance()`
- [L6599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6599) **call_expression** `CInnerInterface::GetInstance().PrintConsoleText( "<string>" )`
- [L6600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6600) **call_expression** `m_sPreInventoryItem.RESET()`
- [L6601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6601) **return_statement** `return E_FAIL;`
- [L6604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6604) **call_expression** `GET_PREHOLD_ITEM()`
- [L6604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6604) **init_declarator** `sPreItem = GET_PREHOLD_ITEM()`
- [L6605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6605) **call_expression** `GLItemMan::GetInstance()`
- [L6605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6605) **call_expression** `GLItemMan::GetInstance().GetItem( sPreItem.sNativeID )`
- [L6605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6605) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( sPreItem.sNativeID )`
- [L6606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6606) **binary_expression** `pItem && pItem->sBasicOp.emItemType == ITEM_SEALED_CARD`
- [L6606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6606) **binary_expression** `pItem->sBasicOp.emItemType == ITEM_SEALED_CARD`
- [L6606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6606) **if_statement** `if( pItem && pItem->sBasicOp.emItemType == ITEM_SEALED_CARD )`
- [L6608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6608) **assignment_expression** `NetMsg.wPosX = m_sPreInventoryItem.wPosX`
- [L6609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6609) **assignment_expression** `NetMsg.wPosY = m_sPreInventoryItem.wPosY`
- [L6610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6610) **assignment_expression** `m_wSealType = pItem->sSuitOp.wReModelNum`
- [L6612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6612) **call_expression** `m_sPreInventoryItem.RESET()`
- [L6615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6615) **call_expression** `NETSENDTOFIELD( &NetMsg )`
- [L6617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6617) **return_statement** `return S_OK;`


### GLCharacter::ReqRebuildClose — [L6620–6634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6620-L6634)

`HRESULT GLCharacter::ReqRebuildClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6622) **call_expression** `InitRebuildData()`
- [L6625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6625) **call_expression** `CloseRebuild()`
- [L6629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6629) **assignment_expression** `NetMsg.emResult = EMREBUILD_RESULT_CLOSE`
- [L6631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6631) **call_expression** `NETSENDTOFIELD( &NetMsg )`
- [L6633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6633) **return_statement** `return S_OK;`


### GLCharacter::ReqUsePetCard — [L6636–6700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6636-L6700)

`HRESULT GLCharacter::ReqUsePetCard ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6638) **call_expression** `IsValidBody()`
- [L6638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6638) **if_statement** `if ( !IsValidBody() )`
- [L6638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6638) **return_statement** `return E_FAIL;`
- [L6638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6638) **unary_expression** `!IsValidBody()`
- [L6641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6641) **call_expression** `m_sCONFTING.IsCONFRONTING()`
- [L6641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6641) **if_statement** `if ( m_sCONFTING.IsCONFRONTING() )`
- [L6641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6641) **return_statement** `return E_FAIL;`
- [L6644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6644) **binary_expression** `m_fPetUseDelay < PET_USE_DELAY`
- [L6644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6644) **if_statement** `if ( m_fPetUseDelay < PET_USE_DELAY )`
- [L6646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6646) **call_expression** `CInnerInterface::GetInstance()`
- [L6646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6646) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L6646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6646) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6647) **return_statement** `return E_FAIL;`
- [L6650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6650) **call_expression** `GLGaeaClient::GetInstance()`
- [L6650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6650) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap ()`
- [L6650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6650) **init_declarator** `pLandManClient = GLGaeaClient::GetInstance().GetActiveMap ()`
- [L6651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6651) **if_statement** `if ( !pLandManClient )`
- [L6651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6651) **return_statement** `return E_FAIL;`
- [L6651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6651) **unary_expression** `!pLandManClient`
- [L6653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6653) **call_expression** `GLGaeaClient::GetInstance()`
- [L6653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6653) **call_expression** `GLGaeaClient::GetInstance().GetMapList ()`
- [L6653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6653) **init_declarator** `MapsList = GLGaeaClient::GetInstance().GetMapList ()`
- [L6654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6654) **call_expression** `MapsList.find ( pLandManClient->GetMapID ().dwID )`
- [L6654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6654) **call_expression** `pLandManClient->GetMapID ()`
- [L6654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6654) **init_declarator** `iter = MapsList.find ( pLandManClient->GetMapID ().dwID )`
- [L6655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6655) **binary_expression** `iter==MapsList.end()`
- [L6655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6655) **call_expression** `MapsList.end()`
- [L6655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6655) **if_statement** `if ( iter==MapsList.end() )`
- [L6655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6655) **return_statement** `return E_FAIL;`
- [L6657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6657) **init_declarator** `*pMapNode = &(*iter).second`
- [L6660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6660) **if_statement** `if ( !pMapNode->bPetActivity )`
- [L6660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6660) **unary_expression** `!pMapNode->bPetActivity`
- [L6662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6662) **call_expression** `CInnerInterface::GetInstance()`
- [L6662–6663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6662-L6663) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L6663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6663) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6664) **return_statement** `return E_FAIL;`
- [L6667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6667) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L6667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6667) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L6668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6668) **if_statement** `if ( !pInvenItem )`
- [L6668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6668) **unary_expression** `!pInvenItem`
- [L6671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6671) **return_statement** `return E_FAIL;`
- [L6674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6674) **call_expression** `GLItemMan::GetInstance()`
- [L6674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6674) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L6674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6674) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L6675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6675) **if_statement** `if ( !pItem )`
- [L6675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6675) **unary_expression** `!pItem`
- [L6678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6678) **return_statement** `return E_FAIL;`
- [L6681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6681) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_PET_CARD`
- [L6681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6681) **if_statement** `if ( pItem->sBasicOp.emItemType != ITEM_PET_CARD )`
- [L6684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6684) **return_statement** `return E_FAIL;`
- [L6687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6687) **assignment_expression** `m_llPetCardGenNum = pInvenItem->sItemCustom.lnGenNum`
- [L6688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6688) **assignment_expression** `m_sPetCardNativeID = pInvenItem->sItemCustom.sNativeID`
- [L6689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6689) **assignment_expression** `m_cPetCardGenType = pInvenItem->sItemCustom.cGenType`
- [L6692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6692) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L6693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6693) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L6694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6694) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L6697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6697) **assignment_expression** `m_fPetUseDelay = 0.0f`
- [L6699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6699) **return_statement** `return S_OK;`


### GLCharacter::ReqReGenPet — [L6702–6726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6702-L6726)

`HRESULT GLCharacter::ReqReGenPet ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6704) **call_expression** `IsValidBody()`
- [L6704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6704) **if_statement** `if ( !IsValidBody() )`
- [L6704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6704) **return_statement** `return E_FAIL;`
- [L6704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6704) **unary_expression** `!IsValidBody()`
- [L6706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6706) **call_expression** `GLGaeaClient::GetInstance()`
- [L6706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6706) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap ()`
- [L6706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6706) **init_declarator** `pLandManClient = GLGaeaClient::GetInstance().GetActiveMap ()`
- [L6707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6707) **if_statement** `if ( !pLandManClient )`
- [L6707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6707) **return_statement** `return E_FAIL;`
- [L6707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6707) **unary_expression** `!pLandManClient`
- [L6709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6709) **call_expression** `GLGaeaClient::GetInstance()`
- [L6709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6709) **call_expression** `GLGaeaClient::GetInstance().GetMapList ()`
- [L6709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6709) **init_declarator** `MapsList = GLGaeaClient::GetInstance().GetMapList ()`
- [L6710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6710) **call_expression** `MapsList.find ( pLandManClient->GetMapID ().dwID )`
- [L6710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6710) **call_expression** `pLandManClient->GetMapID ()`
- [L6710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6710) **init_declarator** `iter = MapsList.find ( pLandManClient->GetMapID ().dwID )`
- [L6711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6711) **binary_expression** `iter==MapsList.end()`
- [L6711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6711) **call_expression** `MapsList.end()`
- [L6711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6711) **if_statement** `if ( iter==MapsList.end() )`
- [L6711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6711) **return_statement** `return E_FAIL;`
- [L6713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6713) **init_declarator** `*pMapNode = &(*iter).second`
- [L6715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6715) **if_statement** `if ( !pMapNode->bPetActivity )`
- [L6715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6715) **return_statement** `return E_FAIL;`
- [L6715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6715) **unary_expression** `!pMapNode->bPetActivity`
- [L6717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6717) **call_expression** `m_cInventory.FindItemByGenNumber ( m_llPetCardGenNum, m_sPetCardNativeID, m_cPetCardGenType )`
- [L6717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6717) **init_declarator** `* pInvenItem = m_cInventory.FindItemByGenNumber ( m_llPetCardGenNum, m_sPetCardNativeID, m_cPetCardGenType )`
- [L6718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6718) **if_statement** `if ( !pInvenItem )`
- [L6718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6718) **return_statement** `return E_FAIL;`
- [L6718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6718) **unary_expression** `!pInvenItem`
- [L6721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6721) **assignment_expression** `NetMsg.wPosX = pInvenItem->wPosX`
- [L6722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6722) **assignment_expression** `NetMsg.wPosY = pInvenItem->wPosY`
- [L6723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6723) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L6725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6725) **return_statement** `return S_OK;`


### GLCharacter::ReqPetReviveInfo — [L6731–6738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6731-L6738)

`HRESULT GLCharacter::ReqPetReviveInfo ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6734) **assignment_expression** `NetMsg.dwCharID = m_dwCharID`
- [L6735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6735) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L6737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6737) **return_statement** `return S_OK;`


### GLCharacter::ReqPetRevive — [L6743–6752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6743-L6752)

`HRESULT GLCharacter::ReqPetRevive ( DWORD dwPetID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6746) **assignment_expression** `NetMsg.dwPetID = dwPetID`
- [L6747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6747) **assignment_expression** `NetMsg.wPosX = m_wInvenPosX1`
- [L6748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6748) **assignment_expression** `NetMsg.wPosY = m_wInvenPosY1`
- [L6749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6749) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L6751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6751) **return_statement** `return S_OK;`


### GLCharacter::ReqPetCardInfo — [L6757–6796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6757-L6796)

`HRESULT GLCharacter::ReqPetCardInfo ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6759) **call_expression** `m_cInventory.GetItemList()`
- [L6759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6759) **init_declarator** `* pMapItem = m_cInventory.GetItemList()`
- [L6760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6760) **call_expression** `pMapItem->begin()`
- [L6760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6760) **init_declarator** `iter = pMapItem->begin()`
- [L6761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6761) **call_expression** `pMapItem->end()`
- [L6761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6761) **init_declarator** `iter_end = pMapItem->end()`
- [L6762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6762) **binary_expression** `iter!=iter_end`
- [L6762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6762) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L6762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6762) **update_expression** `++iter`
- [L6764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6764) **init_declarator** `* pInvenItem = (*iter).second`
- [L6765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6765) **call_expression** `GLItemMan::GetInstance()`
- [L6765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6765) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L6765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6765) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L6766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6766) **binary_expression** `pInvenItem->sItemCustom.dwPetID != 0`
- [L6766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6766) **binary_expression** `pItem && pItem->sBasicOp.emItemType == ITEM_PET_CARD`
- [L6766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6766) **binary_expression** `pItem && pItem->sBasicOp.emItemType == ITEM_PET_CARD && pInvenItem->sItemCustom.dwPetID != 0`
- [L6766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6766) **binary_expression** `pItem->sBasicOp.emItemType == ITEM_PET_CARD`
- [L6766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6766) **if_statement** `if ( pItem && pItem->sBasicOp.emItemType == ITEM_PET_CARD && pInvenItem->sItemCustom.dwPetID != 0 )`
- [L6769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6769) **assignment_expression** `NetMsg.dwPetID = pInvenItem->sItemCustom.dwPetID`
- [L6770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6770) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L6774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6774) **binary_expression** `i < EMSTORAGE_CHANNEL`
- [L6774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6774) **for_statement** `for ( WORD i = 0; i < EMSTORAGE_CHANNEL; ++i )`
- [L6774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6774) **init_declarator** `i = 0`
- [L6774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6774) **update_expression** `++i`
- [L6776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6776) **if_statement** `if ( m_bStorage[i] )`
- [L6778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6778) **call_expression** `m_cStorage[i].GetItemList()`
- [L6778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6778) **init_declarator** `* pMapItem = m_cStorage[i].GetItemList()`
- [L6779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6779) **call_expression** `pMapItem->begin()`
- [L6779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6779) **init_declarator** `iter = pMapItem->begin()`
- [L6780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6780) **call_expression** `pMapItem->end()`
- [L6780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6780) **init_declarator** `iter_end = pMapItem->end()`
- [L6781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6781) **binary_expression** `iter!=iter_end`
- [L6781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6781) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L6781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6781) **update_expression** `++iter`
- [L6783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6783) **init_declarator** `* pInvenItem = (*iter).second`
- [L6784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6784) **call_expression** `GLItemMan::GetInstance()`
- [L6784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6784) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L6784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6784) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L6785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6785) **binary_expression** `pInvenItem->sItemCustom.dwPetID != 0`
- [L6785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6785) **binary_expression** `pItem && pItem->sBasicOp.emItemType == ITEM_PET_CARD`
- [L6785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6785) **binary_expression** `pItem && pItem->sBasicOp.emItemType == ITEM_PET_CARD && pInvenItem->sItemCustom.dwPetID != 0`
- [L6785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6785) **binary_expression** `pItem->sBasicOp.emItemType == ITEM_PET_CARD`
- [L6785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6785) **if_statement** `if ( pItem && pItem->sBasicOp.emItemType == ITEM_PET_CARD && pInvenItem->sItemCustom.dwPetID != 0 )`
- [L6788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6788) **assignment_expression** `NetMsg.dwPetID = pInvenItem->sItemCustom.dwPetID`
- [L6789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6789) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L6795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6795) **return_statement** `return S_OK;`


### GLCharacter::ReqSetPhoneNumber — [L6798–6809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6798-L6809)

`HRESULT GLCharacter::ReqSetPhoneNumber ( const TCHAR * szPhoneNumber )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6800) **if_statement** `if( !szPhoneNumber )`
- [L6800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6800) **return_statement** `return S_FALSE;`
- [L6800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6800) **unary_expression** `!szPhoneNumber`
- [L6804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6804) **call_expression** `StringCchCopy ( NetMsg.szPhoneNumber, SMS_RECEIVER, szPhoneNumber )`
- [L6806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6806) **call_expression** `NETSENDTOFIELD(&NetMsg)`
- [L6808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6808) **return_statement** `return S_OK;`


### GLCharacter::ReqSendSMS — [L6811–6834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6811-L6834)

`HRESULT GLCharacter::ReqSendSMS( int nCharID, const TCHAR * szPhoneNumber, const TCHAR * szSmsMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6813) **if_statement** `if( !szPhoneNumber )`
- [L6813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6813) **return_statement** `return S_FALSE;`
- [L6813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6813) **unary_expression** `!szPhoneNumber`
- [L6814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6814) **if_statement** `if( !szSmsMsg )`
- [L6814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6814) **return_statement** `return S_FALSE;`
- [L6814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6814) **unary_expression** `!szSmsMsg`
- [L6816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6816) **call_expression** `m_cInventory.FindItem ( ITEM_SMS )`
- [L6816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6816) **init_declarator** `*pINVENITEM = m_cInventory.FindItem ( ITEM_SMS )`
- [L6817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6817) **if_statement** `if ( !pINVENITEM )`
- [L6817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6817) **unary_expression** `!pINVENITEM`
- [L6819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6819) **call_expression** `CInnerInterface::GetInstance()`
- [L6819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6819) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L6819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6819) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6820) **return_statement** `return S_FALSE;`
- [L6825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6825) **assignment_expression** `NetMsg.dwReceiveChaNum = nCharID`
- [L6826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6826) **call_expression** `StringCchCopy ( NetMsg.szPhoneNumber, SMS_RECEIVER, szPhoneNumber )`
- [L6827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6827) **call_expression** `StringCchCopy ( NetMsg.szSmsMsg, SMS_LENGTH, szSmsMsg )`
- [L6828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6828) **assignment_expression** `NetMsg.wItemPosX = pINVENITEM->wPosX`
- [L6829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6829) **assignment_expression** `NetMsg.wItemPosY = pINVENITEM->wPosY`
- [L6831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6831) **call_expression** `NETSENDTOFIELD(&NetMsg)`
- [L6833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6833) **return_statement** `return S_OK;`


### GLCharacter::ReqMGameOddEvenBatting — [L6836–6862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6836-L6862)

`HRESULT GLCharacter::ReqMGameOddEvenBatting( UINT uiBattingMoney )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6839) **binary_expression** `uiBattingMoney > MINIGAME_ODDEVEN::uiMaxBattingMoney`
- [L6839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6839) **if_statement** `if( uiBattingMoney > MINIGAME_ODDEVEN::uiMaxBattingMoney )`
- [L6841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6841) **call_expression** `CInnerInterface::GetInstance()`
- [L6841–6843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6841-L6843) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT( "<string>" ), MINIGAME_ODDEVEN::uiMaxBattingMoney )`
- [L6842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6842) **call_expression** `ID2GAMEINTEXT( "<string>" )`
- [L6844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6844) **return_statement** `return S_FALSE;`
- [L6848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6848) **binary_expression** `uiBattingMoney > m_lnMoney`
- [L6848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6848) **if_statement** `if( uiBattingMoney > m_lnMoney )`
- [L6850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6850) **call_expression** `CInnerInterface::GetInstance()`
- [L6850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6850) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT( "<string>" ) )`
- [L6850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6850) **call_expression** `ID2GAMEINTEXT( "<string>" )`
- [L6851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6851) **return_statement** `return S_FALSE;`
- [L6856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6856) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L6857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6857) **assignment_expression** `NetMsg.emEvent = EMMGAME_ODDEVEN_OK`
- [L6858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6858) **assignment_expression** `NetMsg.uiBattingMoney = uiBattingMoney`
- [L6859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6859) **call_expression** `NETSENDTOFIELD(&NetMsg)`
- [L6861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6861) **return_statement** `return S_OK;`


### GLCharacter::ReqMGameOddEvenAgain — [L6864–6874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6864-L6874)

`HRESULT GLCharacter::ReqMGameOddEvenAgain()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6869) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L6870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6870) **assignment_expression** `NetMsg.emEvent = EMMGAME_ODDEVEN_AGAIN_OK`
- [L6871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6871) **call_expression** `NETSENDTOFIELD(&NetMsg)`
- [L6873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6873) **return_statement** `return S_OK;`


### GLCharacter::ReqMGameOddEvenCancel — [L6876–6885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6876-L6885)

`HRESULT GLCharacter::ReqMGameOddEvenCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6880) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L6881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6881) **assignment_expression** `NetMsg.emEvent = EMMGAME_ODDEVEN_CANCEL`
- [L6882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6882) **call_expression** `NETSENDTOFIELD(&NetMsg)`
- [L6884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6884) **return_statement** `return S_OK;`


### GLCharacter::ReqMGameOddEvenSelect — [L6887–6901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6887-L6901)

`HRESULT GLCharacter::ReqMGameOddEvenSelect( BOOL bOdd )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6892) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L6893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6893) **assignment_expression** `NetMsg.emEvent = EMMGAME_ODDEVEN_SELECT`
- [L6895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6895) **assignment_expression** `NetMsg.emCase = EMMGAME_ODDEVEN_ODD`
- [L6895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6895) **if_statement** `if( bOdd )`
- [L6896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6896) **assignment_expression** `NetMsg.emCase = EMMGAME_ODDEVEN_EVEN`
- [L6898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6898) **call_expression** `NETSENDTOFIELD(&NetMsg)`
- [L6900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6900) **return_statement** `return S_OK;`


### GLCharacter::ReqMGameOddEvenShuffle — [L6903–6911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6903-L6911)

`HRESULT GLCharacter::ReqMGameOddEvenShuffle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6906) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L6907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6907) **assignment_expression** `NetMsg.emEvent = EMMGAME_ODDEVEN_SHUFFLE`
- [L6908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6908) **call_expression** `NETSENDTOFIELD(&NetMsg)`
- [L6910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6910) **return_statement** `return S_OK;`


### GLCharacter::ReqMGameOddEvenFinish — [L6913–6921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6913-L6921)

`HRESULT GLCharacter::ReqMGameOddEvenFinish()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6916) **assignment_expression** `NetMsg.dwNPCID = m_dwNPCID`
- [L6917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6917) **assignment_expression** `NetMsg.emEvent = EMMGAME_ODDEVEN_FINISH`
- [L6918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6918) **call_expression** `NETSENDTOFIELD(&NetMsg)`
- [L6920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6920) **return_statement** `return S_OK;`


### GLCharacter::ReqFriendWindowOpen — [L6923–6932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6923-L6932)

`HRESULT GLCharacter::ReqFriendWindowOpen( bool bOpen )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6926) **assignment_expression** `NetMsg.emTYPE = EMFRIEND_WINDOW`
- [L6927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6927) **assignment_expression** `NetMsg.bOpen = bOpen`
- [L6929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6929) **call_expression** `NETSEND( &NetMsg )`
- [L6931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6931) **return_statement** `return S_OK;`


### GLCharacter::ReqClubInfoUpdate — [L6934–6950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6934-L6950)

`HRESULT GLCharacter::ReqClubInfoUpdate( bool bUpdate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6936) **if_statement** `if ( !bUpdate )`
- [L6936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6936) **unary_expression** `!bUpdate`
- [L6938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6938) **call_expression** `CInnerInterface::GetInstance()`
- [L6938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6938) **call_expression** `CInnerInterface::GetInstance().IsVisibleGroup( CLUB_WINDOW )`
- [L6938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6938) **if_statement** `if ( CInnerInterface::GetInstance().IsVisibleGroup( CLUB_WINDOW ) \|\| CInnerInterface::GetInstance().IsVisibleGroup( LARGEMAP_WINDOW ) )`
- [L6938–6939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6938-L6939) **binary_expression** `CInnerInterface::GetInstance().IsVisibleGroup( CLUB_WINDOW ) \|\| CInnerInterface::GetInstance().IsVisibleGroup( LARGEMAP_WINDOW )`
- [L6939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6939) **call_expression** `CInnerInterface::GetInstance()`
- [L6939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6939) **call_expression** `CInnerInterface::GetInstance().IsVisibleGroup( LARGEMAP_WINDOW )`
- [L6940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6940) **return_statement** `return S_OK;`
- [L6944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6944) **assignment_expression** `NetMsg.emTYPE = EMCLUB_WINDOW`
- [L6945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6945) **assignment_expression** `NetMsg.bOpen = bUpdate`
- [L6947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6947) **call_expression** `NETSEND( &NetMsg )`
- [L6949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6949) **return_statement** `return S_OK;`


### GLCharacter::SetVehicle — [L6953–7070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6953-L7070)

`HRESULT GLCharacter::SetVehicle ( bool bActive )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6955) **call_expression** `IsValidBody()`
- [L6955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6955) **if_statement** `if ( !IsValidBody() )`
- [L6955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6955) **return_statement** `return E_FAIL;`
- [L6955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6955) **unary_expression** `!IsValidBody()`
- [L6957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6957) **if_statement** `if ( bActive )`
- [L6959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6959) **if_statement** `if ( m_bPassenger )`
- [L6959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6959) **return_statement** `return E_FAIL;`
- [L6960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6960) **if_statement** `if ( m_bVehicle )`
- [L6960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6960) **return_statement** `return E_FAIL;`
- [L6961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6961) **assignment_expression** `m_bVehicle = TRUE`
- [L6962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6962) **assignment_expression** `m_bReqVehicle = FALSE`
- [L6963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6963) **assignment_expression** `m_bReqDoneVehi = TRUE`
- [L6966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6966) **assignment_expression** `NetMsg.bActive = true`
- [L6968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6968) **call_expression** `NETSENDTOFIELD( &NetMsg )`
- [L6971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6971) **init_declarator** `emType = m_sVehicle.m_emTYPE`
- [L6972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6972) **binary_expression** `emType == VEHICLE_TYPE_BOARD`
- [L6972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6972) **if_statement** `if ( emType == VEHICLE_TYPE_BOARD )`
- [L6974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6974) **assignment_expression** `m_emANISUBTYPE = (EMANI_SUBTYPE) ( AN_SUB_HOVERBOARD )`
- [L6974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6974) **call_expression** `(EMANI_SUBTYPE) ( AN_SUB_HOVERBOARD )`
- [L6976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6976) **assignment_expression** `m_emANISUBTYPE = (EMANI_SUBTYPE) ( AN_SUB_NONE )`
- [L6976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6976) **call_expression** `(EMANI_SUBTYPE) ( AN_SUB_NONE )`
- [L6979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6979) **call_expression** `IsSTATE(EM_ACT_PEACEMODE)`
- [L6979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6979) **call_expression** `ReqTogglePeaceMode()`
- [L6979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6979) **if_statement** `if ( !IsSTATE(EM_ACT_PEACEMODE) )`
- [L6979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6979) **unary_expression** `!IsSTATE(EM_ACT_PEACEMODE)`
- [L6983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6983) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L6983–6988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6983-L6988) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( GLCONST_CHAR::strVEHICLE_GEN_EFFECT.c_str(), m_matTrans, &sTargetID )`
- [L6985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6985) **call_expression** `GLCONST_CHAR::strVEHICLE_GEN_EFFECT.c_str()`
- [L6990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6990) **init_declarator** `& sItemCustom = m_PutOnItems[SLOT_VEHICLE]`
- [L6992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6992) **call_expression** `GLItemMan::GetInstance()`
- [L6992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6992) **call_expression** `GLItemMan::GetInstance().GetItem( sItemCustom.sNativeID )`
- [L6992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6992) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( sItemCustom.sNativeID )`
- [L6993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6993) **if_statement** `if ( !pItem )`
- [L6993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6993) **return_statement** `return E_FAIL;`
- [L6993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6993) **unary_expression** `!pItem`
- [L6995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6995) **call_expression** `CInnerInterface::GetInstance()`
- [L6995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6995) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::IDCOLOR, ID2GAMEINTEXT("<string>"), pItem->GetName() )`
- [L6995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6995) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6995) **call_expression** `pItem->GetName()`
- [L6997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6997) **call_expression** `DxViewPort::GetInstance()`
- [L6997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L6997) **call_expression** `DxViewPort::GetInstance().SetVehicleCamera()`
- [L7000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7000) **call_expression** `CInnerInterface::GetInstance()`
- [L7000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7000) **call_expression** `CInnerInterface::GetInstance().ShowVehicleStatus( TRUE )`
- [L7002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7002) **if_statement** `if ( m_sVehicle.m_bBooster )`
- [L7004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7004) **call_expression** `CInnerInterface::GetInstance()`
- [L7004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7004) **call_expression** `CInnerInterface::GetInstance().VehicleBoosterVisible( true )`
- [L7009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7009) **if_statement** `if ( !m_bVehicle )`
- [L7009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7009) **return_statement** `return E_FAIL;`
- [L7009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7009) **unary_expression** `!m_bVehicle`
- [L7011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7011) **assignment_expression** `m_bVehicle = FALSE`
- [L7012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7012) **assignment_expression** `m_bReqVehicle = FALSE`
- [L7013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7013) **assignment_expression** `m_bReqDoneVehi = FALSE`
- [L7016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7016) **assignment_expression** `NetMsg.bActive = false`
- [L7018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7018) **call_expression** `NETSENDTOFIELD( &NetMsg )`
- [L7020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7020) **call_expression** `GetCurRHand()`
- [L7020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7020) **init_declarator** `emRHand = GetCurRHand()`
- [L7021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7021) **call_expression** `GetCurLHand()`
- [L7021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7021) **init_declarator** `emLHand = GetCurLHand()`
- [L7022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7022) **assignment_expression** `m_emANISUBTYPE = CHECK_ANISUB ( m_pITEMS[emRHand], m_pITEMS[emLHand] )`
- [L7022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7022) **call_expression** `CHECK_ANISUB ( m_pITEMS[emRHand], m_pITEMS[emLHand] )`
- [L7024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7024) **init_declarator** `& sItemCustom = m_PutOnItems[SLOT_VEHICLE]`
- [L7025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7025) **call_expression** `GLItemMan::GetInstance()`
- [L7025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7025) **call_expression** `GLItemMan::GetInstance().GetItem( sItemCustom.sNativeID )`
- [L7025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7025) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( sItemCustom.sNativeID )`
- [L7026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7026) **call_expression** `CInnerInterface::GetInstance()`
- [L7026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7026) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::IDCOLOR, ID2GAMEINTEXT("<string>"),pItem->GetName() )`
- [L7026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7026) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L7026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7026) **call_expression** `pItem->GetName()`
- [L7026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7026) **if_statement** `if ( pItem )`
- [L7028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7028) **binary_expression** `m_dwUserLvl >= USER_GM3`
- [L7028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7028) **if_statement** `if( m_dwUserLvl >= USER_GM3 )`
- [L7029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7029) **call_expression** `RANPARAM::SETZOOMOUTVALUE( 450.0f )`
- [L7032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7032) **call_expression** `DxViewPort::GetInstance()`
- [L7032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7032) **call_expression** `DxViewPort::GetInstance().SetGameCamera()`
- [L7035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7035) **call_expression** `CInnerInterface::GetInstance()`
- [L7035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7035) **call_expression** `CInnerInterface::GetInstance().ShowVehicleStatus( FALSE )`
- [L7038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7038) **call_expression** `CInnerInterface::GetInstance()`
- [L7038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7038) **call_expression** `CInnerInterface::GetInstance().VehicleBoosterVisible( false )`
- [L7040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7040) **assignment_expression** `m_bBoosterCharge = false`
- [L7041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7041) **assignment_expression** `m_bBoosterStart = false`
- [L7042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7042) **assignment_expression** `m_fBoosterTimer = 0.0f`
- [L7047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7047) **binary_expression** `i < SKILLFACT_SIZE`
- [L7047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7047) **for_statement** `for ( int i = 0; i < SKILLFACT_SIZE; ++i )`
- [L7047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7047) **init_declarator** `i = 0`
- [L7047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7047) **update_expression** `++i`
- [L7049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7049) **binary_expression** `m_sSKILLFACT[i].sNATIVEID == NATIVEID_NULL()`
- [L7049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7049) **call_expression** `NATIVEID_NULL()`
- [L7049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7049) **continue_statement** `continue;`
- [L7049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7049) **if_statement** `if ( m_sSKILLFACT[i].sNATIVEID == NATIVEID_NULL() )`
- [L7051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7051) **call_expression** `GLSkillMan::GetInstance()`
- [L7051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7051) **call_expression** `GLSkillMan::GetInstance().GetData( m_sSKILLFACT[i].sNATIVEID )`
- [L7051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7051) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData( m_sSKILLFACT[i].sNATIVEID )`
- [L7053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7053) **binary_expression** `pSkill && pSkill->m_sBASIC.emIMPACT_SIDE != SIDE_ENEMY`
- [L7053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7053) **binary_expression** `pSkill->m_sBASIC.emIMPACT_SIDE != SIDE_ENEMY`
- [L7053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7053) **if_statement** `if ( pSkill && pSkill->m_sBASIC.emIMPACT_SIDE != SIDE_ENEMY )`
- [L7055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7055) **call_expression** `FACTEFF::DeleteSkillFactEffect ( STARGETID(CROW_PC,m_dwGaeaID,m_vPos), m_pSkinChar, m_sSKILLFACT[i].sNATIVEID )`
- [L7055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7055) **call_expression** `STARGETID(CROW_PC,m_dwGaeaID,m_vPos)`
- [L7056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7056) **call_expression** `DISABLESKEFF( i )`
- [L7061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7061) **call_expression** `m_sQITEMFACT.RESET ()`
- [L7062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7062) **call_expression** `CInnerInterface::GetInstance()`
- [L7062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7062) **call_expression** `CInnerInterface::GetInstance().RESET_KEEP_QUESTION_ITEM ()`
- [L7064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7064) **call_expression** `GLCHARLOGIC::INIT_DATA ( FALSE, FALSE )`
- [L7065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7065) **call_expression** `UpdateSuit( TRUE )`
- [L7066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7066) **call_expression** `ReSelectAnimation()`
- [L7068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7068) **return_statement** `return S_OK;`


### GLCharacter::ReqSetVehicle — [L7072–7181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7072-L7181)

`HRESULT GLCharacter::ReqSetVehicle( bool bActive )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7076) **call_expression** `GLItemMan::GetInstance()`
- [L7076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7076) **call_expression** `GLItemMan::GetInstance().GetItem(m_PutOnItems[SLOT_VEHICLE].sNativeID)`
- [L7076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7076) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem(m_PutOnItems[SLOT_VEHICLE].sNativeID)`
- [L7077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7077) **if_statement** `if (!pItem)`
- [L7077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7077) **return_statement** `return E_FAIL;`
- [L7077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7077) **unary_expression** `!pItem`
- [L7079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7079) **call_expression** `IsCoolTime(m_PutOnItems[SLOT_VEHICLE].sNativeID)`
- [L7079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7079) **if_statement** `if (IsCoolTime(m_PutOnItems[SLOT_VEHICLE].sNativeID))`
- [L7080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7080) **return_statement** `return E_FAIL;`
- [L7084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7084) **if_statement** `if ( bActive )`
- [L7087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7087) **call_expression** `m_sCONFTING.IsCONFRONTING()`
- [L7087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7087) **if_statement** `if ( m_sCONFTING.IsCONFRONTING() )`
- [L7087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7087) **return_statement** `return E_FAIL;`
- [L7089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7089) **binary_expression** `IsACTION(GLAT_ATTACK) \|\| IsACTION(GLAT_SKILL)`
- [L7089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7089) **call_expression** `IsACTION(GLAT_ATTACK)`
- [L7089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7089) **call_expression** `IsACTION(GLAT_SKILL)`
- [L7089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7089) **if_statement** `if ( IsACTION(GLAT_ATTACK) \|\| IsACTION(GLAT_SKILL) \|\| IsACTION(GLAT_FALLING) \|\| IsACTION(GLAT_TALK) \|\| IsACTION(GLAT_GATHERING) )`
- [L7089–7090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7089-L7090) **binary_expression** `IsACTION(GLAT_ATTACK) \|\| IsACTION(GLAT_SKILL) \|\| IsACTION(GLAT_FALLING)`
- [L7089–7090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7089-L7090) **binary_expression** `IsACTION(GLAT_ATTACK) \|\| IsACTION(GLAT_SKILL) \|\| IsACTION(GLAT_FALLING) \|\| IsACTION(GLAT_TALK)`
- [L7089–7091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7089-L7091) **binary_expression** `IsACTION(GLAT_ATTACK) \|\| IsACTION(GLAT_SKILL) \|\| IsACTION(GLAT_FALLING) \|\| IsACTION(GLAT_TALK) \|\| IsACTION(GLAT_GATHERING)`
- [L7090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7090) **call_expression** `IsACTION(GLAT_FALLING)`
- [L7090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L7090) **call_expression** `IsACTION(GLAT_TALK)`
